"""Independent conjunction, apparent geometry, classifications and date crosswalk."""
from ephem import *
import pandas as pd
import json
from read_sites import constant
CITIES=constant('build_master_audit.py','CITIES')
CITIES['Kaesong']=constant('audit.py','KAESONG')
def conjunction(e,j):
    def phase(t):
        s,b=e.apparent(t)
        r=erfa.ecm06(t,0.)
        def lon(v):
            x,y,_=rot(r,v).T
            return np.arctan2(y,x)
        return (lon(b)-lon(s)+np.pi)%(2*np.pi)-np.pi
    c=j.copy()
    for i in range(6):
        a=phase(c)
        c-=a/((phase(c+.001)-a)/.001)
    assert np.max(abs(phase(c)))<1e-8
    return c
def audit(e,dates,cities):
    lat,lon=np.array([CITIES[z] for z in cities]).T
    j=np.array([jdn(*map(int,d.split('-'))) for d in dates],float)
    c=conjunction(e,j)
    dt=TS.delta_t_function(c)
    sig=e.sigma(c)
    off=np.floor(c+.5+lon/360-dt/86400)-j
    t=c[:,None]+np.arange(-480,481)[None,:]/1440
    S,B,G,_=e.true(t.ravel())
    S=S.reshape((*t.shape,3))
    B=B.reshape((*t.shape,3))
    G=G.reshape(t.shape)
    rows=[]
    for i in range(len(j)):
        z=np.arange(120,841,2)
        ds=norm(S[i,z])
        dm=norm(B[i,z])
        margin=(np.arcsin(6378.137/dm)-np.arcsin(6378.137/ds)+np.arcsin(6378.137*.2725076/dm)+np.arcsin(696000/ds)-angle(S[i,z],B[i,z])).max()/RAD
        n=max(1,round(3*sig[i]/5))
        shifts=np.r_[np.linspace(-3*sig[i],3*sig[i],2*n+1),np.arange(-3600,3601,60)]
        mag,alt=disks(S[i,None,:,:],B[i,None,:,:],G[i,None,:]-shifts[:,None]*ROT,site(lat[i],lon[i]))
        visible=np.where(alt>-.8333,np.maximum(mag,0),0)
        maxima=visible.max(axis=1)
        m=maxima[n]
        band=maxima[:2*n+1]
        k=visible[n].argmax() if m>0 else mag[n].argmax()
        def cls(cut):
            if abs(off[i])>2:return 'D'
            if round(float(band.max()),4)>0 and round(float(band.max()),4)>=cut:return 'V'
            return 'E' if margin>0 else 'N'
        ok=abs(off[i])<=2
        rows.append(dict(jdn=int(j[i]),conj_offset=int(off[i]),conj_tt=c[i],dt_s=dt[i],sigma_s=sig[i],
            margin_deg=margin if ok else None,mag=m if ok else 0,alt_deg=alt[n,k] if ok else None,
            max_tt=t[i,k] if m>0 and ok else None,band_min=band.min() if ok else 0,band_max=band.max() if ok else 0,
            hour_max=maxima[2*n+1:].max() if ok else 0,cut0=cls(0),cut05=cls(.05),cut15=cls(.15)))
    return pd.DataFrame(rows)
def main(out):
    verify()
    e=Engine()
    k=pd.read_csv('goryeosa_audit.csv')
    r=pd.read_csv('solar_eclipses_audit.csv')
    assert (len(k),len(r))==(135,38) and list(r.id[r.true_julian_date=='UNRESOLVED'])==['S16']
    assert '十一年三月庚子朔，日食。' in str(json.loads(Path('goryeosa_47.json').read_text()))
    assert list(k.jdn)==[jdn(*map(int,d.split('-'))) for d in k.julian_date]
    src=pd.concat([pd.DataFrame(dict(id=k.rid,date=k.julian_date,city='Kaesong',source_class=k.cls,kind=k.type,source_mag=k.mag_nominal)),
                   pd.DataFrame(dict(id=r.id,date=r.true_julian_date,city=r.city,source_class=None,kind=r.chronicle,source_mag=r.vis_mag.where(r.vis_mag>=0)))],ignore_index=True)
    src['evaluated']=src.date.replace('UNRESOLVED','1162-08-17')
    tab=pd.concat([src,audit(e,src.evaluated,src.city)],axis=1)
    tab.to_csv(out/'eclipses.csv',index=False,float_format='%.10f')
    korea=tab.iloc[:135]
    rus=tab.iloc[135:]
    cols=['date','id','kind','mag','band_min','band_max','cut05','city']
    cross=korea[cols].merge(rus[cols],on='date',suffixes=('_korea','_rus'))
    assert len(cross)==17 and cross.date.nunique()==10
    cross.to_csv(out/'crosswalk.csv',index=False,float_format='%.6f')
    plain=korea[korea.kind=='observed']
    diff=korea[korea.cut05!=korea.source_class]
    g=korea[korea.id=='G085'].iloc[0]
    print('G085',g.to_dict(),'discrepancies',diff.id.tolist())
    print('non-dates',tab.query('cut05=="D"')[['id','date','conj_offset']])
    print('rus',rus[['id','mag','source_mag','cut05']].to_string(index=False))
    results=dict(matches=135-len(diff),discrepancies=diff.id.tolist(),plain={c:plain[c].value_counts().to_dict() for c in ['cut0','cut05','cut15']},
        plain_hour_below=int(((plain.cut05=='E')&(plain.hour_max<.05)).sum()),rus=rus.cut05.value_counts().to_dict(),rus_unresolved=['S16'],
        rus_max_mag_delta=float((rus.source_mag-rus.mag).abs().max()),korea_max_mag_delta=float((korea.source_mag-korea.mag).abs().max()),
        pairs=len(cross),dates=cross.date.nunique(),g085=g.to_dict(),typo_counts={p:Path(p).read_text().count('G085 (1301)') for p in ['README.md','REPORT.md']})
    print(results)
    (out/'eclipses.json').write_text(json.dumps(results,indent=2))
