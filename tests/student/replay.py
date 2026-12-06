from pathlib import Path
import json,sys,subprocess,hashlib
from datetime import datetime,timezone
def j(p):return json.loads(Path(p).read_text('utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
print(datetime.now(timezone.utc).isoformat(),'request replay only')
sk=Path('.agents/skills/macau-court-light')
for k in ['CJ1','CJ2','CJ4']:
 q=j('tests/'+k+'-request.json')
 r=j('tests/'+k+'-result.json')
 args=q['args'].copy();args['id']='replay_'+k
 cmd=[sys.executable,'-X','utf8',str(sk/'scripts/prepare.py')]
 for key,value in args.items():
  if value is not None:cmd+=['--'+key,value]
 data=json.loads(subprocess.check_output(cmd))
 for key in ['prompt','refs','ref_sha','brief_sha','skill_sha','script_sha','clearance_sha','gate_sha','clearance_m']:
  if q[key]!=data[key]:raise ValueError(k+' mismatch '+key)
 if sha(r['saved'])!=r['sha256'] or sha(sk/'scripts/gate4.py')!=r['gate4_sha']:raise ValueError(k)
 assert not Path(data['out']).exists()
 if k=='CJ1':
  i=cmd.index('--input');del cmd[i:i+2]
  err=subprocess.run(cmd,capture_output=True)
  assert err.returncode==2 and b'--input' in err.stderr and not Path(data['out']).exists()
  print('CJ3 omission replay: exit 2, no output')
 print(k,'identical prompt, ordered references, preflight, skill and stored output digest',r['sha256'])
for file in ['tests/verify.py','tests/student/recheck.py','tests/probe.py']:
 subprocess.run([sys.executable,'-X','utf8',file],check=True)
print('All archival checks passed. No image generation in this replay.')
