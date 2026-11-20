import math
import numpy as np

def safe(f):
    def g(x):
        try:
            with np.errstate(all='ignore'):
                r = f(x)
            return bool(r)
        except (ValueError, ZeroDivisionError, OverflowError):
            return False
    return g

sq = lambda v: math.sqrt(v) if v >= 0 else (_ for _ in ()).throw(ValueError())
def lg(b, v):
    if v <= 0 or b <= 0 or b == 1: raise ValueError
    return math.log(v) / math.log(b)

E = 1e-9
def eq(a, b): return abs(a - b) < 1e-9

C = [
 # name, inequality, answer
 ("ex lin a", lambda x: 3*x-7 > 5*x+1, lambda x: x < -4),
 ("ex lin b", lambda x: (x-3)/2-(x+1)/3 <= 1+E, lambda x: x <= 17),
 ("ex sys a", lambda x: 2*x-1 > 3 and 3*x+2 <= 17+E, lambda x: 2 < x <= 5),
 ("ex sys b", lambda x: x+4 >= 2*x and 5*x-3 > 2*x+9, lambda x: False),
 ("ex dbl", lambda x: -3 <= 2*x+1 < 7, lambda x: -2 <= x < 3),
 ("ex q a", lambda x: x*x-5*x+6 < 0, lambda x: 2 < x < 3),
 ("ex q b", lambda x: -x*x+3*x+4 <= 0, lambda x: x <= -1 or x >= 4),
 ("ex q c", lambda x: x*x-6*x+9 > 0, lambda x: x != 3),
 ("ex q d", lambda x: x*x+x+5 < 0, lambda x: False),
 ("ex q e", lambda x: x*x <= 16, lambda x: -4 <= x <= 4),
 ("ex int a", lambda x: (x+2)*(x-1)*(x-5) > 0, lambda x: -2 < x < 1 or x > 5),
 ("ex int b", lambda x: (3-x)*(x+4) >= 0, lambda x: -4 <= x <= 3),
 ("ex int c", lambda x: (x-2)**2*(x+1) <= 0, lambda x: x <= -1 or x == 2),
 ("ex int d", lambda x: x**3-4*x > 0, lambda x: -2 < x < 0 or x > 2),
 ("ex fr a", lambda x: (x-3)/(x+2) <= 0, lambda x: -2 < x <= 3),
 ("ex fr b", lambda x: (x+1)/(x-2) >= 2-E, lambda x: 2 < x <= 5),
 ("ex fr c", lambda x: 1/x < 1, lambda x: x < 0 or x > 1),
 ("ex fr d", lambda x: (x*x-9)/(x-2)**2 >= 0, lambda x: x <= -3 or x >= 3),
 ("ex abs a", lambda x: abs(x-3) < 2, lambda x: 1 < x < 5),
 ("ex abs b", lambda x: abs(2*x+1) >= 5, lambda x: x <= -3 or x >= 2),
 ("ex abs c", lambda x: abs(x-1) < 2*x+1, lambda x: x > 0),
 ("ex abs d", lambda x: abs(x-2) <= abs(x+4), lambda x: x >= -1),
 ("ex irr a", lambda x: sq(x-2) < 3, lambda x: 2 <= x < 11),
 ("ex irr b", lambda x: sq(x+3) > x+1, lambda x: -3 <= x < 1),
 ("ex irr c", lambda x: sq(x+3) < x+1, lambda x: x > 1),
 ("ex irr d", lambda x: sq(2*x-1) >= sq(x+2)-E, lambda x: x >= 3),
 ("ex exp a", lambda x: 2**(x-1) > 8, lambda x: x > 4),
 ("ex exp b", lambda x: (1/3)**x >= 9-1e-7, lambda x: x <= -2),
 ("ex exp c", lambda x: 4**x-5*2**x+4 <= 1e-9, lambda x: 0 <= x <= 2),
 ("ex exp d", lambda x: 0.5**(x*x-3) >= 0.25-1e-9, lambda x: -math.sqrt(5) <= x <= math.sqrt(5)),
 ("ex log a", lambda x: lg(2, x-3) < 2, lambda x: 3 < x < 7),
 ("ex log b", lambda x: lg(0.5, 2*x+1) >= -1-E, lambda x: -0.5 < x <= 0.5),
 ("ex log c", lambda x: lg(3, x+1)+lg(3, x-1) <= 1+E, lambda x: 1 < x <= 2),
 ("ex log d", lambda x: lg(10, x)**2-lg(10, x)-2 > 0, lambda x: 0 < x < 0.1 or x > 100),
 ("ex rat a", lambda x: (2**x-4)*(x+1) <= 0, lambda x: -1 <= x <= 2),
 ("ex rat b", lambda x: lg(x, 6-x) >= 1-E, lambda x: 1 < x <= 3),
 # tasks
 ("1", lambda x: 4*x-9 >= 7*x+3, lambda x: x <= -4),
 ("2", lambda x: (2*x-1)/3-(x+2)/4 > 1, lambda x: x > 4.4),
 ("3", lambda x: 3*(x-2)-3*x < -5, lambda x: True),
 ("4", lambda x: 3*x-5 < 7 and 2*x+3 >= -1, lambda x: -2 <= x < 4),
 ("5", lambda x: -1 < (3-2*x)/5 <= 3+E, lambda x: -6 <= x < 4),
 ("6", lambda x: x/2-1 > x/3 and 5-x > 2*(x-8), lambda x: 6 < x < 7),
 ("7", lambda x: 2*(x+1)-3*(x-2) > x, lambda x: x < 4),
 ("8", lambda x: 6-2*x >= 0 and x+4 >= 0, lambda x: -4 <= x <= 3),
 ("9", lambda x: x*x-7*x+10 <= 0, lambda x: 2 <= x <= 5),
 ("10", lambda x: 2*x*x+3*x-2 > 0, lambda x: x < -2 or x > 0.5),
 ("11", lambda x: -x*x+4*x > 0, lambda x: 0 < x < 4),
 ("12", lambda x: x*x+4*x+4 <= 0, lambda x: x == -2),
 ("13", lambda x: 3*x*x-x+2 > 0, lambda x: True),
 ("14", lambda x: (x+3)*(x-2)*(x-6) <= 0, lambda x: x <= -3 or 2 <= x <= 6),
 ("15", lambda x: (x-4)**2*(x+1) > 0, lambda x: x > -1 and x != 4),
 ("16", lambda x: (2*x-1)/(x+3) >= 0, lambda x: x < -3 or x >= 0.5),
 ("17", lambda x: (x+5)/(x-1) < 3, lambda x: x < 1 or x > 4),
 ("18", lambda x: (x*x-4*x)/(x+2) <= 0, lambda x: x < -2 or 0 <= x <= 4),
 ("19", lambda x: x*x-9 < 0 and 2*x-1 >= 0, lambda x: 0.5 <= x < 3),
 ("20", lambda x: x**4-5*x*x+4 <= 0, lambda x: -2 <= x <= -1 or 1 <= x <= 2),
 ("21", lambda x: abs(x+2) <= 3, lambda x: -5 <= x <= 1),
 ("22", lambda x: abs(3*x-2) > 4, lambda x: x < -2/3 or x > 2),
 ("23", lambda x: abs(x*x-5) < 4, lambda x: 1 < abs(x) < 3),
 ("24", lambda x: abs(x-1) >= abs(2*x+4), lambda x: -5 <= x <= -1),
 ("25", lambda x: sq(x+5) <= x-1+E, lambda x: x >= 4),
 ("26", lambda x: sq(4-x) > x-2, lambda x: x < 3),
 ("27", lambda x: 3**(2*x-1) <= 27*(1+1e-12), lambda x: x <= 2),
 ("28", lambda x: (1/5)**(x*x-2*x) >= 1/125*(1-1e-9), lambda x: -1 <= x <= 3),
 ("29", lambda x: 9**x-10*3**x+9 < 0, lambda x: 0 < x < 2),
 ("30", lambda x: lg(3, 2*x-1) <= 2+E, lambda x: 0.5 < x <= 5),
 ("31", lambda x: lg(0.5, x+3) > lg(0.5, 2*x-1), lambda x: x > 4),
 ("32", lambda x: lg(2, x)**2-3*lg(2, x)+2 >= -E, lambda x: 0 < x <= 2 or x >= 4),
 ("33", lambda x: lg(x, x+6) >= 2-E, lambda x: 1 < x <= 3),
 ("34", lambda x: (x*x-x-2)/(2**x-4) <= 0, lambda x: x <= -1),
]

pts = list(np.round(np.arange(-12, 120, 0.0137), 6)) + [k/2 for k in range(-24, 240)] + \
      [k/3 for k in range(-36, 36)] + [0.1, 100, math.sqrt(5), -math.sqrt(5), 4.4, -2/3, 0.05, 150, 0.09]
bad = 0
for name, f, a in C:
    f = safe(f); errs = []
    for x in pts:
        x = float(x)
        if f(x) != bool(a(x)):
            # tolerate boundary floating noise only for irrational boundaries
            errs.append(x)
    if errs:
        bad += 1
        print(name, "MISMATCH at", errs[:6], len(errs))
print("checked", len(C), "bad", bad)
