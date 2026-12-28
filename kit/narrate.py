"""python3 kit/narrate.py (cwd = story folder): non-stop narration for the ink style.
script.json: {"voice","speed","gap","tail","shots":[{"id","text", optional "gap" = pause before it}]}  ->  voice.wav + timing.json
Acting: voice may be a blend {"am_michael":.6,"bm_lewis":.4}; "pitch" .95 = deeper; per shot "speed", "gap" (silence before it), "hush" 0-1 (quieter, closer, darker),
"cut_at" = index of the word the picture cuts on (default 0), "punch" = index of the word where the picture jumps closer (Shot punch=), and pauses inside the text: "And a coat, [.5] sitting up by itself."
timing.json: shots [{id,start,end}] (each cut lands just before its first word) and words [[word,start,end]]"""
import json,os,re,math,difflib,numpy as np,soundfile as sf,sherpa_onnx
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly,butter,sosfilt
M=os.environ.get('MODELS',os.path.expanduser('~/shorts-models')); S=json.load(open('script.json')); v=S['voice']; SR=24000
k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin'); Z=M+'/sherpa-onnx-zipformer-small-en-2023-06-26/'
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=Z+'encoder-epoch-99-avg-1.onnx',decoder=Z+'decoder-epoch-99-avg-1.onnx',joiner=Z+'joiner-epoch-99-avg-1.onnx',tokens=Z+'tokens.txt')
VO=v if isinstance(v,str) else sum(w*k.get_voice_style(n) for n,w in v.items()); LANG='en-us' if (v if isinstance(v,str) else max(v,key=v.get))[0]=='a' else 'en-gb'; PI=S.get('pitch',1.0)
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
    parts=re.split(r'\s*\[([\d.]+)\]\s*',sh['text']); text=' '.join(parts[::2]); pz={}; c=0
    for q in range(1,len(parts),2): c+=len(parts[q-1].split()); pz[c]=float(parts[q])
    sp=sh.get('speed',S['speed']); x,sr=k.create(text,voice=VO,speed=sp/PI,lang=LANG); assert sr==SR
    if PI!=1: x=resample_poly(x,200,int(round(200*PI)))          # slower tape = deeper voice, length already compensated
    e=np.convolve(np.abs(x),np.ones(480)/480,'same'); i=np.where(e>.0025)[0]; x=x[max(0,i[0]-300):i[-1]+1500]; x[-500:]*=np.linspace(1,0,500); x/=np.sqrt(np.mean(x[np.abs(x)>.02]**2))/.13
    if shots: g=sh.get('gap',S['gap']); pos.append(np.zeros(int(g*SR))); t+=g
    ws=text.split(); T,heard,n=align(x,ws); hu=sh.get('hush',0)
    if hu: lo=sosfilt(butter(1,[90,3400],'band',fs=SR,output='sos'),x); x=((1-.55*hu)*x+.55*hu*lo)*(1-.30*hu)
    for w_,p_ in sorted(pz.items(),reverse=True):                # open the pause at the quietest point just before the word
        a=max(0,int((T[w_]-.26)*SR)); b=int((T[w_]+.06)*SR); en=np.convolve(x[a:b]**2,np.ones(360)/360,'same'); q=a+int(np.argmin(en)); f=np.linspace(1,0,240); y0,y1=x[:q].copy(),x[q:].copy(); y0[-240:]*=f; y1[:240]*=f[::-1]
        x=np.r_[y0,np.zeros(int(p_*SR)),y1]; T=[T[z] if z<w_ else max(T[z],q/SR+.02)+p_ for z in range(len(T))]
    shots.append({'id':sh['id'],'start':0 if not shots else round(t+T[sh.get('cut_at',0)]-.07,3)}); shots[-1].update({'punch':round(t+T[sh['punch']]-.07,3)} if 'punch' in sh else {}); W+=[[w,round(t+a,3)] for w,a in zip(ws,T)]
    print(f"{sh['id']:>4} {t:6.2f}-{t+len(x)/SR:6.2f}  words matched {n}/{len(ws)} | WROTE {text} | HEARD {heard}"); pos.append(x); t+=len(x)/SR
end=t+S.get('tail',.9); pos.append(np.zeros(int((end-t)*SR)))
for a,b in zip(shots,shots[1:]): a['end']=b['start']
shots[-1]['end']=round(end,3)
for a,b in zip(W,W[1:]): a.append(b[1] if b[1]-a[1]<.75 else round(a[1]+.62,3))
W[-1].append(round(t+.05,3)); y=np.concatenate(pos); sf.write('voice.wav',np.clip(y,-1,1),SR); json.dump({'duration':end,'speech_end':t,'shots':shots,'words':W},open('timing.json','w'),indent=0)
print(f'total {end:.1f}s, {len(W)} words, {len(W)/t*60:.0f} words a minute, average shot {end/len(shots):.1f}s')
