"""Run in a directory of verified inputs. The manifest supplies every URL and SHA-256.
Python 3.12, g++, AVX2, numpy 2.2.6, pyerfa 2.0.1.5, pandas 2.3.3, pyarrow 21.0.0,
skyfield 1.54, jplephem 2.24. The caller supplies the data. No web service is used here.
"""
from pathlib import Path
import hashlib,json,sys
import pandas as pd
HERE=Path(__file__).resolve().parent
def chart(product,root):
    if product=='eclipses':
        x=pd.read_csv(root/'crosswalk.csv')
        x.insert(0,'year',x.date.str[:4])
        x.to_csv(root/'shared_dates.csv',index=False)
    else:
        data=json.loads((root/'diary.json').read_text())
        r={'shift':[-1,0,1]}
        for row in data['cells']:
            if row['group'] in ('primary','restored') and row['clock']==0:
                r[row['group']+'_'+row['boundary']]=row['loss']
        pd.DataFrame(r).to_csv(root/'night_scores.csv',index=False,float_format='%.6f')
if __name__=='__main__':
    info=json.loads((HERE/'sources.json').read_text())
    for fn,rec in info['files'].items():
        with Path(fn).open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=rec['sha256']:raise ValueError(fn)
    product=info['product']
    assert product in ('diary','eclipses')
    dest=Path('derived')/product
    dest.mkdir(exist_ok=True,parents=True)
    __import__(product).main(dest)
    chart(product,dest)

def display_files(product,root,target):
    """Compact readable copies. The scientific products retain full precision."""
    target.mkdir(exist_ok=True,parents=True)
    if product=='eclipses':
        x=pd.read_csv(root/'shared_dates.csv')
        x[['year','date','id_korea','mag_korea','id_rus','mag_rus','city_rus']].to_csv(target/'shared_dates.csv',index=False)
        a=pd.read_csv(root/'eclipses.csv')
        a[['id','date','city','kind','mag','cut05','alt_deg','cut0','band_min','cut15','band_max','source_class']].to_csv(target/'eclipses.csv',index=False,float_format='%.6f')
    else:
        for name in ['night_scores','tablets','clauses']:
            x=pd.read_csv(root/(name+'.csv'))
            if name=='tablets':
                x=x[[k for k in x if k.startswith(('primary_','restored_')) and '_0_' in k or k in ['tablet','truth_astro','lunar_date','disposition']]]
            x.to_csv(target/(name+'.csv'),index=False,float_format='%.2f')
        x=pd.read_csv(root/'held_night.csv')
        x[['tablet','nights','months','nominal_shift','gain','noise_eligible','p_label_max']].to_csv(target/'held_night.csv',index=False,float_format='%.6f')
        x=pd.read_csv(root/'year_rank.csv')
        x.to_csv(target/'year_rank.csv',index=False,float_format='%.2f')
if __name__=='__main__':display_files(product,dest,dest/'display')
