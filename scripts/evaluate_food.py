import ast, csv, hashlib, random, sys, json
from collections import defaultdict, Counter
from pathlib import Path
from math import log2
from statistics import mean, quantiles
from hybrid import Ranker

root = Path(sys.argv[1])
csv.field_size_limit(10**7)
def rows(name):
    path = root / ('RAW_'+name+'.csv')
    with path.open('rb') as f:
        print(name, hashlib.file_digest(f,'sha256').hexdigest())
    with path.open(encoding='utf8',newline='') as f:
        for n,row in enumerate(csv.DictReader(f),1):
            yield row
        print(name, n)

ratings = {}
for r in rows('interactions'):
    d = r['date']
    if '2010-01-01' <= d < '2019-01-01':
        k = int(r['user_id']),int(r['recipe_id']),d
        ratings[k] = max(int(r['rating']),ratings.get(k,0))
seen, future, hist = defaultdict(set),defaultdict(set),defaultdict(list)
pop = Counter()
for (u,i,d),v in ratings.items():
    if d < '2017-01-01':
        seen[u].add(i)
        if v>=4:
            pop[i]+=1
            hist[u].append((d,i))
    elif v>=4:
        future[u].add(i)
del ratings
profiles = {u:sorted(h, key=lambda t:(t[0],-t[1]),reverse=True)[:3] for u,h in hist.items() if len(h)>=3}
needed = {i for h in profiles.values() for d,i in h}
labels = {}
for r in rows('recipes'):
    i = int(r['id'])
    if i in pop and r['submitted']<'2017-01-01':
        labels[i] = set(ast.literal_eval(r['ingredients']))
ids = sorted(labels,key=lambda i:(-pop[i],i))[:1500]
assert len(ids)==1500 and needed<=labels.keys()
model = Ranker({i:labels[i] for i in ids},{i:pop[i] for i in ids})
print('train users',len(seen),'3+ positives',len(profiles))
eligible, covered, scores = set(),[set(),set()], [[],[]]
small = missed = 0
def dcg(bits):
    return sum(b/log2(j+2) for j,b in enumerate(bits))
out = Path(sys.argv[2]).resolve()
if out.is_relative_to(Path(__file__).resolve().parents[1]):
    raise ValueError('Use a private output path outside the website')
with out.open('w') as f:
    for u,h in sorted(profiles.items()):
        assert all(d<'2017-01-01' for d,i in h)
        freq = Counter(x for d,i in h for x in labels[i])
        pantry = set(sorted(freq,key=lambda x:(-freq[x],x))[:10])
        pool = model.candidates(pantry,skip=seen[u])
        truth = pool & future[u]
        small += len(pool)<5
        missed += not truth
        if len(pool)<5 or not truth:
            continue
        eligible.update(pool)
        record = []
        for j in range(2):
            top = model.order(pool,pantry,j)[:5]
            covered[j].update(top)
            bits = [i in truth for i in top]
            metrics = sum(bits)/5, dcg(bits)/dcg([1]*min(5,len(truth)))
            scores[j].append(metrics)
            record.append([top,metrics])
        print(json.dumps(record),file=f)
print('under five',small,'no eligible positives (overlap possible)',missed,'included',len(scores[0]),'union',len(eligible))
for j,name in enumerate(['popularity','hybrid']):
    print(name,'P@5 NDCG@5 coverage',*map(mean,zip(*scores[j])),len(covered[j])/len(eligible))
delta = [b[0]-a[0] for a,b in zip(*scores)]
rng=random.Random(42)
q=quantiles([mean(rng.choices(delta,k=len(delta))) for _ in range(1000)],n=1000,method='inclusive')
print('difference and 95% interval',mean(delta), q[24],q[974])
