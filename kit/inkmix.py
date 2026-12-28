"""python3 kit/inkmix.py (cwd = story folder): voice.wav + bed.wav (from sound.py, 48 kHz) -> mix.wav. Bed sits 9-13 dB under the voice, no pumping."""
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
v,_=sf.read('voice.wav'); v=resample_poly(v,2,1); bed,_=sf.read('bed.wav'); n=len(bed); v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]
v=sosfilt(butter(2,80,'high',fs=48000,output='sos'),v); v=v+.25*sosfilt(butter(1,2500,'high',fs=48000,output='sos'),v); v=np.tanh(v*2.2)/2.2
on=np.abs(v)>.03; rv=np.sqrt(np.mean(v[on]**2)); m=int(n*.95); g=rv/np.sqrt(np.mean(bed[:m]**2))*10**(-11/20); 
# small dark room around the voice, and the chord leans in when the voice stops
from scipy.signal import fftconvolve
R=np.random.default_rng(2); q=np.arange(int(.9*48000))/48000; rm=np.stack([fftconvolve(v,(lambda h:h/np.sqrt((h**2).sum()))(sosfilt(butter(1,[180,2600],'band',fs=48000,output='sos'),R.normal(0,1,len(q)))*np.exp(-q*7.5)))[:n] for _ in (0,1)],1)
w=int(.30*48000); talk=np.clip(fftconvolve((np.abs(v)>.02).astype(float),np.hanning(w)/w*2,'same')*3,0,1); lean=1+.75*(1-talk)
out=v[:,None]+.12*rm+bed*g*lean[:,None]
print('voice over bed: %.1f dB (want 9-13)'%(20*np.log10(rv/np.sqrt(np.mean((bed[:m]*g)**2))))); sf.write('mix.wav',out/np.abs(out).max()*.9,48000)
