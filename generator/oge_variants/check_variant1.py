from fractions import Fraction as F
import sympy as sp, math
x,v,m=sp.symbols('x v m')
r={}
# 1-5 roads: 1->4 9, 4->2 24, 2->3 32 ; top 5->3 33, dirt 1->5 32
r[3]=math.hypot(24,32)
r[2]=(60-48)/60*100
r[4]=32/48*60+33/60*60
# fuel: route A all highway 65 km = route B 9 highway + 40 dirt at 8.4
r[5]=sp.solve(65*x-(9*x+40*8.4),x)[0]
r[6]=F(8,5)/(F(11,12)-F(2,3))
r[7]=math.sqrt(95)
r[8]=F(14**5,2**3*7**4)
r[9]=sp.solve(4-9*x-(2*x+26),x)
r[10]=7/25
r[12]=98/3.5**2
r[13]=sp.solve_univariate_inequality(5*x-3*(2*x+1)>=x+7,x)
r[14]=sum(5+10*k for k in range(6))
r[15]=12/0.6
# 16 arcs AD126 DC82 CB70 BA82
r[16]=126/2
r[17]=13*math.sqrt(13**2-5**2)
r[18]=7*4/2
r[20]=sp.solve(x**4-(2*x-15)**2,x)
r[21]=sp.solve(sp.Eq(112/(v-3)-112/(v+3),6),v)
f=sp.cancel((x**4-13*x**2+36)/((x-3)*(x+2))); r['22f']=f
r['22holes']=[f.subs(x,3),f.subs(x,-2)]; r['22vertex']=sp.minimum(f,x)
r[23]=math.hypot(24,10)
for k,val in r.items(): print(k,val)
# 25: bisector BE and median AD perpendicular, both 48
B=sp.Matrix([0,0]); a,c,t=sp.symbols('a c t',positive=True)
# AD ⟂ BE and BE bisects -> triangle ABD isosceles BA=BD, BC=2c
# place B origin, BE along x-axis; A=(p,q), C sym direction
p,q=sp.symbols('p q',real=True)
A=sp.Matrix([p,q]); C=2*sp.Matrix([p,-q])  # BC=2*BA, symmetric about BE (x-axis)
D=(B+C)/2
# E on AC and on x-axis
s=sp.symbols('s'); E=A+s*(C-A); ssol=sp.solve(E[1],s)[0]; E=E.subs(s,ssol)
sol=sp.solve([ (D-A).norm()**2-48**2, E[0]**2-48**2],[p,q],dict=True)
for so in sol:
  if so[p]>0 and so[q]>0:
    AA=A.subs(so);CC=C.subs(so)
    print('25 AB',sp.nsimplify(sp.sqrt(AA.dot(AA))),'BC',sp.nsimplify(sp.sqrt(CC.dot(CC))),'AC',sp.nsimplify(sp.sqrt((CC-AA).dot(CC-AA))))
    print('perp check',sp.simplify((D-A).subs(so).dot(sp.Matrix([1,0]))))
