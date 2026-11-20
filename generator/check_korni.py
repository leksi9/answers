from math import sqrt, isclose
cb = lambda v: -((-v) ** (1/3)) if v < 0 else v ** (1/3)
r = lambda n, v: v ** (1/n)
C = [
 # examples
 ("√(1 9/16)", sqrt(1+9/16), 5/4), ("√0.09", sqrt(.09), .3),
 ("√((1-√2)^2)", sqrt((1-sqrt(2))**2), sqrt(2)-1),
 ("√2√18", sqrt(2)*sqrt(18), 6), ("√75/√3", sqrt(75)/sqrt(3), 5),
 ("√(0.36·81)", sqrt(.36*81), 5.4), ("√(2^4·3^6)", sqrt(2**4*3**6), 108),
 ("√72", sqrt(72), 6*sqrt(2)), ("√50+√18-√8", sqrt(50)+sqrt(18)-sqrt(8), 6*sqrt(2)),
 ("(√5-√3)(√5+√3)", (sqrt(5)-sqrt(3))*(sqrt(5)+sqrt(3)), 2),
 ("(√3+1)^2", (sqrt(3)+1)**2, 4+2*sqrt(3)), ("(√7-2)^2", (sqrt(7)-2)**2, 11-4*sqrt(7)),
 ("(2√3-1)^2+4√3", (2*sqrt(3)-1)**2+4*sqrt(3), 13),
 ("6/√3", 6/sqrt(3), 2*sqrt(3)), ("1/(√5-2)", 1/(sqrt(5)-2), sqrt(5)+2),
 ("4/(√7+√3)", 4/(sqrt(7)+sqrt(3)), sqrt(7)-sqrt(3)),
 ("1/(√3-√2)-1/(√3+√2)", 1/(sqrt(3)-sqrt(2))-1/(sqrt(3)+sqrt(2)), 2*sqrt(2)),
 ("√(4+2√3)", sqrt(4+2*sqrt(3)), sqrt(3)+1), ("√(7-4√3)", sqrt(7-4*sqrt(3)), 2-sqrt(3)),
 ("∛-27", cb(-27), -3), ("∜81", r(4, 81), 3), ("∜(16·0.0081)", r(4, 16*.0081), .6),
 ("∛2∛4", cb(2)*cb(4), 2), ("∜3∜27", r(4, 3)*r(4, 27), 3), ("√∛64", sqrt(cb(64)), 2),
 ("8^(2/3)", 8**(2/3), 4), ("27^(-1/3)", 27**(-1/3), 1/3), ("16^0.75", 16**.75, 8),
 ("5^(1/3)25^(1/3)", 5**(1/3)*25**(1/3), 5), ("(2^(1/3)3^(1/2))^6/36", (2**(1/3)*3**.5)**6/36, 3),
 # tasks
 ("1", sqrt(.49)+sqrt(1+11/25), 1.9), ("2", sqrt(2**6*5**2), 40), ("3", sqrt(12)*sqrt(3), 6),
 ("4", sqrt(98)/sqrt(2), 7), ("7", sqrt(49)+sqrt((2-sqrt(5))**2), 5+sqrt(5)),
 ("9", sqrt(48), 4*sqrt(3)), ("10", sqrt(27)+sqrt(12)-sqrt(75), 0),
 ("12", (sqrt(6)-sqrt(2))*(sqrt(6)+sqrt(2)), 4), ("13", (sqrt(3)-sqrt(12))**2, 3),
 ("14", 10/sqrt(5), 2*sqrt(5)), ("15", 2/(sqrt(7)+sqrt(5)), sqrt(7)-sqrt(5)),
 ("16", 1/(2-sqrt(3))+1/(2+sqrt(3)), 4), ("19", sqrt(6+2*sqrt(5))-sqrt(5), 1),
 ("20", 2*sqrt(3)*(sqrt(12)-sqrt(3)), 6),
 ("21", cb(-125)+r(4, 16), -3), ("22", r(4, .0016*81), .6), ("23", cb(4)*cb(16), 4),
 ("24", r(5, 96)/r(5, 3), 2), ("25", sqrt(cb(729)), 3), ("26", 27**(2/3), 9),
 ("27", 16**-.25*8**(1/3), 1), ("28", (5**(1/3)*2**.5)**6/100, 2),
 ("35a", (2*sqrt(7))**2/14, 2), ("35", sqrt(2.8)*sqrt(4.2)/sqrt(.24), 7),
]
bad = [n for n, a, b in C if not isclose(a, b, abs_tol=1e-9)]
print("values", len(C), "bad", bad)
print("3√7 > 2√15:", 3*sqrt(7) > 2*sqrt(15), " 5√2>4√3:", 5*sqrt(2) > 4*sqrt(3), " 2√3<3√2:", 2*sqrt(3) < 3*sqrt(2))

# equations: list of (f(x)==0 form via lhs-rhs, claimed roots)
import numpy as np
def roots(f, lo=-50, hi=200, step=1e-3):
    xs = np.arange(lo, hi, step); out = []
    for x in xs:
        try:
            if abs(f(x)) < 2e-3: out.append(round(x, 2))
        except ValueError: pass
    return sorted(set(round(v) if abs(v-round(v)) < .01 else v for v in out))
def S(v):
    if v < 0: raise ValueError
    return sqrt(v)
E = [
 ("√(x+3)=4", lambda x: S(x+3)-4, [13]), ("√(2x+3)=x", lambda x: S(2*x+3)-x, [3]),
 ("√(x+5)=x-1", lambda x: S(x+5)-(x-1), [4]), ("√(3x+1)-√(x+1)=2", lambda x: S(3*x+1)-S(x+1)-2, [8]),
 ("∛(x-1)=2", lambda x: cb(x-1)-2, [9]), ("x-5√x+6", lambda x: x-5*S(x)+6, [4, 9]),
 ("30", lambda x: S(2*x-1)-3, [5]), ("31", lambda x: S(x+7)-(x+1), [2]),
 ("32", lambda x: S(x*x-3)-S(2*x), [3]), ("33", lambda x: x-3*S(x)-4, [16]),
 ("34", lambda x: S(x+3)-S(x-2)-1, [6]),
]
for n, f, cl in E:
    got = roots(f)
    print(n, "found", got, "claimed", cl, "OK" if got == cl else "!!")
