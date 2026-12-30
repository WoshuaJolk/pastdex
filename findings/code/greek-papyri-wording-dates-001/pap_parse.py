
import re
from lxml import etree
T='{http://www.tei-c.org/ns/1.0}'
P=etree.XMLParser(resolve_entities=False,no_network=True)
SK={T+x for x in('note','head','figure','rdg','reg','corr','ref','date','bibl','desc','certainty')}
def walk(e,o,sup):
    if not isinstance(e.tag,str): return
    t=e.tag
    if t in SK: return
    if t==T+'supplied' and e.get('reason') in('lost','omitted') and not sup:
        if e.get('reason')=='lost': o.append('\u0001')
        return
    if t==T+'gap':
        q=e.get('quantity') or ''
        o.append('\u0001' if e.get('unit')=='character' and q in('1','2','3') else ' \u0002 ')
        return
    if t==T+'lb':
        if e.get('break')!='no': o.append(' ')
        elif o: o[-1]=o[-1].rstrip()
        return
    if t==T+'num':
        inner=[]
        for c in e.iter(T+'supplied'):
            if not sup and c.get('reason')=='lost' : inner.append(1)
        o.append(' #%s# '%('' if inner else (e.get('value') or ''))); return
    if e.text: o.append(e.text.replace('\n',' '))
    for c in e:
        walk(c,o,sup)
        if c.tail:
            tl=c.tail.replace('\n',' ')
            if c.tag==T+'lb' and c.get('break')=='no': tl=tl.lstrip()
            o.append(tl)
def text(r,sup):
    o=[]
    for d in r.iter(T+'div'):
        if d.get('type')=='edition': walk(d,o,sup)
    return re.sub(r'\s+',' ',''.join(o)).strip()
def ddb(f):
    try:
        r=etree.parse(f,P).getroot()
        i={x.get('type'):(x.text or '') for x in r.iter(T+'idno')}
        return dict(file=f,hyb=i.get('ddb-hybrid'),hgv=i.get('HGV'),tm=i.get('TM'),txt=text(r,False),txt_sup=text(r,True))
    except Exception as ex: return dict(file=f,err=repr(ex))
def hgv(f):
    try:
        r=etree.parse(f,P).getroot(); ids={i.get('type'):(i.text or '') for i in r.iter(T+'idno')}
        ds=[(d.get('when'),d.get('notBefore'),d.get('notAfter'),d.get('precision'),d.get('cert'),' '.join(''.join(d.itertext()).split()),any(True for _ in d.iter(T+'precision')),any(True for _ in d.iter(T+'certainty'))) for d in r.iter(T+'origDate')]
        pl=[(p.get('subtype') or 'place',p.text) for p in r.iter(T+'placeName') if p.get('type')=='ancient']
        return dict(hgv=ids.get('filename'),tm=ids.get('TM'),hyb=ids.get('ddb-hybrid'),dates=ds,place=([x for a,x in pl if a=='place'] or [None])[0],nome=([x for a,x in pl if a=='nome'] or [None])[0],title=' '.join((r.findtext('.//'+T+'title') or '').split()),origPlace=r.findtext('.//'+T+'origPlace'),terms=[t.text for t in r.iter(T+'term')])
    except Exception as ex: return dict(file=f,err=repr(ex))
def many(which,fs): 
    fn={'d':ddb,'h':hgv}[which]; return [fn(f) for f in fs]
