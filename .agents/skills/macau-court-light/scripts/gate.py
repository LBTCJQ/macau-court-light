import sys,json,hashlib,re
from pathlib import Path
from PIL import Image
k=sys.argv[1]
if not re.fullmatch('[A-Za-z0-9_-]+',k):raise SystemExit(2)
im=Path('examples/output/'+k+'.png')
with Image.open(im) as f:f.verify()
sha=hashlib.sha256(im.read_bytes()).hexdigest()
keys=[a+'.'+b for a in ['full','detail','cross'] for b in ['people','context','building']]
file=Path('tests/'+k+'-qa.json')
if '--template' in sys.argv:
 with file.open('x',encoding='utf8') as f:json.dump(dict(sha=sha,checks={x:['',''] for x in keys}),f,indent=2)
 print('Fill each pair with PASS, REVIEW or FAIL and a specific observation.');sys.exit()
if not file.exists():sys.exit('BLOCKED: missing review')
j=json.loads(file.read_text('utf-8-sig'))
if j['sha']!=sha or set(j['checks'])!=set(keys):sys.exit('BLOCKED: incomplete or stale review')
states=[]
for state,reason in j['checks'].values():
 if state not in ['PASS','REVIEW','FAIL'] or not reason.strip():sys.exit('BLOCKED: missing judgment')
 states.append(state)
verdict='FAIL' if 'FAIL' in states else 'REVIEW' if 'REVIEW' in states else 'PASS'
print(k,verdict,sha)
sys.exit({'PASS':0,'REVIEW':3,'FAIL':4}[verdict])
