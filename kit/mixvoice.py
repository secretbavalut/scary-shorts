"""audio.wav + voice_*.wav + script.json -> mix.wav (music ducks under the voice)"""
import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
S=json.load(open('script.json')); SR=48000
bed,_=sf.read('audio.wav'); n=len(bed); v=np.zeros(n)
for l in S['lines']:
    x,sr=sf.read(f"voice_{l['id']}.wav"); x=resample_poly(x,2,1); x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2)); i=int(l['at']*SR); x=x[:n-i]; v[i:i+len(x)]+=x
v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v); v=v+.35*sosfilt(butter(1,220,'low',fs=SR,output='sos'),v); v=np.tanh(v*.42)/.42
r=np.random.default_rng(1); t=np.arange(int(1.1*SR))/SR; R=[]
for _ in (0,1): h=r.normal(0,1,len(t))*np.exp(-t*6.5); R.append(fftconvolve(v,h/np.sqrt((h**2).sum()))[:n])
room=np.stack(R,1); room[int(S['cut']*SR):]=0
on=(np.abs(v)>.05).astype(float); w=int(.35*SR); on=np.minimum(1,fftconvolve(on,np.hanning(w)/w*8,'same').clip(0)); bed=bed*(1-.68*on)[:,None]
g=.16; out=bed*.95+g*v[:,None]+g*.13*room; m=np.abs(v)>.05
print('voice over music: %.1f dB (want 10-15)'%(20*np.log10(np.sqrt(np.mean((g*v[m])**2))/np.sqrt(np.mean((bed[m]*.95)**2)))))
sf.write('mix.wav',out/max(1,np.abs(out).max()/.97),SR)
