"""Scalar Python model for numerical parity and independent orbit checks."""
from math import sin, cos, pi, atan2, acos, hypot, sqrt, ceil, floor
EPS=2e-11
MUS=(0.,.1,.2,.4,.6)
NAMES=['pass','out_of_reach','pitch_skip','flank_bind','dead_center','miss',
       'overlap','opposite_interference','unresolved','friction']

class Pair:
    def __init__(self, p):
        n,b,c,z,D,s,d=p
        self.n,self.c,self.z,self.D,self.s,self.rp=n,c,z,D,s or 1.,d/2
        self.a=a=(1-b)/2
        self.R=R=n/(2*pi)
        self.H=H=R+c
        self.valid=(z*z+c*c<a*a-1e-15)
        if not self.valid:
            return
        self.e=e=sqrt(a*a-z*z)
        self.X=X=sqrt((R+e)**2-H*H)
        self.k=R*atan2(X,H)
        self.h=R*acos((H-e)/R)
        self.r=R*sin(self.h/R)
        self.u=self.s-self.h

    def left(self,q):
        t=q/self.R
        v=self.c+self.R*(1-cos(t))
        return self.R*sin(t)-sqrt(max(0.,self.a**2-self.z**2-v**2))

    def upper(self,x):
        if x>=self.X: return self.k
        if x<=-self.X: return -self.k
        L=hypot(x,self.H)
        # Half-angle formula for two intersecting circles.
        return self.R*(atan2(x,self.H)+
            2*atan2(sqrt(max(0.,self.e**2-(L-self.R)**2)),sqrt((L+self.R)**2-self.e**2)))

    def drive(self,x):
        if x < -self.X: return -100.
        return self.h if x>=self.r else self.upper(x)

    def opposing(self):
        if self.D>=self.r+self.X: return 0
        def constraint(t):
            a=max(j+self.drive(t-self.D-j) for j in range(4))
            b=max(-j+self.drive(self.D-t+j) for j in range(5))
            return max(a-self.s,self.s-1-b)
        stack=[(self.r,self.X)]
        for _ in range(2048):
            if not stack: return 0
            lo,hi=stack.pop()
            v=constraint(hi)
            if self.upper(lo)+v<=EPS: continue
            if self.upper(hi)+v>EPS: return 7
            if hi-lo<2e-13: return 8
            mid=(lo+hi)/2
            stack.extend([(lo,mid),(mid,hi)])
        return 8

    def critical(self,u):
        t=u/self.R
        x,y=self.R*sin(t),-self.R*cos(t)
        nx,ny=(x-self.left(u))/self.a,(y+self.H)/self.a
        cx,cy=x-self.rp*nx,y-self.rp*ny
        mn=cx*ny-cy*nx
        # Unit relative velocity tangent to the fixed cylindrical pin.
        if cx>=0: return 10.
        mt=(cx*nx+cy*ny)/hypot(nx,ny)
        return min(10.,mn/-mt) if mt<0 else 10.

def reference(p):
    g=Pair(p)
    out=[0.]+[-99.]*7+[0.]
    def stop(code):
        out[0]=out[8]=code
        return out
    if not g.valid: return stop(1)
    if g.h+g.k<1+EPS or g.left(1-g.k)>1-g.X+EPS: return stop(2)
    if any(2*g.drive(i/2)>1+i+EPS for i in range(-2,3)): return stop(3)
    if g.u<=-g.k+EPS: return stop(4)
    if g.u>=g.h-EPS: return stop(5)
    out[1],out[3],out[5]=g.D+g.left(g.u)-g.r,g.h-g.u,g.u
    if out[1]<=EPS: return stop(6)
    flag=g.opposing()
    if flag: return stop(flag)
    u=g.h-1
    out[4]=max(0.,1+g.left(u)-g.r)
    if not out[4]:
        lo=-g.k
        for i in range(48):
            mid=(lo+u)/2
            if g.left(mid+1)>1+g.left(mid): u=mid
            else: lo=mid
    out[6],out[7]=g.critical(g.u),g.critical(u)
    out[2]=min(out[6:8])
    out[8]=sum(16<<i for i,mu in enumerate(MUS) if out[2]<=mu+EPS)
    return out

def direct_orbit(p,N,M,substeps=96):
    """Construct both sides in Cartesian coordinates. Sample actual pin distances.
    Independent of the opposed envelope guards, and enumerate every sector tooth.
    """
    g=Pair(p)
    assert g.D==N/2-M+1
    r=g.r
    end=M-1+r
    offset=M-1+g.s
    def section(x):
        # All interacting teeth, including the most recently released one.
        j0=max(0,floor(x-r))
        j1=min(M-1,floor(x+g.X))
        return max([g.u]+[j+g.drive(x-j) for j in range(j0,j1+1)])
    def q(x):
        if x>end: return offset-section(x-N/2)
        if x<end-N/2: return offset-section(x+N/2)
        return section(x)
    def distance(x,y):
        # Closest angular pin to each active tooth center, in native coordinates.
        closest=100.
        for j in range(max(0,ceil(x-g.X)),min(M-1,floor(x+g.X))+1):
            z=x-j
            theta=(y-round(y-g.R*atan2(z,g.H)))/g.R
            closest=min(closest,hypot(z-g.R*sin(theta),g.H-g.R*cos(theta),g.z)-g.a)
        return closest
    smallest=100.
    for i in range(N*substeps+1):
        x=end-N/2+i/substeps
        # Both halves are explicitly evaluated, including the next sector boundary.
        y=q(x) if x<=end else offset-section(x-N/2)
        smallest=min(smallest,distance(x,y),distance(x-N/2,offset-y),
                     distance(x+N/2,offset-y),distance(x-N,y))
    return dict(N=N,M=M,s=p[5],substeps=substeps,min_surface_gap=smallest,
                shaft_turns=(q(end)-q(end-N/2))/g.n,
                return_pitches=q(end+N/2)-q(end-N/2))

def controls():
    # One-pair pitch geometry: sample consecutive pin constraints without wraparound.
    # The event at birth of each extant tooth detects a full missing pitch.
    def train(g,jlist):
        jumps=[]
        for k,j in enumerate(jlist[1:],1):
            before=max(i+g.drive(j-g.X-i) for i in jlist[:k])
            if j-g.k>before+EPS: jumps.append(j)
        return jumps
    p=[10,.2,.2,0.,2.,.5,.3]
    g=Pair(p)
    items=list(range(12))
    healthy=train(g,items)
    removed=train(g,[j for j in items if j!=6])
    slopes=[]
    for x in [-.3,-.1,0.,.1,.3]:
        q=lambda z:max(j+g.drive(z-j) for j in range(-4,5))
        slopes.append(q(x+1)-q(x))
    probes={'standard':p,'blocked':p[:4]+[0.]+p[5:],
            'short_pins':p[:3]+[.45]+p[4:],
            'dead':p[:5]+[.01,p[6]],'centered':p[:5]+[.5,p[6]]}
    checks={name:NAMES[int(reference(row)[0])] for name,row in probes.items()}
    expected={'standard':'pass','blocked':'overlap','short_pins':'out_of_reach',
              'dead':'dead_center','centered':'pass'}
    return dict(healthy_jumps=healthy,missing_6_detected_at=removed,pitch_increments=slopes,
                observed=checks,expected=expected,inputs=probes,
                passed=not healthy and removed==[7] and max(abs(z-1) for z in slopes)<1e-12 and checks==expected)
