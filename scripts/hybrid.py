from collections import Counter, defaultdict
from math import log, sqrt, fsum


class Ranker:
    def __init__(self, recipes, counts):
        self.items = recipes
        self.index = defaultdict(set)
        for i, labels in recipes.items():
            for label in labels:
                self.index[label].add(i)
        self.w = {x: (1 + log((1+len(recipes))/(1+len(ids))))**2
                  for x, ids in self.index.items()}
        self.norm = {i: self.length(s) for i,s in recipes.items()}
        peak = max(counts.values(), default=0) or 1
        self.pop = {i: counts.get(i,0)/peak for i in recipes}

    def length(self, labels):
        return sqrt(fsum(self.w[x] for x in labels))

    def candidates(self, pantry, banned=(), skip=()):
        ids = set()
        for x in pantry:
            ids.update(self.index.get(x, ()))
        for x in banned:
            ids.difference_update(self.index.get(x, ()))
        return ids.difference(skip)

    def order(self, ids, pantry, hybrid=True):
        query = self.w.keys() & set(pantry)
        norm = self.length(query)
        def key(i):
            p = self.pop[i]
            if hybrid and norm:
                dot = fsum(self.w[x] for x in query & self.items[i])
                p = .8*dot/(norm*self.norm[i]) + .2*p
            return -p, i
        return sorted(ids, key=key)
