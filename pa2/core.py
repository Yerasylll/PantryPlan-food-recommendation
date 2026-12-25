from itertools import product
from collections import Counter
from math import log, sqrt

DATA = {i: (g,s,t) for i,(g,s,t) in enumerate(product(
    ['grain'+str(i) for i in range(30)], ['sauce'+str(i) for i in range(10)],
    ['topping'+str(i) for i in range(5)]))}
DF = Counter(x for row in DATA.values() for x in row)
W = {x:(1+log((1+len(DATA))/(1+n)))**2 for x,n in DF.items()}


def rank(pantry, banned, counts):
    p,b = set(pantry),set(banned)
    if not (p|b) <= W.keys():
        raise ValueError('Unknown ingredient')
    norm = sum(W[x] for x in p)
    peak = max(counts.values(),default=0) or 1
    cards = []
    for i,row in DATA.items():
        match = p.intersection(row)
        if b.intersection(row) or not match:
            continue
        sim = sum(W[x] for x in sorted(match))/sqrt(norm*sum(W[x] for x in row))
        score = .8*sim + .2*counts.get(i,0)/peak
        cards.append((score,i,sorted(match)))
    return [dict(id=i,items=DATA[i],matches=m,excluded=sorted(b))
            for _,i,m in sorted(cards,key=lambda c:(-c[0],c[1]))[:10]]


def grocery(plan):
    if len(plan)>14 or any(type(i)!=int or i not in DATA for i in plan):
        raise ValueError('Invalid plan')
    return dict(sorted(Counter(x for i in plan for x in DATA[i]).items()))
