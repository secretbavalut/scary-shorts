"""python3 kit/heard_ink.py video.mp4: what a speech recogniser hears in the finished mix, shot by shot"""
import re,sys,os,json,subprocess,soundfile as sf,sherpa_onnx
d=os.environ.get('MODELS',os.path.expanduser('~/shorts-models'))+'/sherpa-onnx-whisper-base.en/base.en-'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','16000','heard.wav'],check=True); x,sr=sf.read('heard.wav',dtype='float32')
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt'); J=json.load(open('timing.json')); Q=J['words']; T={}; c=0
for h in json.load(open('script.json'))['shots']:
    n=len(re.sub(r'\[[\d.]+\]','',h['text']).split()); a={'start':max(0,Q[c][1]-.12),'end':(Q[c+n][1]-.10 if c+n<len(Q) else J['duration']-.55)}; c+=n;  s=r.create_stream(); s.accept_waveform(sr,x[int(a['start']*sr):int(a['end']*sr)]); r.decode_stream(s); print('WROTE',re.sub(r'\s*\[[\d.]+\]','',h['text']),'| HEARD',s.result.text.strip())
