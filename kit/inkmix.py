"""python3 kit/inkmix.py (cwd = story folder): voice.wav + bed.wav (from sound.py, 48 kHz) -> mix.wav. Bed sits 9-13 dB under the voice, no pumping."""
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
v,_=sf.read('voice.wav'); v=resample_poly(v,2,1); bed,_=sf.read('bed.wav'); n=len(bed); v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]
v=sosfilt(butter(2,80,'high',fs=48000,output='sos'),v); v=v+.25*sosfilt(butter(1,2500,'high',fs=48000,output='sos'),v); v=np.tanh(v*2.2)/2.2
on=np.abs(v)>.03; rv=np.sqrt(np.mean(v[on]**2)); m=int(n*.95); g=rv/np.sqrt(np.mean(bed[:m]**2))*10**(-11/20); out=v[:,None]+bed*g
print('voice over bed: %.1f dB (want 9-13)'%(20*np.log10(rv/np.sqrt(np.mean((bed[:m]*g)**2))))); sf.write('mix.wav',out/np.abs(out).max()*.9,48000)
