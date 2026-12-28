"""python3 kit/narrate.py (cwd = story folder): non-stop narration for the ink style.
script.json: {"voice","speed","gap","tail","shots":[{"id","text", optional "gap" = pause before it}]}  ->  voice.wav + timing.json
timing.json: shots [{id,start,end}] (each cut lands just before its first word) and words [[word,start,end]]"""
import json,os,re,difflib,numpy as np,soundfile as sf,sherpa_onnx
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
M=os.environ.get('MODELS',os.path.expanduser('~/shorts-models')); S=json.load(open('script.json')); v=S['voice']; SR=24000
k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin'); Z=M+'/sherpa-onnx-zipformer-small-en-2023-06-26/'
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=Z+'encoder-epoch-99-avg-1.onnx',decoder=Z+'decoder-epoch-99-avg-1.onnx',joiner=Z+'joiner-epoch-99-avg-1.onnx',tokens=Z+'tokens.txt')
norm=lambda w:re.sub(r"[^a-z0-9']",'',w.lower())
def align(x,words):
    """start time of every word: recogniser timestamps where they match, letter share in between"""
    s=rec.create_stream(); s.accept_waveform(16000,resample_poly(x,2,3).astype(np.float32)); rec.decode_stream(s); R=s.result; H=[]
    for tok,t in zip(R.tokens,R.timestamps):
        if tok[0] in ' \u2581' or not H: H.append([tok.strip(' \u2581'),t])
        else: H[-1][0]+=tok
    a=[norm(w) for w in words]; b=[norm(h[0]) for h in H]; T=[None]*len(a)
    for m in difflib.SequenceMatcher(None,a,b,False).get_matching_blocks():
        for i in range(m.size): T[m.a+i]=max(0,H[m.b+i][1]-.04)
    T[0]=0.0; L=[len(w)+1.5 for w in a]; n=len(a); known=[i for i in range(n) if T[i] is not None]+[n]; end=len(x)/SR
    for p,q in zip(known,known[1:]):
        t0=T[p]; t1=T[q] if q<n else end; tot=sum(L[p:q]); acc=0
        for i in range(p,q): T[i]=t0+(t1-t0)*acc/tot; acc+=L[i]
    for i in range(1,n): T[i]=max(T[i],T[i-1]+.09)
    return T,R.text,sum(1 for i in known if i<n)
out=[]; t=S.get('lead',.05); W=[]; shots=[]; pos=[np.zeros(int(t*SR))]
for sh in S['shots']:
    x,sr=k.create(sh['text'],voice=v,speed=sh.get('speed',S['speed']),lang='en-us' if v[0]=='a' else 'en-gb'); assert sr==SR
    e=np.convolve(np.abs(x),np.ones(480)/480,'same'); i=np.where(e>.010)[0]; x=x[max(0,i[0]-300):i[-1]+1200]; x[-500:]*=np.linspace(1,0,500); x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))/.13
    if shots: g=sh.get('gap',S['gap']); pos.append(np.zeros(int(g*SR))); t+=g
    ws=sh['text'].split(); T,heard,n=align(x,ws); shots.append({'id':sh['id'],'start':0 if not shots else round(t-.07,3)}); W+=[[w,round(t+a,3)] for w,a in zip(ws,T)]
    print(f"{sh['id']:>4} {t:6.2f}-{t+len(x)/SR:6.2f}  words matched {n}/{len(ws)} | WROTE {sh['text']} | HEARD {heard}"); pos.append(x); t+=len(x)/SR
end=t+S.get('tail',.9); pos.append(np.zeros(int((end-t)*SR)))
for a,b in zip(shots,shots[1:]): a['end']=b['start']
shots[-1]['end']=round(end,3)
for a,b in zip(W,W[1:]): a.append(b[1] if b[1]-a[1]<.75 else round(a[1]+.7,3))
W[-1].append(round(t+.05,3)); y=np.concatenate(pos); sf.write('voice.wav',np.clip(y,-1,1),SR); json.dump({'duration':end,'speech_end':t,'shots':shots,'words':W},open('timing.json','w'),indent=0)
print(f'total {end:.1f}s, {len(W)} words, {len(W)/t*60:.0f} words a minute, average shot {end/len(shots):.1f}s')
