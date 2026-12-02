import re, shutil, json, os
src='dist/sequence-preview/index.html'; out='.impeccable/review/hero-page'
shutil.rmtree(out, ignore_errors=True); os.makedirs(out+'/_astro')
html=open(src).read()
# drop analytics / speed-insights module (requests vercel endpoints that don't exist locally)
def _drop(m):
    body=m.group(0)
    return '' if re.search(r'vercel|insights|speed',body,re.I) and 'nav-motion-control' not in body else body
html=re.sub(r'<script type="module">.*?</script>',_drop,html,flags=re.S)
deps=set()
def fix(m):
    p=m.group(1); deps.add(p); return '_astro/'+p
html=re.sub(r'/_astro/([A-Za-z0-9_.\-]+)',fix,html)
html=html.replace('href="/favicon.svg"','')
html=html.replace('url(_astro/','url(')
open(out+'/index.html','w').write(html)
i=0
while i<len(sorted(deps)):
    for p in sorted(deps):
        if p.endswith('.css'):
            css=open('dist/_astro/'+p).read()
            for q in re.findall(r'/_astro/([A-Za-z0-9_.\-]+)',css): deps.add(q)
    i+=1
    break
for p in sorted(deps):
    d='dist/_astro/'+p
    if p.endswith('.css'):
        css=open(d).read(); css=re.sub(r'/_astro/([A-Za-z0-9_.\-]+)',r'\1',css); open(out+'/_astro/'+p,'w').write(css)
    else: shutil.copy(d,out+'/_astro/'+p)
manifest={"schemaVersion":2,"stage":"hero","id":"hero","title":"First viewport",
 "comp":{"path":".impeccable/mocks/decision/r2-the-sequence.png","width":1536,"height":1024},
 "components":[{"id":"first-viewport","name":"First viewport","medium":"HTML / CSS",
   "note":"Assembled first viewport: real Email 3 copy, 34% reply readout, real Strategy scans. Built page from src/pages/sequence-preview.astro, packaged from the static build.",
   "box":{"x":0,"y":0,"w":1,"h":1},
   "preview":{"kind":"page","path":out+"/index.html"},
   "dependencies":[out+'/_astro/'+p for p in sorted(deps)]}]}
json.dump(manifest,open('.impeccable/review/hero.json','w'),indent=1)
print(len(deps),'deps'); print([p for p in deps if p.endswith('.js')]); print('scripts left:',html.count('<script'))
