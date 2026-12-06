from pathlib import Path
import tempfile,subprocess,sys,shutil,json
root=Path.cwd()
with tempfile.TemporaryDirectory() as d:
 base=Path(d);shutil.copytree('.agents',base/'.agents')
 shutil.copytree('examples/input',base/'examples/input')
 out=base/'examples/output';out.mkdir()
 (base/'tests').mkdir()
 shutil.copy('examples/output/T1.png',out/'probe.png')
 def run(args,code):
  r=subprocess.run([sys.executable,'.agents/skills/macau-court-light/scripts/'+args[0],*args[1:]],cwd=d,capture_output=True,text=True)
  print(' '.join(args),r.returncode,r.stdout.strip(),r.stderr.strip())
  assert r.returncode==code
 run(['gate.py','probe'],1)
 run(['gate.py','probe','--template'],0)
 run(['gate.py','probe'],1)
 f=base/'tests/probe-qa.json'
 a=json.loads(f.read_text());a['sha']='0'*64;f.write_text(json.dumps(a))
 run(['gate.py','probe'],1)
 f=base/'examples/input/clearance.json'
 g=json.loads(f.read_text());g['anchors'][0]=[200,200];f.write_text(json.dumps(g))
 run('prepare.py --input examples/input/street.png --view street --light day --brief examples/input/material.txt --id bad'.split(),2)
 assert not (out/'bad.png').exists()
print('Four deliberate boundary probes passed in a temporary copy.')
