"""Diagnostic control added after the original R1 trial."""
from core import rank, DATA

bad = 0
for j in range(20):
    pantry = ['grain'+str(j), 'sauce'+str(j%10)]
    ban = 'topping'+str(j%5)
    counts = {i:1000000 if ban in row else i for i,row in DATA.items()}
    unfiltered = rank(pantry, [], counts)
    bad += sum(ban in c['items'] for c in unfiltered)
print('Without exclusions:',bad,'of 200 cards contain the banned label')
