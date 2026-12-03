import json
import re
from pathlib import Path

p, = Path('/input').glob('*.in')
d = json.loads(p.read_text())
w = lambda s: re.findall(r'[^\W_]+', s)
c = lambda s: [x for x in w(s) if x[0].isupper() and x != 'I']
m = {x.lower() for x in w(d['message']) if len(x) >= 3}
n = []
for h in d['history']:
    if h.startswith('user: '):
        s = h[6:]
        if m.intersection(x.lower() for x in w(s) if len(x) >= 3):
            n.extend(c(s))
a = dict(happy='yay', sad='hug', tired='nap', anxious='calm', angry='vent', excited='hype', lonely='visit', bored='game')
r = []
for x in c(d['message']):
    for i in range(0, len(x), 100):
        t = x[i:i + 100]
        if r and len(r[-1]) + 1 + len(t) <= 100:
            r[-1] += ' ' + t
        else:
            r.append(t)
s = ', '.join([d['name'], *n, a[d['mood']]]) + '!'
h = next((h[11:] for h in reversed(d['history']) if h.startswith('companion: ')), None)
if h is not None and [x.lower() for x in w(s)] == [x.lower() for x in w(h)]:
    s += ' oh'
o = {'reply': s, 'remember': r}
q = Path('/output')
q.mkdir(parents=True, exist_ok=True)
(q / (p.stem + '.out')).write_text(json.dumps(o, ensure_ascii=False) + '\n')
