#!/usr/bin/env python3
"""Reproducible CruzanX Minecraft Short visual draft.
Original illustrated assets; NOT real Minecraft gameplay.
Requires Pillow, NumPy and FFmpeg. No voiceover is bundled.
"""
import math,random,os,subprocess,argparse
import numpy as np
from PIL import Image,ImageDraw,ImageFont

W,H,FPS,DURATION=720,1280,24,27
SPLITS=[0,4.5,10,15.6,21,27]
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
def ease(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def background():
 a=np.array([15,24,32],dtype=float); b=np.array([32,48,53],dtype=float)
 y=np.linspace(0,1,H)[:,None,None];z=np.broadcast_to(a*(1-y)+b*y,(H,W,3))
 return Image.fromarray(z.astype("uint8"),"RGB").convert("RGBA")
def poly(d,p,fill):d.polygon(p,fill=fill)
def cube(d,x,y,s=42,kind="grass"):
 pal={"grass":("#93c47d","#80593f","#664632"),"stone":("#b5b9b9","#667477","#829094"),"red":("#f08184","#aa454d","#d45861")}
 a,b,c=pal[kind];p=[(x,y),(x+s,y-s//3),(x+s*2,y),(x+s,y+s//3)]
 poly(d,p,a);poly(d,[p[3],p[2],(x+2*s,y+s),(x+s,y+s+s//3)],c)
 poly(d,[p[0],p[3],(x+s,y+s+s//3),(x,y+s)],b)
def terrain(d):
 for j in range(9):
  for i in range(8):
   x=int(-240+i*105+j*9);y=int(940+j*30-i*12)
   cube(d,x,y,43,"grass" if (i*3+j)%9 else "stone")
def pixel_world():
 im=Image.new("RGBA",(400,300),"#8bb6ce");d=ImageDraw.Draw(im)
 d.ellipse((310,40,365,95),fill="#f5d58e")
 d.polygon([(0,180),(110,142),(190,161),(300,175),(400,142),(400,300),(0,300)],fill="#72a66f")
 for x in range(0,400,20):
  top=int(181+20*math.sin(x/49)+10*math.cos(x/25))
  for y in range(top,300,20):
   d.rectangle((x,y,x+20,y+20),fill="#739e5c" if y==top else ("#8a654a" if y<top+45 else "#777f80"),outline="#40564d",width=1)
 d.rectangle((98,82,117,185),fill="#71503e")
 for a,b,c,e in [(63,53,152,95),(78,30,135,65),(72,83,146,116)]:
  d.rectangle((a,b,c,e),fill="#4a8153",outline="#315b3e",width=2)
 return im
WORLD=pixel_world()
def monitor(im,d,x,y,w,h):
 d.rounded_rectangle((x+9,y+12,x+w+9,y+h+12),radius=24,fill=(3,6,9,110))
 d.rounded_rectangle((x,y,x+w,y+h),radius=20,fill="#53626a",outline="#9cadab",width=5)
 im.alpha_composite(WORLD.resize((w-34,h-34),Image.Resampling.NEAREST),(x+17,y+17))
 d.rectangle((x+w//2-8,y+h,x+w//2+8,y+h+46),fill="#637a7d")
 d.rounded_rectangle((x+w//3,y+h+40,x+w*2//3,y+h+53),radius=5,fill="#60797d")
def text(d,s,y,size=56,col="#f7f7ee"):
 font=ImageFont.truetype(FONT,size);bx=d.textbbox((0,0),s,font=font)
 x=(W-(bx[2]-bx[0]))//2
 d.text((x,y+3),s,font=font,fill="#0b141a",stroke_width=4,stroke_fill="#0b141a")
 d.text((x,y),s,font=font,fill=col)
def pill(d,s,y,col="#f9f5e9",size=35):
 f=ImageFont.truetype(FONT,size);width=d.textbbox((0,0),s,font=f)[2];x=(W-width)//2
 d.rounded_rectangle((x-19,y-10,x+width+19,y+size+12),radius=10,fill="#111f27",outline="#61726a",width=2)
 d.text((x,y),s,font=f,fill=col)
def frame(t):
 scene=next(i for i in range(5) if SPLITS[i]<=t<SPLITS[i+1])
 st=t-SPLITS[scene];im=background();d=ImageDraw.Draw(im,"RGBA")
 d.ellipse((90,-420,980,420),fill=(126,169,143,20))
 if scene in [0,2,3,4]:terrain(d)
 if scene==0:
  text(d,"MINECRAFT",108,75);text(d,"INSIDE MINECRAFT?",203,51,"#91d29d")
  z=1+.07*ease(st/4.5);w,h=int(530*z),int(365*z)
  monitor(im,d,(W-w)//2,int(405-st*11),w,h)
  pill(d,"YES. INSIDE THE GAME.",1080)
 elif scene==1:
  text(d,"ACTUAL COMPUTER",134,63)
  for j in range(5):
   for i in range(4):
    x=45+i*171+(j%2)*8;y=370+j*145
    cube(d,x,y,39,"stone" if (i+j)%2 else "grass")
  segs=[]
  for j in range(5):
   for i in range(3):
    x=96+i*171+(j%2)*8;y=415+j*145
    segs.append(((x,y),(x+158,y)))
  for a,b in segs[:int(len(segs)*ease(st/4.3))]:
   d.line([a,b],fill="#eb6c5e",width=9)
  pill(d,"BUILT FROM REDSTONE",1080,"#fed29b")
 elif scene==2:
  text(d,"IT RUNS A",126,70);text(d,"TINY GAME",216,85,"#a9d58b")
  for j in range(5):
   for i in range(4):
    if(i+j)%4:cube(d,28+i*171,360+j*117,39,"stone")
  monitor(im,d,110,int(466-14*math.sin(st)),504,357)
  pill(d,"YOU CAN MINE AND BUILD",1080)
 elif scene==3:
  text(d,"DIG. CRAFT. BUILD.",129,56)
  monitor(im,d,41,344,638,517)
  x=358+int(72*math.sin(st*1.7));y=623+int(22*math.sin(st*2.5))
  d.line((x-38,y+34,x+27,y-36),fill="#423b3e",width=15)
  d.line((x-12,y-36,x+50,y-34),fill="#c8d1d1",width=18)
  if int(st*2.9)%3==2:
   for k in range(3):d.rectangle((x+50+k*15,y+14+k*8,x+66+k*15,y+30+k*8),fill="#e6b975")
  pill(d,"A GAME INSIDE A GAME",1083)
 else:
  text(d,"ONE FRAME?",128,82)
  d.ellipse((140,316,580,755),fill="#e8ece8",outline="#35464d",width=22)
  cx,cy=360,537
  for k in range(12):
   a=k*math.pi/6;d.line((cx+162*math.sin(a),cy-162*math.cos(a),cx+181*math.sin(a),cy-181*math.cos(a)),fill="#41515a",width=8)
  a=st*math.pi*2/5;d.line((cx,cy,cx+132*math.sin(a),cy-132*math.cos(a)),fill="#bc5952",width=13)
  d.line((cx,cy,cx+81*math.sin(.3*a),cy-81*math.cos(.3*a)),fill="#334950",width=16)
  d.ellipse((cx-12,cy-12,cx+12,cy+12),fill="#334950")
  pill(d,"COULD TAKE DAYS.",863,"#ffcd77",54)
  monitor(im,d,240,950,245,174)
  if st>4:text(d,"LOADING... AGAIN.",1175,27,"#b2dfd1")
 if scene and st<.12:
  d.rectangle((0,0,W,H),fill=(4,10,13,int(110*(1-ease(st/.12)))))
 return im.convert("RGB")
def main():
 p=argparse.ArgumentParser();p.add_argument("--output",default="renders/CruzanX_Minecraft_Visual_Draft.mp4");args=p.parse_args()
 os.makedirs(os.path.dirname(args.output) or ".",exist_ok=True)
 cmd=["ffmpeg","-y","-hide_banner","-loglevel","error","-f","rawvideo","-pixel_format","rgb24","-video_size",f"{W}x{H}","-framerate",str(FPS),"-i","-","-vf","scale=1080:1920:flags=lanczos,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","20","-r",str(FPS),"-movflags","+faststart",args.output]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for i in range(FPS*DURATION):proc.stdin.write(frame(i/FPS).tobytes())
 finally:proc.stdin.close()
 if proc.wait()!=0:raise RuntimeError("FFmpeg failed")
 print(args.output)
if __name__=="__main__":main()
