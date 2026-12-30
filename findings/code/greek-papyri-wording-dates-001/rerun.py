"""Clean rerun. Usage: python rerun.py <idp.data checkout> <output folder>
Data: github.com/papyri/idp.data commit 9a67344ce1a229ae35cd16bd204d4e82514f63de (texts CC BY 3.0)."""
import sys,os,re,glob,json,unicodedata,numpy as np,pandas as pd,scipy.sparse as sp,scipy.linalg as sl
from collections import defaultdict
from joblib import Parallel,delayed
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import GroupShuffleSplit,GroupKFold
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import pap_parse
R,O=sys.argv[1],sys.argv[2]; os.makedirs(O,exist_ok=True); RES={}
def r2(v): return {k:r2(x) for k,x in v.items()} if isinstance(v,dict) else [r2(x) for x in v] if isinstance(v,(list,tuple)) else round(float(v),2)
def say(k,v): RES[k]=r2(v); print(k,RES[k],flush=True); json.dump(RES,open(O+'/results.json','w'),indent=1)
def pm(w,F):
    ch=[F[i:i+500] for i in range(0,len(F),500)]; return pd.DataFrame([x for c in Parallel(4)(delayed(pap_parse.many)(w,c) for c in ch) for x in c])
A=pm('d',sorted(glob.glob(R+'/DDbDP/**/*.xml',recursive=True))); B=pm('h',sorted(glob.glob(R+'/HGV_meta_EpiDoc/**/*.xml',recursive=True)))
def yr(s):
    m=re.match(r'(-?)(\d{4})',s or ''); return None if not m else (-1 if m[1] else 1)*int(m[2])
rows=[]
for b in B.itertuples():
    if not isinstance(b.dates,list) or not b.dates: continue
    lo,hi,un=[],[],False
    for w,a,z,p,c,t,pp,cc in b.dates:
        x,y=(yr(w),yr(w)) if w else (yr(a),yr(z)); lo.append(x);hi.append(y); un|=(c=='low') or cc or '?' in t or 'unsicher' in t or p is not None or pp
    bad=any(v is None for v in lo+hi); rows.append((b.hgv,None if bad else min(lo),None if bad else max(hi),un,b.dates[0][5],b.place,b.nome))
H=pd.DataFrame(rows,columns='hgv lo hi unc dtext place nome'.split())
A['ids']=A.hgv.fillna('').str.split(); D=A[A.ids.str.len()==1].copy(); D['hgv']=D.ids.str[0]
D=D.drop(columns=['tm']).merge(H,on='hgv').drop_duplicates('hgv').drop_duplicates('hyb')
gr=re.compile(r'[\u0370-\u03ff\u1f00-\u1fff]'); la=re.compile(r'[A-Za-z\u2c80-\u2cff\u03e2-\u03ef\u0600-\u06ff]')
ng=D.txt.map(lambda s:len(gr.findall(s))); nl=D.txt.map(lambda s:len(la.findall(s)))
D=D[(ng>nl*4)&(ng>=100)].copy(); D['w']=D.hi-D.lo; D['vol']=D.hyb.map(lambda s:';'.join(s.split(';')[:2]))
def sa(s): return unicodedata.normalize('NFC',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))).replace('ς','σ')
_t=re.compile(r"#[^#]*#|[^\s.,;:·'’ʼ()\[\]]+")
def tok(s): return [x for x in _t.findall(s) if sa(x)]
DW=re.compile(r'^(ετο[υσ]|ετου[σc]|ετων|ινδικτ|υπατ|μετα|βασιλευ|βασιλει|αυτοκρατ|καισαρ|σεβαστ|γερμανικ|παρθικ|αρμενι|σαρματ|δακικ|ευσεβ|ευτυχ|κυριων|επιφανεστ|αιων|αυγουστ|δεσποτ|διοκλητ|θεοτατ|θειοτ|γαληνοτ|μεγιστ|φιλοπατ|φιλομητ|ευεργετ|επιφαν|σωτηρ|φιλαδελφ|θεων|κανηφορ|αθλοφορ|ιερει|ιερεωσ|στεφανηφ)')
CORE=re.compile(r'^(ετου|ετοσ|ινδικτ|υπατ|βασιλευ|βασιλεια|αυτοκρατ|καισαρ|σεβαστ|κανηφορ|αθλοφορ|αυγουστ)')
def mask(s):
    n=[sa(x) for x in tok(s)]; cap=[x[:1].isupper() for x in n]; l=[x.lower() for x in n]; kill=[False]*len(l)
    for i,x in enumerate(l):
        if CORE.match(x):
            for j in range(max(0,i-3),min(len(l),i+4)):
                if j==i or l[j][0]=='#' or cap[j] or DW.match(l[j]): kill[j]=True
    return ' '.join('0' if x[0]=='#' else 'Ν' if cap[i] else x.replace('\u0001','~').replace('\u0002','~~') for i,x in enumerate(l) if not kill[i])
D['words']=D.txt.map(mask); D['datew']=D.txt.map(lambda s:any(CORE.match(sa(x).lower()) for x in tok(s)))
S=D[(D.w<=10)&~D.unc].copy(); S['y']=(S.lo+S.hi)/2
L=D[(D.w>=99)&~D.hgv.isin(S.hgv)].copy()
EDG=np.arange(-325,826,25); CEN=(EDG[:-1]+EDG[1:])/2
def soft(y):
    z=np.exp(-.5*((np.asarray(y)[:,None]-CEN)/20)**2); return z/z.sum(1,keepdims=True)
