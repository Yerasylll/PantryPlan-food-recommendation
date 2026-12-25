from html import escape
from core import rank,grocery,DATA

def page(p='grain0, sauce0', b='topping0', plan=''):
    ids = list(map(int,plan.split(','))) if plan else []
    items = grocery(ids)
    parse = lambda s:[x.strip() for x in s.split(',') if x.strip()]
    cards = rank(parse(p),parse(b),{i:i for i in DATA})
    if any(set(DATA[i]) & set(parse(b)) for i in ids):
        ids,items = [],{}
    h = f"""<!doctype html><meta charset="utf-8"><title>PantryPlan</title>
<style>body{{max-width:850px;margin:4% auto;font:17px/1.6 system-ui;color:#163c32;background:#faf9f3}}
input,button{{padding:8px;margin:4px}}button{{background:#165441;color:white;border:0;border-radius:6px}}
article{{border-top:1px solid #bbb;padding:7px}}</style><h1>PantryPlan</h1>
Synthetic demo · grain0–29, sauce0–9, topping0–4. Each item uses one unit.
<form method="post">Pantry <input name="p" value="{escape(p)}"> Exclude <input name="b" value="{escape(b)}">
<button name="plan" value="">Rank and reset plan</button><h2>Plan and grocery list</h2>
{', '.join('#'+str(x) for x in ids) or 'Choose a recipe'}<br>
{' · '.join(f'{x} × {n}' for x,n in items.items())}<h2>Matches</h2>"""
    for c in cards:
        nxt = ','.join(map(str,ids+[c['id']]))
        h += f"""<article><b>#{c['id']} {', '.join(c['items'])}</b>
        <button name="plan" value="{nxt}" {'disabled' if len(ids)>=14 else ''}>Add</button>
        <br>Uses {', '.join(c['matches'])} · excludes {', '.join(c['excluded']) or 'nothing'}</article>"""
    return h + ('' if cards else 'No eligible recipes') + '</form>'
