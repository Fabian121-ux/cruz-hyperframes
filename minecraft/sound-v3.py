"""Original synchronized Foley for the CruzanX Minecraft V3 animation."""
import numpy as np, wave
from pathlib import Path
SR=44100; DUR=20; n=SR*DUR
rng=np.random.default_rng(10734)
t=np.arange(n)/SR; L=np.zeros(n); R=np.zeros(n)
def add(s,at,vol=.3,pan=0):
 i=int(at*SR); end=min(n,i+len(s))
 if i<0 or end<=i:return
 z=s[:end-i]*vol
 L[i:end]+=z*np.sqrt((1-pan)/2);R[i:end]+=z*np.sqrt((1+pan)/2)
def tone(at,hz=180,dur=.16,vol=.28,pan=0,decay=22):
 z=np.arange(int(dur*SR))/SR
 add((np.sin(2*np.pi*hz*z)+.25*np.sin(2*np.pi*hz*2.01*z))*np.exp(-decay*z),at,vol,pan)
def thud(at,vol=.32,hz=65,pan=0):
 z=np.arange(int(.35*SR))/SR
 add((np.sin(2*np.pi*(hz*z+19*z*z))+rng.standard_normal(len(z))*.24)*np.exp(-z*18),at,vol,pan)
def impact(at,vol=.5):
 z=np.arange(int(.62*SR))/SR
 noisy=np.convolve(rng.standard_normal(len(z)),np.ones(8)/8,'same')
 add((.8*noisy*np.exp(-z*23)+.2*np.sin(2*np.pi*(69*z+14*z*z))*np.exp(-z*11)),at,vol,-.12)
 for k in range(11):tone(at+.035+k*.023,hz=300+(k*33)%250,dur=.07,vol=.055,pan=(k%4-1.5)/2,decay=40)
def rise(at,dur=.75,vol=.3,pan=0):
 z=np.arange(int(dur*SR))/SR
 phi=2*np.pi*(110*z+200*z*z/dur)
 noise=np.convolve(rng.standard_normal(len(z)),np.ones(12)/12,'same')
 add((.35*np.sin(phi)+noise*.7)*np.sin(np.pi*z/dur)**1.5,at,vol,pan)
def crackle(at,dur=.8,vol=.2,pan=0):
 z=np.arange(int(dur*SR))/SR
 add(np.convolve(rng.standard_normal(len(z)),np.ones(6)/6,'same')*np.exp(-z*2),at,vol,pan)
base=(np.sin(2*np.pi*46*t)*.010+np.sin(2*np.pi*69*t)*.007)*(.65+.35*np.cos(2*np.pi*.15*t))
L+=base;R+=base*.9
for a in [.20,.41,.64]:thud(a,.12,90,pan=-.25)
rise(.93,.35,.21,-.35);tone(1.32,200,.10,.12,-.20)
rise(1.46,.39,.30,-.22);impact(1.93,.75);crackle(2.01,.67,.16,.40)
rise(2.50,1.1,.42,.42);thud(3.05,.22);thud(3.35,.18)
for k,a in enumerate(np.arange(3.38,4.58,.11)):tone(float(a),270+60*(k%6),.10,.10,pan=-.7+k*.13,decay=29)
rise(4.65,.9,.25,-.35)
for k,a in enumerate([4.97,5.49,5.98,6.5]):
 tone(a,410+k*58,.15,.24,pan=-.5+k*.3);thud(a+.05,.24,85,pan=-.5+k*.3)
thud(6.34,.57,53);impact(6.85,.27);rise(7.12,.8,.22,.35)
rise(8.06,.71,.22,-.15)
for k,a in enumerate(np.arange(8.22,9.55,.085)):tone(float(a),330+(k%7)*53,.09,.095,pan=-.6+.14*(k%9),decay=34)
for a in np.arange(9.45,10.85,.14):tone(float(a),540+int(a*130)%260,.08,.08,pan=.25,decay=43)
for a in [9.24,9.71,10.2]:thud(a,.17,68)
rise(10.72,1.1,.38,.4);rise(11.60,1.7,.36,-.25)
for a in np.arange(11.68,13.18,.12):tone(float(a),780,.055,.048,.1,decay=54)
thud(13.27,.16,64)
for k,a in enumerate(np.arange(15.40,19.25,.4)):tone(float(a),380+(k%3)*65,.12,.088,pan=(-.2 if k%2 else .2),decay=30)
rise(18.68,.55,.16,0);thud(19.31,.38,55);tone(19.36,880,.17,.20,0,decay=20)
fade=np.minimum(1,t/.06)*np.minimum(1,(DUR-t)/.25)
L*=fade;R*=fade
peak=max(np.max(np.abs(L)),np.max(np.abs(R)));gain=min(1,.79/max(peak,.0001))
samples=np.stack([L*gain,R*gain],axis=-1)
out=Path(__file__).parent/'foley-v3.wav'
with wave.open(str(out),'wb') as f:
 f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((samples*32767).astype('<i2').tobytes())
print(out,out.stat().st_size,flush=True)
