import numpy as np
from PIL import Image, ImageFilter
d="assets/work/strategy/"
W,H=2266,572
OX,OY=268,4  # panel-wide canvas; card positions kept relative to the old 736x284 box
plate=Image.new("RGBA",(W,H),(0,0,0,0))
def place(name,cx,cy,h,angle):
    cx+=OX; cy+=OY
    img=Image.open(d+name+".jpg").convert("RGB")
    r=h/img.height
    im=img.resize((round(img.width*r),round(h)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,40,2)).convert("RGBA")
    rot=im.rotate(angle,resample=Image.BICUBIC,expand=True)
    pad=220
    base=Image.new("L",(rot.width+2*pad,rot.height+2*pad),0); base.paste(rot.split()[3],(pad,pad))
    # soft cast shadow, light from the upper right like the comp
    far=base.filter(ImageFilter.GaussianBlur(52)).point(lambda v:int(min(255,v*1.15)))
    sh=Image.new("RGBA",base.size,(18,2,20,255)); sh.putalpha(far)
    plate.alpha_composite(sh,(int(cx-base.width/2-46),int(cy-base.height/2+92)))
    # tight contact shadow right under the card edge
    near=base.filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*0.6))
    sh2=Image.new("RGBA",base.size,(12,0,14,255)); sh2.putalpha(near)
    plate.alpha_composite(sh2,(int(cx-base.width/2-6),int(cy-base.height/2+10)))
    plate.alpha_composite(rot,(int(cx-rot.width/2),int(cy-rot.height/2)))
place("thankyou-grow",350,370,400,7)
place("card-back-open",1195,420,760,-6)
place("card-jason-wilson",915,415,790,4)
place("card-front-wordmark",630,300,370,-12)
plate.save("assets/plates/strategy-plate.png",optimize=True)
