import glob,json,os
from math import log
from statistics import median
W=(3.5912,.5099,8.9497,9.5508,-.2803,-.103,.0889,.1434,-.4831,.285,.6891)
def rank(games):
 # week drift: median second-half/first-half ratio of big, settled games
 R=[]
 for g in games:
  d=g['daily_visits'];h=len(d)//2
  if g['visits']>=25000 and g['days_since_release']>=21:R.append((sum(d[h:])+1)/(sum(d[:h])+1))
 m=median(R) if len(R)>4 else 1
 k=0 if m<.89 else 2 if m<.988 else 4 if m<1.11 else 10
 lm=log(m);S=[]
 for g in games:
  v=g['visits']
  if v>=25000:continue
  t=g['days_since_release'];d=g['daily_visits'];a=d[-min(t,len(d)):];n=len(a)
  L=[log(x+1) for x in a]
  s=min(.5,max(-.3,median((L[j]-L[i])/(j-i) for j in range(n) for i in range(j)))) if n>1 else 0
  f=(1,s,s*min(n,14)/14,lm*s,log(t),n<5,log((g['favorites']+2)/(v+50)),log(g['avg_session_min']+1),log((max(a)+1)/(median(a)+1)),log(v+1),L[-1])
  S.append((log(100000-v)-sum(w*x for w,x in zip(W,f)),g['id']))
 return[i for _,i in sorted(S)[:k]]
if __name__=='__main__':
 for p in glob.glob('/input/*.in'):
  with open(p) as F:r=rank(json.load(F)['games'])
  with open('/output/'+os.path.basename(p)[:-3]+'.out','w') as F:json.dump(r,F)
