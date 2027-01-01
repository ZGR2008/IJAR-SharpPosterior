"""Post-hoc / Sensitivity Analysis. H=3, s=7."""
from pathlib import Path
from fractions import Fraction as F
import csv,sys
def calc():
    yield 'Delta e Y m y ratio excess tests'.split()
    for n in range(1,31):
        D=F(1,2**n)
        T=F(100,3)
        e=T+4-D
        t0=e-T
        J=19840
        b=170+(e-4)/2+F(50,3)
        gamma=lambda t:(880+2*t)*(J-16)/(888*(J-4*t))
        h=1-gamma(F(0))
        Y=110*h/(170+e-b*(1-h))
        def margin(t,d,y,m):
            w=[(1-y)/2]*2+[(y-m)/4]*4+[m]
            a=[556,784,1000+2*t,600-2*t,200-d,200-d,200+2*d]
            return sum(v*u for v,u in zip(w,a))-560-gamma(t)*(110-b*y)
        m=Y/8
        for j in range(512):
            y=Y*(1-(300-5*e)*m/(110*h))
            if y>5*m and margin(t0,2*T,y,m)>0 and margin(F(4),e-4,y,m)>0:break
            m/=2
        else:raise ArithmeticError
        assert margin(F(0),2*e,y,m)==0 and margin(t0,T,y,m)>0
        assert 0<5*m<y<Y<F(1,2)
        for i in range(65):
            t=t0*i/64
            assert margin(t,2*(e-t),y,m)>=0
            u=t0+D*i/64
            assert margin(u,e-u,y,m)>0
        ratio=110*h*(1-y/Y)/m
        assert ratio==300-5*e==F(340,3)+5*D
        yield [D,e,Y,m,y,ratio,5*D,130]
if __name__=='__main__':
    if not __debug__:raise ArithmeticError
    p=Path(sys.argv[1]);p.mkdir(exist_ok=True,parents=True)
    with (p/'Tight.csv').open('w',newline='',encoding='utf8')as f:csv.writer(f).writerows(calc())
