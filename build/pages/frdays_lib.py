import datetime as dt
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;mo=(h+l-7*m+114)//31;da=(h+l-7*m+114)%31+1
    return dt.date(y,mo,da)
def fer(y,r='fr'):
    E=easter(y);D=dt.timedelta
    s={dt.date(y,1,1),E+D(1),dt.date(y,5,1),dt.date(y,5,8),E+D(39),E+D(50),dt.date(y,7,14),dt.date(y,8,15),dt.date(y,11,1),dt.date(y,11,11),dt.date(y,12,25)}
    if r=='am': s|={E-D(2),dt.date(y,12,26)}
    return s
def count(a,b,incl=False,r='fr'):
    n=(b-a).days+(1 if incl else 0)
    wd=wo=nf=0
    for k in range(n):
        t=a+dt.timedelta(k);w=t.isoweekday();f=r!='0' and t in fer(t.year,r)
        if f: nf+=1
        if w<=5 and not f: wd+=1
        if w<=6 and not f: wo+=1
    return n,wd,wo,nf
if __name__=='__main__':
    for y in (2026,2027): print(y,sorted(fer(y)))
    D=dt.date
    print(count(D(2026,12,3),D(2026,12,25)))
    print(count(D(2027,1,1),D(2027,12,31),True))
    print(count(D(2026,1,1),D(2026,12,31),True))
    print(count(D(2027,5,1),D(2027,5,31),True))
    print(count(D(2026,12,3),D(2027,1,1)))
    print(count(D(2026,12,3),D(2027,7,1)))
    print(count(D(2027,1,1),D(2027,12,31),True,'0'))
