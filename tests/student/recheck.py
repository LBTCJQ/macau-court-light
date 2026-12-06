from pathlib import Path
import json,subprocess,sys,tempfile,shutil,hashlib
root=Path.cwd()
def j(p):return json.loads(Path(p).read_text('utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
a,b=[j('tests/CJ'+str(i)+'-request.json') for i in [1,2]]
assert a['args']['light']=='day' and b['args']['light']=='dusk'
for key in ['refs','ref_sha','skill_sha','script_sha','brief_sha','clearance_sha','gate_sha']:
 assert a[key]==b[key]
assert {k for k in a['args'] if a['args'][k]!=b['args'][k]}=={'id','light'}
assert 'exit=2 file=False' in Path('tests/student/CJ3.txt').read_text('utf-8-sig')
assert not Path('examples/output/CJ3.png').exists()
sk=Path('.agents/skills/macau-court-light')
assert (sk/'SKILL.md').read_text('utf8')==Path('tests/student/skill-read.txt').read_text('utf-8-sig')
print('CJ1/CJ2: identical input references, material and refinement. Only light and id differ. CJ3: blocked.')
gate=root/sk/'scripts/gate4.py'
for k in ['CJ1','CJ2','CJ4']:
 assert sha(gate)==j('tests/'+k+'-result.json')['gate4_sha']
 r=subprocess.run([sys.executable,str(gate),k],capture_output=True,text=True)
 assert r.returncode in [0,3,4]
 print(r.stdout.strip())
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);(t/'tests').mkdir();(t/'examples/output').mkdir(parents=True)
 for k,px in [('E1',[60,96]),('E2',[32,90]),('E3',[33,89])]:
  shutil.copy('examples/output/'+k+'.png',t/'examples/output')
  shutil.copy('tests/'+k+'-request.json',t/'tests')
  qa=j('tests/'+k+'-qa.json');qa['elevation_px']=px
  f=t/'tests'/(k+'-qa.json')
  def run(code):
   f.write_text(json.dumps(qa),encoding='utf8')
   r=subprocess.run([sys.executable,str(gate),k],cwd=t,capture_output=True,text=True)
   assert r.returncode==code,r.stderr
  run(4);print(k,px,'ratio',round(px[0]/px[1],3),'FAIL')
 # Synthetic conditions isolate the threshold from other visual checks.
 qa['checks']={x:['PASS','synthetic fixture'] for x in qa['checks']}
 for px,code in [([170,1000],0),([255,1000],0),([169,1000],4),([256,1000],4),(None,3)]:
  qa['elevation_px']=px;run(code);print('synthetic',px,'exit',code)
