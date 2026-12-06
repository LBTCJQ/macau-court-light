from pathlib import Path
from PIL import Image
import hashlib,json,subprocess,sys
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
sk=Path('.agents/skills/macau-court-light/SKILL.md')
old=Path('tests/history/B3-source.txt')
assert old.read_text('utf8')==Path('tests/skill-read.txt').read_text('utf-8-sig')
runs=list(Path('tests').glob('*-result.json'))
assert len(runs)>=2
for f in sorted(runs):
 r=json.loads(f.read_text('utf8'));q=json.loads(Path(r['request']).read_text('utf-8-sig'))
 assert sha(sk if q['skill_sha']==sha(sk) else old)==q['skill_sha'] and sha(sk.parent/'scripts/prepare.py')==q['script_sha']
 assert sha('examples/input/clearance.json')==q['clearance_sha']
 assert sha(sk.parent/'scripts/gate.py')==q['gate_sha']
 g=subprocess.run([sys.executable,str(sk.parent/'scripts/gate.py'),q['args']['id']])
 assert g.returncode in (0,3,4)
 assert sha(q['args']['brief'])==q['brief_sha']
 assert list(map(sha,q['refs']))==q['ref_sha']
 assert r['saved']==q['out'] and sha(r['saved'])==r['sha256']
 with Image.open(r['saved']) as im:
  print(q['args']['id'],im.format,im.size,r['sha256'][:16]);im.verify()
 assert r['preflight_exit']==0
assert 'exit=2 file=False' in Path('tests/T3.txt').read_text('utf-8-sig')
assert not Path('examples/output/T3.png').exists()
print('T3: no file. Integrity check only, no AI regeneration.')
