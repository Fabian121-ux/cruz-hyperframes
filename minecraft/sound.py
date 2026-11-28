import numpy as np, wave
from pathlib import Path
SR=44100; duration=20; n=SR*duration
rng=np.random.default_rng(2709)
t=np.arange(n,dtype=np.float64)/SR
l=np.zeros(n,dtype=np.float64);r=np.zeros(n,dtype=np.float64)
def inject(snd,start,vol=.3,pan=0):
 i=round(start*SR);z=min(len(snd),n-i)
 if i<0 or z<=0:return
 l[i:i+z]+=snd[:z]*vol*np.sqrt((1-pan)/2)
 r[i:i+z]+=snd[:z]*vol*np.sqrt((1+pan)/2)
def click(start,pitch=420,level=.25,pan=0):
 du=.15;u=np.arange(int(du*SR))/SR
 snd=np.sin(2*np.pi*(pitch*u+120*u*u))*np.exp(-u*34)+rng.normal(0,.18,len(u))*np.exp(-u*65)
 inject(snd,start,level,pan)
def thud(start,level=.32,pan=0):
 du=.4;u=np.arange(int(du*SR))/SR
 snd=(np.sin(2*np.pi*(72*u+24*u*u))+.4*np.sin(2*np.pi*135*u))*np.exp(-u*16)+.25*rng.normal(size=len(u))*np.exp(-u*42)
 inject(snd,start,level,pan)
def sweep(start,duration=1.2,level=.20,to=1):
 m=int(duration*SR);u=np.arange(m)/SR
 raw=rng.normal(0,1,m)
 smooth_noise=np.convolve(raw,np.ones(24)/24,mode='same')
 carrier=np.sin(2*np.pi*(120*u+140*u*u/duration))*.2
 env=(np.sin(np.pi*u/duration)**1.7)
 snd=(smooth_noise*.8+carrier)*env
 inject(snd,start,level,-.35*to)
 inject(snd,start+.04,level,.35*to)
hum=(np.sin(2*np.pi*53*t)*.019 + np.sin(2*np.pi*81*t)*.012)*(.75+.25*np.sin(2*np.pi*.17*t))
l+=hum;r+=hum*.94
sweep(.0,1.35,.21,1);thud(.45,.22)
sweep(2.25,1.5,.3,-1);thud(4.84,.36)
for i,v in enumerate(np.arange(4.3,14.4,.28)):
 click(float(v),pitch=330+(i%5)*45,level=.14+(i%3)*.03,pan=-.45+.9*((i%12)/11))
for tt in [5.36,6.02,6.77,7.49,8.15,9.03,9.91,11.29,12.7]:thud(tt,.16,pan=.25)
sweep(9.6,1.5,.26,1);sweep(13.55,1.2,.24,-1)
for k,tt in enumerate(np.arange(14.7,19.45,.42)):
 click(float(tt),pitch=570+(k%3)*60,level=.095,pan=(-.3 if k%2 else .3))
thud(19.0,.40);click(19.23,800,.19)
fade=np.minimum(1,t/.05)*np.minimum(1,(20-t)/.5)
l*=fade;r*=fade
stereo=np.stack([l,r],axis=-1);peak=np.max(np.abs(stereo))
stereo=np.clip(stereo/max(peak/.78,1),-.95,.95)
out=Path(__file__).parent/'foley.wav'
with wave.open(str(out),'wb') as f:
 f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((stereo*32767).astype('<i2').tobytes())
print("Generated original sound effects:",out,out.stat().st_size)
