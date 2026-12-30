"""Geocentric DE441 and apparent-disk conventions for premodern dates."""
import ctypes as ct
import hashlib, subprocess
from pathlib import Path
import numpy as np
import erfa
from jplephem.spk import SPK
from skyfield.api import load
from skyfield.timelib import tdb_minus_tt
HERE=Path(__file__).parent
BSP='de441_part-1.bsp'
TS=load.timescale(builtin=True)
C=299792.458
AU=149597870.7
RAD=np.pi/180
ROT=2*np.pi*1.00273781191135448/86400
def norm(a):return np.sqrt(np.sum(a*a,axis=-1))
def unit(a):return a/norm(a)[...,None]
def dot(a,b):return np.sum(a*b,axis=-1)
def angle(a,b):return np.arctan2(norm(np.cross(a,b)),dot(a,b))
def rot(m,v):return np.einsum('...ij,...j->...i',m,v)
def jdn(y,m=1,d=1):
    a=(14-m)//12
    y=y+4800-a
    return d+(153*(m+12*a-3)+2)//5+365*y+y//4-32083
def verify():
    for path,digest in [(BSP,'13757827f5db41b835a24bbd637488636ce79a8ca754062fed17844f7d5b618e'),
                        ('hmnao_a_2021.eop','01c393b418e008fa4abde069a16b2031bf0b8b5ce98dce87dfcfc42aa70864a4')]:
        with open(path,'rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=digest:raise ValueError(path)
def cpu_lib():
    import tempfile
    directory=tempfile.TemporaryDirectory()
    library=str(Path(directory.name)/"state.so")
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-mavx2','-shared','-fPIC',str(HERE/'clenshaw.cpp'),'-o',library],check=True)
    fn=ct.CDLL(library).states
    directory.cleanup()
    p=ct.c_void_p
    fn.argtypes=[ct.c_int,p,p,ct.c_double,ct.c_double,ct.c_int,ct.c_int,p,p]
    fn.restype=None
    return fn
class Engine:
    def __init__(self):
        self.sp=SPK.open(BSP)
        self.s={}
        self.xp=np
        self.fn=cpu_lib()
        e=np.loadtxt('hmnao_a_2021.eop',usecols=(0,8)).T
        self.jd=e[0]+2400000.5
        self.err=e[1]
    def sigma(self,t):
        if np.min(t)<self.jd[0] or np.max(t)>self.jd[-1]:raise ValueError('uncertainty outside EOP range')
        return np.interp(t,self.jd,self.err)
    def read(self,target):
        if target not in self.s:
            seg=self.sp[3 if target in (301,399) else 0,target]
            assert seg.data_type==2
            # Read the SPK directory and raw records directly, including the two header words.
            a=seg.daf.map_array(seg.start_i,seg.end_i)
            start,span,width,count=a[-4:]
            n=int(count)
            k=(int(width)-2)//3
            raw=a[:-4].reshape(n,int(width))
            assert (raw[:,1]==span/2).all() and (raw[:,0]==start+(np.arange(n)+.5)*span).all()
            co=np.ascontiguousarray(raw[:,2:].reshape(n,3,k).transpose(2,1,0))
            self.s[target]=(2451545.+start/86400,span/86400,n,k,self.xp.asarray(co))
        return self.s[target]
    def pv(self,target,t,f=None):
        """One-dimensional TDB input, optional fractional days. Returns (6,N), km, km/s."""
        xp=self.xp
        t0,h,n,k,a=self.read(target)
        t=xp.asarray(t,dtype='float64',order='C')
        if t.ndim!=1:raise ValueError('expect one-dimensional times')
        f=xp.zeros_like(t) if f is None else xp.asarray(f,dtype='float64',order='C')
        if t.shape!=f.shape:raise ValueError('fraction mismatch')
        # Check on the host for host batches.
        if not xp.all(((t-t0)+f>=0)&((t-(t0+h*n))+f<=0)):raise ValueError('SPK bounds')
        size=len(t)
        if not size:return xp.empty((6,0))
        if xp is np:
            if size%4:
                t=np.pad(t,(0,4-size%4),mode='edge')
                f=np.pad(f,(0,4-size%4),mode='edge')
            y=np.empty((6,len(t)))
            self.fn(len(t),t.ctypes.data,f.ctypes.data,t0,h,n,k,a.ctypes.data,y.ctypes.data)
        return y[:,:size]
    def geo(self,t,f=None):
        """Simultaneous geometric state, both bodies relative to Earth."""
        e=self.pv(399,t,f)
        return self.xp.stack((self.pv(10,t,f)-(self.pv(3,t,f)+e),self.pv(301,t,f)-e))
    def apparent(self,t,bodies=(10,301)):
        """TT to apparent geocentric GCRS. """
        t=np.asarray(t,float)
        f=tdb_minus_tt(t)/86400.
        def state(b,dt):
            a=self.pv(b,t,dt)
            return (a if self.xp is np else a.get()).T
        earth=state(3,f)+state(399,f)
        observer=earth[:,:3]
        v=earth[:,3:]/C
        bm=np.sqrt(1-dot(v,v))
        grav={b:state(b,f)[:,:3]-observer for b in (10,5,6)}
        ans=[]
        for target in bodies:
            delay=0.
            for _ in range(4):
                q=state(target,f-delay)[:,:3]
                if target==301:q=q+state(3,f-delay)[:,:3]
                ray=q-observer
                delay=norm(ray)/(C*86400.)
            u=unit(ray)
            for b,mass in ((10,1.),(5,1/1047.3486),(6,1/3497.898)):
                if b==target:continue
                dt=np.clip(dot(grav[b],u)/(C*86400.),0,delay)
                e=observer-state(b,f-dt)[:,:3]
                u=erfa.ld(mass,u,unit(ray+e),unit(e),norm(e)/AU,1e-12)
            # Special relativistic aberration, no solar potential term (Skyfield convention).
            a=dot(u,v)
            direction=(bm[:,None]*u+(1+a/(1+bm))[:,None]*v)/(1+a[:,None])
            ans.append(direction*norm(ray)[:,None])
        return ans
    def frame(self,t):
        # Equinox-based IAU 2006 precession, full 2000A nutation and UT1 rotation.
        t=np.asarray(t,float)
        p=erfa.pnm06a(t,0.)
        dt=TS.delta_t_function(t)
        g=erfa.gst06(t,-dt/86400.,t,0.,p)
        return p,g,dt
    def true(self,t):
        p,g,dt=self.frame(t)
        s,b=self.apparent(t)
        return rot(p,s),rot(p,b),g,dt
def site(lat,lon):
    phi=lat*RAD
    e2=1-(1-1/298.257223563)**2
    r=6378.137/np.sqrt(1-e2*np.sin(phi)**2)
    return np.stack([r*np.cos(phi),r*(1-e2)*np.sin(phi),np.cos(phi),np.sin(phi),lon*RAD],axis=-1)
def observer(g,q):
    r,z,c,s,l=np.moveaxis(q,-1,0)
    x=np.cos(g+l)
    y=np.sin(g+l)
    return np.stack((r*x,r*y,z+0*x),axis=-1),np.stack((c*x,c*y,s+0*x),axis=-1)
def disks(s,b,g,q):
    obs,up=observer(g,q)
    u=s-obs
    v=b-obs
    rs=np.arcsin(696000/norm(u))
    rm=np.arcsin(6378.137*.2725076/norm(v))
    return (rs+rm-angle(u,v))/(2*rs),np.arcsin(dot(up,unit(u)))/RAD
