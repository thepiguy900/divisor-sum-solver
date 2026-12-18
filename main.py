import os
from math import prod,gcd,isqrt
def n(a):
 f=1
 while 1:
  s=2;n=b=i=1
  while b==1:
   c=s
   for _ in range(n):s=(s*s+f)%a
   for _ in range(0,n,32):
    for _ in range(min(n,32)):s=(s*s+f)%a;i=i*(c-s)%a
    b=gcd(i,a)
    if b>1:break
   n<<=1
  if b<a:return b
  f+=1
def i(a):
 f=[]
 def d(a):
  b=a-1;i=0
  while b%2<1:b>>=1;i+=1
  for c in range(2,38):
   s=pow(c,b,a)
   if s not in (1,a-1):
    for _ in range(i-1):
     s=s*s%a
     if s==a-1:break
    else:break
  else:f.append(a);return
  b=isqrt(a)
  if b*b==a:d(b);d(b)
  else:d(b:=n(a));d(a//b)
 for c in range(2,38):
  while a%c<1:f.append(c);a//=c
 if a>1:d(a)
 return prod(~-c**(f.count(c)+1)//~-c for c in set(f))
f,=os.listdir('/input');open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,map(i,map(int,open('/input/'+f).readlines()[1:])))))