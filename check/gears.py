# Searches for wheel pairs of 19 to 127 teeth that match the average speeds of the sky.
# The planets are searched too, but the machine doesn't use them.
import numpy as np, json
SUN=36000.76983
T={'crank (days)->year':36525*360/SUN,'moon':481267.88123421/SUN,'perigee':4069.0137287/SUN,'node':1934.1362891/SUN,
'mercury':149474.0722491/SUN,'venus':58519.2130302/SUN,'mars':19141.6964746/SUN,'jupiter':3036.3027889/SUN,'saturn':1223.5110141/SUN}
tol={'crank (days)->year':.003,'moon':.003,'perigee':.005,'node':.005}  # degrees of dial error per century
lo,hi=19,127
P=np.array([(a,b) for a in range(lo,hi+1) for b in range(lo,hi+1) if 1/6.7<a/b<6.7]);R=P[:,0]/P[:,1];o=np.argsort(R);P=P[o];R=R[o]
def search(t,tl):
    best=None
    big=t>40
    firsts=[(None,1.)] if not big else [((120,20,a,b),6*a/b) for a in range(60,128) for b in range(19,24)]
    if 10<t<40: firsts=[((a,b),a/b) for a in range(40,100,2) for b in range(20,41,2)]
    for f,fr in firsts:
        want=t/fr/R
        i=np.searchsorted(R,want)
        for d in range(-3,3):
            j=np.clip(i+d,0,len(R)-1); e=np.abs(R*R[j]*fr/t-1)*(36000.77 if big else t*SUN)
            k=np.where(e<tl)[0]
            if len(k):
                s=P[k].sum(1)+P[j[k]].sum(1)+(sum(f) if f else 0); m=k[s.argmin()]
                if len(k) and best is None or s.min()<best[0]: best=(int(s.min()),([list(f[q:q+2]) for q in range(0,len(f),2)] if f else [])+[P[m].tolist(),P[j[m]].tolist()],float(e[m]))
    return best
out={}
for n,t in T.items():
    tl=tol.get(n,.05)
    while (b:=search(t,tl)) is None: tl*=1.5
    out[n]=b[1]
    print(f"{n:20s} target {t:.9f}  "+' x '.join(f'{a}/{c}' for a,c in b[1])+f"  err {b[2]:.4f} deg/century")
json.dump(out,open(__file__.replace('gears.py','teeth.json'),'w'));print('wheels',sum(2*len(v) for v in out.values()))
