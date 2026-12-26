# Tunes the two pins and the blue plate on eclipses from 1600 to 2000, then scores 2001 to 2100.
# pip install astronomy-engine numpy && python3 check/eclipses.py
import astronomy as a,json,numpy as np
import os
G=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'teeth.json')))
D2=np.pi/180
# where the hands are set at noon on 1 January 2000
S0,L0,P0,N0,SP=280.46646,218.3164477,83.3532465,125.04452,282.93735
def ratio(n):
    r=1.
    for a,b in G[n]: r*=a/b
    return r
t0=a.Time.Make(1600,1,1,0,0,0);end=a.Time.Make(2101,1,1,0,0,0).ut;T=[]
for k,f,g in(('S',a.SearchGlobalSolarEclipse,a.NextGlobalSolarEclipse),('L',a.SearchLunarEclipse,a.NextLunarEclipse)):
    e=f(t0)
    while e.peak.ut<end: T.append((k,e.peak.tt)); e=g(e.peak)
Y=lambda y:(y-2000)*365.2425-.5
rm,rp,rn,rc=ratio('moon'),ratio('perigee'),ratio('node'),ratio('crank (days)->year')
pin=lambda x,e:np.arctan2(e*np.sin(x*D2),1-e*np.cos(x*D2))/D2
def M(t,em,es):
    y=t/rc*360;s=S0+y;l=L0+y*rm;an=l-P0-y*rp
    return s+pin(s-SP,es),l+pin(an,em),N0-y*rn,an
def syz(kind,a,b,em,es):
    f=lambda t:(lambda q:q[1]-q[0]-(180 if kind=='L' else 0))(M(t,em,es))
    ks=np.arange(np.ceil(f(a)/360),np.floor(f(b)/360)+1)*360;t=a+(ks-f(a))/360*29.530589;x,y=t-2,t+2
    for _ in range(40):
        m=(x+y)/2;u=f(m)>ks;y=np.where(u,m,y);x=np.where(u,x,m)
    s,mo,n,an=M(x,em,es);return x,np.abs((mo-n+90)%180-90),np.cos(an*D2)
R={k:np.array([t for q,t in T if q==k]) for k in'SL'}
def cmp(kind,a,b,em,es):
    t,x,c=syz(kind,a,b,em,es);r=R[kind];r=r[(r>=a)&(r<b)];d=np.abs(t[:,None]-r[None]);return t,x,c,r,d
# tune only on 1600-2000
def terr(em,es): 
    return np.mean([np.mean(np.abs(cmp(k,Y(1600),Y(2001),em,es)[4].min(0))) for k in'SL'])
b=min((terr(em,es),em,es) for em in np.arange(.082,.0935,.0015) for es in np.arange(.031,.0375,.0008));print('best pins',b)
em,es=round(b[1],4),round(b[2],4)
D=[cmp(k,Y(1600),Y(2001),em,es) for k in'SL']
x=np.concatenate([d[1] for d in D]);c=np.concatenate([d[2] for d in D]);ok=np.concatenate([d[4].min(1)<1 for d in D])
z=min((int(((x<A+B*c)!=ok).sum()),A,B) for A in np.arange(15,20,.05) for B in np.arange(-1,2.5,.05));print('plate',z)
A,B=z[1:]
def rep(nm,em,es,A,B):
    for k in'SL':
        t,x,c,r,d=cmp(k,Y(2001),Y(2101),em,es);p=x<A+B*c;h=d[p].min(0)<1;e=np.abs(t[p][d[p].argmin(0)]-r)[h]*1440
        print(f'{nm:14s}{k} real {len(r)} caught {h.sum()} false {(p&(d.min(1)>=1)).sum()} median {np.median(e):.0f}min 90% {np.quantile(e,.9):.0f} worst {e.max():.0f}')
rep('both pins',em,es,A,B);rep('straight plate',em,es,*min((int(((x<A+0*c)!=ok).sum()),A,0) for A in np.arange(15,20,.05))[1:])
rep('no moon pin',0,es,A,0);rep('no sun pin',em,0,A,B);rep('neither',0,0,A,0)
