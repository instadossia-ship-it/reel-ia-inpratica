import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
SR=44100; BPM=118; beat=60/BPM; bar=4*beat; bars=14
rng=np.random.default_rng(5); total=int(bars*bar*SR)+SR; mix=np.zeros(total)
def n2f(n): return 440*2**((n-69)/12)
def add(sig, start, g):
    s=int(start*SR); e=min(total, s+len(sig)); mix[s:e]+=g*sig[:e-s]
def env(L,a,r): t=np.arange(L)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
prog=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]  # C Am F G
bass=[36,33,29,31]
for b in range(bars):
    t0=b*bar; c=prog[b%4]
    for q in range(4):  # kick every beat
        L=int(.3*SR); t=np.arange(L)/SR; add(np.sin(2*np.pi*(45+90*np.exp(-t*30))*t)*np.exp(-t*10), t0+q*beat, .55)
    if b>=1:
        for q in (1,3):  # clap
            L=int(.18*SR); nz=sg.lfilter(*sg.butter(2,[1000/(SR/2),6000/(SR/2)],'band'),rng.normal(0,1,L))*np.exp(-np.arange(L)/SR*22); add(nz,t0+q*beat,.22)
        for e in range(8):  # offbeat hats
            L=int(.05*SR); hh=sg.lfilter(*sg.butter(2,8000/(SR/2),'high'),rng.normal(0,1,L))*np.exp(-np.arange(L)/SR*70); add(hh,t0+(e+.5)*beat/2,.07 if e%2 else .05)
    for e in range(8):  # bass 8ths
        L=int(beat/2*SR); t=np.arange(L)/SR; f=n2f(bass[b%4]+(12 if e%2 else 0))
        add(np.sign(np.sin(2*np.pi*f*t))*0.5*env(L,.005,.12)+np.sin(2*np.pi*f*t)*env(L,.005,.2), t0+e*beat/2, .16)
    for e in range(8):  # plucky arpeggio
        if b<1: continue
        n=c[[0,1,2,3,2,1,2,3][e]]+12; L=int(.25*SR); t=np.arange(L)/SR; f=n2f(n)
        add((np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*env(L,.003,.09), t0+e*beat/2, .10)
    L=int(bar*SR); t=np.arange(L)/SR  # pad
    pad=sum(np.sin(2*np.pi*n2f(n)*t*(1+.002*k)) for k,n in enumerate(c))/4*np.minimum(1,t/.3)*np.minimum(1,(bar-t)/.3)
    add(pad,t0,.10)
mix=sg.lfilter(*sg.butter(2,9000/(SR/2),'low'),mix); mix=np.tanh(mix*1.3)
mix=mix[:int(bars*bar*SR)]; f=int(1.2*SR); mix[-f:]*=np.linspace(1,0,f)
mix=mix/np.max(np.abs(mix))*.85
wf.write("/home/claude/fitreel/upbeat.wav",SR,(np.stack([mix,np.roll(mix,300)*.97],1)*32767).astype(np.int16)); print(round(len(mix)/SR,1))
