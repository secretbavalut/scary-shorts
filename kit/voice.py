"""python3 kit/voice.py  (cwd = story folder): script.json -> voice_<id>.wav, prints each length in seconds"""
from kokoro_onnx import Kokoro
import numpy as np, soundfile as sf, json, os
M=os.environ.get('MODELS',os.path.expanduser('~/shorts-models')); S=json.load(open('script.json')); v=S['voice']
k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin'); prev=0
for l in S['lines']:
    x,sr=k.create(l['text'],voice=v,speed=l['speed'],lang='en-us' if v[0]=='a' else 'en-gb')
    e=np.convolve(np.abs(x),np.ones(480)/480,'same'); i=np.where(e>.012)[0]; x=x[max(0,i[0]-600):i[-1]+2400]; x[-600:]*=np.linspace(1,0,600)
    sf.write(f"voice_{l['id']}.wav",x,sr); d=len(x)/sr; at=l.get('at')
    print(l['id'],f'{d:.2f}s','' if at is None else f'{at:.2f}-{at+d:.2f}'+('  OVERLAPS PREVIOUS LINE' if at<prev else '')+('  RUNS PAST CUT' if at+d>S['cut'] else ''))
    prev=(at or 0)+d
