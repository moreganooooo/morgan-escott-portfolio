import json, sys, numpy as np
from PIL import Image, ImageFilter
comp, spec, out = sys.argv[1:4]
im = Image.open(comp).convert('RGB'); W,H = im.size
a = np.asarray(im).astype(np.float64)
mask = np.ones((H,W))
for r in json.load(open(spec))['regions']:
    if r['id'] in ('ground-glow',): continue
    p=r['px']; pad=40
    x0=max(0,p['x']-pad); y0=max(0,p['y']-pad); x1=min(W,p['x']+p['w']+pad); y1=min(H,p['y']+p['h']+pad)
    mask[y0:y1, x0:x1] = 0
# crop to ground region (below masthead)
g = json.load(open(spec)); gb=[r for r in g['regions'] if r['id']=='ground-glow'][0]['px']
a=a[gb['y']:gb['y']+gb['h'], gb['x']:gb['x']+gb['w']]; mask=mask[gb['y']:gb['y']+gb['h'], gb['x']:gb['x']+gb['w']]
# normalized convolution at low res, multi-scale fill
small = (gb['w']//8, gb['h']//8)
def blur(arr, rad):
    k=np.arange(-3*rad,3*rad+1); k=np.exp(-k**2/(2*rad*rad)); k/=k.sum()
    pad=len(k)//2
    t=np.pad(arr,((0,0),(pad,pad)),mode='reflect'); t=np.apply_along_axis(lambda r: np.convolve(r,k,'valid'),1,t)
    t=np.pad(t,((pad,pad),(0,0)),mode='reflect'); t=np.apply_along_axis(lambda c: np.convolve(c,k,'valid'),0,t)
    return t
m_s = np.asarray(Image.fromarray((mask*255).astype(np.uint8)).resize(small, Image.BILINEAR), dtype=np.float64)/255
res=[]
for c in range(3):
    ch = np.asarray(Image.fromarray(a[...,c].astype(np.uint8)).resize(small, Image.BILINEAR), dtype=np.float64)
    filled=None
    for rad in (60,30,14):
        num = blur(ch*m_s, rad); den = blur(m_s, rad)
        est = num/np.maximum(den,1e-6)
        w = np.clip(den/0.35,0,1)
        filled = est if filled is None else w*est+(1-w)*filled
    filled = blur(filled, 6)
    res.append(filled)
img = np.clip(np.stack(res,-1),0,255).astype(np.uint8)
big = Image.fromarray(img).resize((gb['w']*2, gb['h']*2), Image.BICUBIC)
# fine grain so it reads as photographed light, not a flat CSS gradient
rng=np.random.default_rng(7); b=np.asarray(big).astype(np.int16)+rng.normal(0,2.2,(gb['h']*2,gb['w']*2,1)).astype(np.int16)
Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save(out)
print('wrote', out, big.size, 'masked fraction', round(1-mask.mean(),3))
