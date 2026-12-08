import subprocess, json, sys, os, re
from concurrent.futures import ThreadPoolExecutor
T = os.path.expanduser('~/.hermes/skills/creative/fal-models/scripts/fal_tool.py')
OUT = os.path.expanduser('~/projects/toonstudio-site-v3/img'); os.makedirs(OUT, exist_ok=True)
STYLE = ("Premium casino slot game art, top-tier studio production quality. Stylised 3D-painted look with hand-polished finish, rich volumetric lighting, strong rim light, deep layered depth with atmospheric haze, crisp silhouettes, saturated but controlled palette, glossy materials with accurate specular highlights, subtle bloom, high micro-detail, clean edges. No text, no letters, no numbers, no card ranks, no watermarks, no signatures. ")
P = json.load(open(os.path.join(os.path.dirname(__file__), 'prompts.json')))

def run(id, prompt, ar, refs=()):
    ep = 'fal-ai/nano-banana-pro/edit' if refs else 'fal-ai/nano-banana-pro'
    inp = {"prompt": prompt, "aspect_ratio": ar, "resolution": "2K"}
    cmd = ['python3', T, 'run', ep, '--input', json.dumps(inp), '--est-units', '1']
    for r in refs: cmd += ['--file', 'image_urls[]=' + os.path.join(OUT, r + '.png')]
    o = subprocess.run(cmd, capture_output=True, text=True, timeout=400)
    m = re.search(r'"files": \["([^"]+)"', o.stdout)
    if not m: print(id, 'FAIL', (o.stdout + o.stderr)[-300:]); return
    subprocess.run(['cp', m.group(1), os.path.join(OUT, id + '.png')]); print(id, 'ok')

stage = sys.argv[1]
jobs = [j for j in P if str(j['stage']) == stage and (len(sys.argv) < 3 or j['id'] in sys.argv[2:])]
with ThreadPoolExecutor(4) as ex:
    for j in jobs:
        ex.submit(run, j['id'], (STYLE if j.get('style', True) else '') + j['prompt'], j['ar'], j.get('refs', []))
