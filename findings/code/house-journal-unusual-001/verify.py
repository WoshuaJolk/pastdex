"""Check the archived readings, asset hashes and token-level difference offline."""
from pathlib import Path
from hashlib import sha256
import re, csv

root = Path(__file__).resolve().parent
images = root.parents[1] / 'assets' / root.name
def read(name):
    with (root/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))
def tokens(s):
    return re.findall(r'\w+|[^\w\s]', s)
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        prev=row
        row=[i]
        for j,y in enumerate(b,1):
            row.append(min(prev[j]+1,row[-1]+1,prev[j-1]+(x!=y)))
    return row[-1]

rows=read('readings.csv')
expected_sources = {
    'manuscript': 'jp2', 'transcript': 'journal', 'printing': 'rev3',
    'workbook': 'book', 'library': 'broadside', 'resolution': 'articles',
    'ratified': 'senate',
}
assert len(rows) == len(expected_sources)
assert {r['id']: r['source'] for r in rows} == expected_sources
text={r['id']:tokens(r['text']) for r in rows}
a,b=text['manuscript'],text['transcript']
assert len(a)==len(b)==19 and distance(a,b)==1
assert [(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y]==[(15,'unusual','usual')]
for key,t in text.items():
    assert distance(a,t)==(1 if key in ['transcript','library'] else 0),key
    assert t[15]==('usual' if key=='transcript' else 'unusual')
assert text['library'] == a[:16] + ['punishment'] + a[17:]
crops = read('images.csv')
assert sorted(row['file'] for row in crops) == ['penalty.jpg', 'prefix.jpg', 'printXIII.jpg']
for row in crops:
    assert sha256((images/row['file']).read_bytes()).hexdigest()==row['sha256']
for row in read('sources.csv'):
    assert re.fullmatch('[0-9a-f]{64}',row['sha256'])
    assert row['url'].startswith('https://')
from collections import Counter,defaultdict
edits=defaultdict(list)
for e in read('differences.csv'):
    edits[e['pair']].append(e)
comparisons=read('comparisons.csv')
assert len(comparisons)==len(set(r['pair'] for r in comparisons))==126
assert set(edits)<={r['pair'] for r in comparisons}
for row in comparisons:
    group=edits[row['pair']]
    assert len(group)==int(row['runs'])
    assert sum(max(int(e['j'])-int(e['i']),int(e['v'])-int(e['u'])) for e in group)==int(row['distance'])
    for k in ('case','punctuation','lexical'):
        assert sum(e['kind']==k for e in group)==int(row[k])
    for e in group:
        assert 0<=int(e['i'])<=int(e['j'])<=int(row['left'])
        assert 0<=int(e['u'])<=int(e['v'])<=int(row['right'])
    assert int(row['runs'])==sum(int(row[k]) for k in ('case','punctuation','lexical'))
e,=edits['journal_penalty']
assert (e['i'],e['u'],e['left'],e['right'])==('17','17',a[15],b[15])  # VIII and period
assert all(r['source'] in {s['id'] for s in read('sources.csv')} for r in rows)
controls=read('injections.csv')
assert Counter(r['kind'] for r in controls)=={k:100 for k in 'year numeral negative word punctuation same layout'.split()}
for r in controls:
    unchanged=r['kind'] in ['layout','same']
    assert unchanged==(r['before']==r['after'])
    assert unchanged==(int(r['alerts'])==0)
    assert unchanged or r['localized']=='True'
print('Verified',len(rows),'readings, image hashes, comparison counts and 700 control records.')
print(f'{sum(x == y for x, y in zip(a, b))} of {len(a)} tokens agree.')
print('One word differs at token 16. Inspect the journal image to verify the reading by eye.')