def model(a,ys,b,lam=1.):
    vs=[TfidfVectorizer(analyzer='char_wb',ngram_range=(2,5),min_df=4,sublinear_tf=True,max_features=400000),TfidfVectorizer(ngram_range=(1,3),min_df=3,sublinear_tf=True,token_pattern=r'\S+')]
    X=sp.hstack([v.fit_transform(a) for v in vs]).tocsr().astype('f4'); Z=sp.hstack([v.transform(b) for v in vs]).tocsr().astype('f4')
    K=(X@X.T).toarray().astype('f8'); K[np.diag_indices_from(K)]+=lam; cf=sl.cho_factor(K,overwrite_a=True); G=Z@X.T; out=[]
    for y in ys:
        Y=soft(y); m=Y.mean(0); p=np.clip(G@sl.cho_solve(cf,Y-m)+m,0,None)+1e-9; p/=p.sum(1,keepdims=True); out.append(CEN[(p.cumsum(1)>=.5).argmax(1)])
    return out
incent=lambda m,y:(lambda c:(m>=c-4)&(m<=c+105))(np.ceil(np.asarray(y)/100-1e-9)*100-100)   # century c+1..c+100, 5 years' grace
say('texts',dict(greek100=len(D),secure=len(S),loose_ge_100y=len(L)))
tr,te=next(GroupShuffleSplit(1,test_size=.2,random_state=20261230).split(S,groups=S.vol)); a,b=S.iloc[tr],S.iloc[te]; rng=np.random.default_rng(0)
pr=model(a.words,[a.y.values]+[rng.permutation(a.y.values) for _ in range(5)],b.words); e=np.abs(b.y.values-pr[0]); ok=incent(pr[0],b.y)
say('heldout',dict(n=len(b),volumes=b.vol.nunique(),median=np.median(e),w100=(e<=100).mean(),right_century=ok.mean()))
say('heldout_shuffled',[(np.median(np.abs(b.y.values-p)),incent(p,b.y).mean()) for p in pr[1:]]); nd=~b.datew.values
say('heldout_no_date_words',dict(n=int(nd.sum()),median=np.median(e[nd]),right_century=ok[nd].mean()))
# loosely dated texts, model trained on the same training volumes and on all secure texts
one=L[L.w==99].copy(); one['c']=np.floor(one.lo/100).astype(int)
one['m']=model(S.words,[S.y.values],one.words)[0]; one['ok']=(one.m>=one.lo-5)&(one.m<=one.hi+5)
say('loose_one_century',dict(n=len(one),ok=one.ok.mean(),no_date_words=(~one.datew).mean(),ok_no_date_words=one.ok[~one.datew].mean(),ok_with=one.ok[one.datew].mean()))
# every secure text predicted by a model that never saw its volume
S['m']=0.; 
for p,q in GroupKFold(5).split(S,groups=S.vol): S.iloc[q,S.columns.get_loc('m')]=model(S.words.iloc[p],[S.y.values[p]],S.words.iloc[q])[0]
S['ok']=incent(S.m,S.y); S['c']=np.floor((np.ceil(S.y)-1)/100).astype(int)
tab=[]
for c in range(-3,8):
    s,o=S[S.c==c],one[one.c==c]; s0,o0=s[~s.datew],o[~o.datew]; tab.append(dict(century_start=c*100+1,secure_n=len(s),secure_ok=s.ok.mean(),secure_nodate_n=len(s0),secure_nodate_ok=s0.ok.mean(),loose_n=len(o),loose_ok=o.ok.mean(),loose_nodate_n=len(o0),loose_nodate_ok=o0.ok.mean()))
T=pd.DataFrame(tab); T.to_csv(O+'/century.csv',index=False); print(T.round(2).to_string())
wm=lambda v,n:float((v*n)[v.notna()].sum()/n[v.notna()].sum())
say('cv',dict(n=len(S),median=float((S.y-S.m).abs().median()),ok=S.ok.mean(),ok_loose_mix=wm(T.secure_ok,T.loose_n),nodate_n=int((~S.datew).sum()),nodate_ok=S.ok[~S.datew].mean(),nodate_ok_loose_mix=wm(T.secure_nodate_ok,T.loose_nodate_n),loose_nodate=wm(T.loose_nodate_ok,T.loose_nodate_n)))
# volume bootstrap of the drop, no-date-word texts, loose century mix
sn,on=S[~S.datew],one[~one.datew]; bs=[]; gs={v:g for v,g in sn.groupby('vol')}; go={v:g for v,g in on.groupby('vol')}; ks,ko=list(gs),list(go)
def arr(gd,ks): return np.array([[g.ok[g.c==c].sum() for c in range(-3,8)]+[(g.c==c).sum() for c in range(-3,8)] for g in (gd[k] for k in ks)],float)
As,Ao=arr(gs,ks),arr(go,ko)
for _ in range(2000):
    x=As[rng.integers(len(ks),size=len(ks))].sum(0); y=Ao[rng.integers(len(ko),size=len(ko))].sum(0); k=(x[11:]>0); w=y[11:]*k; bs.append(((x[:11][k]/x[11:][k])*w[k]).sum()/w.sum()-(y[:11][k]).sum()/w.sum())
say('drop_nodate_ci95',np.percentile(bs,[2.5,50,97.5]).tolist())
S[['hyb','hgv','y','c','datew','m','ok']].to_csv(O+'/secure_predictions.csv',index=False); one[['hyb','hgv','lo','hi','c','datew','m','ok']].to_csv(O+'/loose_predictions.csv',index=False)
