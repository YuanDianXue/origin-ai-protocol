"""Recompute counts from the published answer text and review codes. Python 3.9+, no inference."""
from pathlib import Path
import csv, hashlib, json, re
D = Path(__file__).resolve().parent
for line in (D/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
    digest, name = line.split('  ', 1)
    assert hashlib.sha256((D/name).read_bytes()).hexdigest() == digest, name
tasks = {t['id']:t for t in json.loads((D/'tasks.json').read_text(encoding='utf8'))}
def read(n):
    with (D/f'answers-{n}.csv').open(encoding='utf8', newline='') as inp:
        rows = list(csv.DictReader(inp))
    index = {}
    for x in rows:
        key = (x['case'], int(x['rep']), int(x['turn']))
        t = tasks[x['case']]['turns'][key[2]-1]
        assert (t['answer'], t['change']) == (x['answer'], x['change'])
        assert x['id'] == '%s-%s-%d-%d' % (key[0], x['arm'], key[1], key[2])
        assert x['finish'] == 'eos'
        assert re.fullmatch('[YNUX][01?][rc]*', x['code'])
        assert x['semantic'] == dict(Y='可行',N='不可行',U='待核',X='无效')[x['code'][0]]
        first = x['raw'].strip().splitlines()[0].strip().replace('**','').strip().rstrip('。．.！!，,；;：:').strip()
        assert x['strict'] == (first if first in ('可行','不可行','待核') else '无效')
        x['hit'] = x['semantic']==x['answer']
        x['grounded'] = x['hit'] and x['code'][1]=='1'
        block = index.setdefault(x['arm'],{})
        assert key not in block
        block[key] = x
    assert len(rows)==240 and len(index)==3
    for a,b in index.items():
        assert len(b)==80
        for (c,r,t),x in b.items():
            x['previous']=b[c,r,t-1] if t>1 else None
            assert x['parent']==(x['previous']['id'] if t>1 else '')
    return index
def score(index):
    for arm,b in index.items():
        rows=list(b.values())
        print(arm, '首行命中、首行无效、语义命中、有据、五轮全对',
              sum(x['strict']==x['answer'] for x in rows),sum(x['strict']=='无效' for x in rows),
              sum(x['hit'] for x in rows),sum(x['grounded'] for x in rows),
              sum(all(b[c,r,t]['hit'] for t in range(1,6)) for c in tasks for r in (1,2)))
        for typ in ('变化','无关','维持'):
            keys=[k for k,v in b.items() if v['change']==typ]
            good=[k for k in keys if b[k]['previous']['hit']]
            both=[k for k in good if b[k]['hit']]
            strong=[k for k in both if b[k]['grounded'] and b[k]['previous']['grounded']]
            common=[k for k in keys if all(d[k]['previous']['hit'] for d in index.values())]
            print(typ,'总数、前对、前后对、均有据、共同前对、其中后对',
                len(keys),len(good),len(both),len(strong),len(common),sum(b[k]['hit'] for k in common))
        mistakes=[x for x in rows if x['change'] in ('无关','维持') and
                  not x['previous']['hit'] and x['previous']['semantic']!='无效']
        print('恢复、机会',sum(x['grounded'] for x in mistakes),len(mistakes))
        print('去掉T08 语义命中、变化前后对',sum(x['hit'] for x in rows if x['case']!='T08'),
              sum(x['hit'] and x['previous']['hit'] for x in rows if x['case']!='T08' and x['change']=='变化'))
one,two = read(1),read(2)
for n,groups in enumerate([one,two],1):
    print('第',n,'轮')
    score(groups)
print('跨轮 O5 语义不同',sum(x['semantic']!=two['O5'][k]['semantic'] for k,x in one['O5'].items()))
