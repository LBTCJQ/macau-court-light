import argparse,json,hashlib,re
from pathlib import Path
from datetime import datetime,timezone
from PIL import Image
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser()
for arg in ['input','view','light','brief','id']:p.add_argument('--'+arg,required=True)
p.add_argument('--style');p.add_argument('--refine',default='')
a=p.parse_args()
views={'axo':'Exact orthographic elevated axonometric. Complete main building group within a realistic surrounding Macau city block. No horizon. Keep every stepped cross-shaped tower and all rooftop service boxes.',
'plan':'Strict vertical orthographic roof plan. Flat top-down, no visible facades, no tilt. Trace the exact L-shaped podium and all twelve cruciform roof shapes. Keep the roof boxes. People seen from overhead only.',
'elevation':'Perfectly flat straight-on orthographic elevation, no side walls visible, parallel horizontal lines. Preserve stepped skyline, rooftop boxes and two-storey retail plinth. Front and back rows distinguished by light.',
'street':'Architectural street photograph, exact perspective, crop and vanishing point. Prioritize the intimate scale of the two-level shopfront, quiet interior light and pedestrians. No signage or text.'}
if a.view not in views or a.light not in ['day','dusk']:p.error('Unsupported view or light')
if not re.fullmatch('[A-Za-z0-9_-]+',a.id):p.error('Invalid ID')
if Path(a.input)!=Path('examples/input/'+a.view+'.png') or not Path(a.input).is_file():p.error('Missing or mismatched view')
if not Path(a.brief).is_file():p.error('Missing material brief')
brief=Path(a.brief).read_text('utf8').strip()
if not brief:p.error('Empty material brief')
geo=Path('examples/input/clearance.json')
g=json.loads(geo.read_text())
from math import hypot
if len(g['anchors'])!=6 or not g['boxes']:p.error('Incomplete clearance data')
dist=[min(hypot(max(x0-x,0,x-x1),max(y0-y,0,y-y1)) for x0,y0,x1,y1 in g['boxes']) for x,y in g['anchors']]
if min(dist)<=.45:p.error('Figure intersects building clearance envelope')
refs=[a.input,'examples/input/context.png']+([a.style] if a.style else [])
for f in refs:
 with Image.open(f) as im:im.verify()
out='examples/output/'+a.id+'.png'
if Path(out).exists():p.error('Output exists')
light='Airy luminous morning, soft pale blue sky and white clouds where visible, soft diffuse natural light.' if a.light=='day' else 'Light pastel early evening, very pale peach and periwinkle sky where visible, misty distant skyline, soft light inside just a few shops. Keep high exposure.'
prompt='Edit reference 1 into a premium photoreal architectural visualization. Match its geometry, framing and camera. '+views[a.view]+' '+brief+' '+light+' '+a.refine
prompt+=' Reference 2 is a site location diagram ONLY, teal is subject, grey neighbors. Never reproduce diagram style. Surround subject with a plausible lived-in Macau district: streets, stone curbs, crosswalk, restrained trees, nearby apartment blocks with realistic urban depth. Keep main architecture legible. No isolated model, blank void, sea or infinite plaza. Ground all people on clear sidewalk with contact shadows, correct scale and separate limbs. No clipping, floating, distorted windows or mismatched perspective.'
if a.view in ['street','elevation']:prompt+=' Fill visible sky with layered atmospheric clouds appropriate to the light, believable distant skyline and adjacent buildings. Preserve silhouette. Street view has an active road and sidewalk receding to the right.'
else:prompt+=' Surround edges with street and cropped neighboring buildings seen from exactly the same angle. No sky or horizon.'
if a.style:prompt+=' Reference 3 is a material guide only. Match its facade rhythm and finishes.'
skill=Path('.agents/skills/macau-court-light/SKILL.md')
print(json.dumps(dict(clearance_m=dist,clearance_sha=digest(geo),gate_sha=digest(Path(__file__).with_name('gate.py')),utc=datetime.now(timezone.utc).isoformat(),skill=str(skill.as_posix()),skill_sha=digest(skill),script_sha=digest(__file__),brief_sha=digest(a.brief),args=vars(a),refs=refs,ref_sha=[digest(x) for x in refs],prompt=prompt,out=out),ensure_ascii=False))
