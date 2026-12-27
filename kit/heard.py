"""python3 kit/heard.py video.mp4: what a speech recogniser hears, line by line"""
import sys,os,json,subprocess,soundfile as sf,sherpa_onnx
d=os.environ.get('MODELS',os.path.expanduser('~/shorts-models'))+'/sherpa-onnx-whisper-base.en/base.en-'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','16000','heard.wav'],check=True)
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt'); x,sr=sf.read('heard.wav',dtype='float32')
for l in json.load(open('script.json'))['lines']:
    n=sf.info(f"voice_{l['id']}.wav").duration; s=r.create_stream(); s.accept_waveform(sr,x[int(max(0,l['at']-.15)*sr):int((l['at']+n+.3)*sr)]); r.decode_stream(s); print('WROTE',l['text'],'| HEARD',s.result.text.strip())
