import numpy as np
from math import sqrt, cos, radians, acos, degrees, isclose
v = lambda *c: np.array(c, float)
L = np.linalg.norm
ang = lambda a, b: degrees(acos(a @ b / L(a) / L(b)))
def ss(la, lb, phi):  # scalar product by lengths/angle
    return la * lb * cos(radians(phi))
C = [
 # examples
 ("AB len", L(v(-4, 7) - v(2, -1)), 10), ("mid x", (2 - 4) / 2, -1), ("mid y", (-1 + 7) / 2, 3),
 ("2a-3b x", (2*v(3, -2) - 3*v(-1, 4))[0], 9), ("2a-3b y", (2*v(3, -2) - 3*v(-1, 4))[1], -16),
 ("|a+b|", L(v(3, -2) + v(-1, 4)), 2*sqrt(2)),
 ("collin k", 2 / (-6 / 9), -3),
 ("a.b", v(3, 4) @ v(-2, 1), -2), ("cos", (v(3, 4) @ v(-2, 1)) / L(v(3, 4)) / L(v(-2, 1)), -2*sqrt(5)/25),
 ("perp k", 12 / 6, 2),
 ("|a+b| 60", sqrt(9 + 2*ss(3, 5, 60) + 25), 7), ("|a-b| 60", sqrt(9 - 2*ss(3, 5, 60) + 25), sqrt(19)),
 ("(2a-b)(a+3b)", 2*4 + 5*ss(2, 3, 120) - 3*9, -34),
 ("grid a.b", v(3, 4) @ v(4, -1), 8), ("grid |a|", L(v(3, 4)), 5),
 ("angle 30", ang(v(1, sqrt(3)), v(sqrt(3), 1)), 30),
 ("tri AB.AC", ss(2, 2, 60), 2), ("tri AB.BC", ss(2, 2, 120), -2),
 ("sq AB.AC", v(4, 0) @ v(4, 4), 16),
 ("3d |a|", L(v(1, -2, 2)), 3), ("3d a.b", v(1, -2, 2) @ v(2, 1, -2), -4),
 ("3d cos", (v(1, -2, 2) @ v(2, 1, -2)) / 9, -4/9), ("3d AB", L(v(3, -2, 3) - v(1, 0, 2)), 3),
 # tasks
 ("3", L(v(6, 0) + v(0, 8)), 10), ("4", 2*sqrt(25 - 16), 6), ("5", 4, 4),
 ("8", 3 / (-1 / 2), -6),
 ("9", L(v(5, -1) - v(-3, 5)), 10), ("10", L(v(25, 0) - 4*v(1, -5)), 29),
 ("11", sum(3*v(2, -3) + 2*v(-1, 4)), 3), ("12", v(4, -3) @ v(-8, 6), -50),
 ("13", 6 / 4, 1.5), ("14", (v(3, 4) @ v(4, 3)) / 25, .96),
 ("15", ss(4, 5, 60), 10), ("16", degrees(acos(((49 - 9 - 25) / 2) / 15)), 60),
 ("17", 4 + (-3) - 2*9, -17), ("18", sqrt(4*1 + 4*ss(1, 2, 120) + 4), 2),
 ("19", ss(6, 6, 120), -18), ("20", v(3, 0) @ v(3, 3), 9),
 ("21", v(2, 3) @ v(4, -1), 5), ("22", L(v(-4, 3)), 5), ("23", L(v(4, -1) + v(-4, 3)), 2),
 ("24", L(v(1, 2, -2)), 3), ("25", v(2, -1, 3) @ v(1, 5, 1), 0), ("26", L(v(3, 1, 9) - v(1, -2, 3)), 7),
 ("27", ang(v(1, 0, 1), v(0, 1, 1)), 60), ("28", v(2, 0, 0) @ v(2, 2, 2), 4),
 ("29", 3*4 + 5*ss(2, 1, 60) - 2*1, 15), ("30", sqrt(36), 6),
]
bad = [(n, a, b) for n, a, b in C if not isclose(a, b, abs_tol=1e-9)]
print(len(C), "bad:", bad)
# 17 check directly with explicit vectors: |a|=2,|b|=3,a.b=-3 -> angle 120
a = v(2, 0); b = 3*v(cos(radians(120)), np.sin(radians(120)))
print("17 direct", (a + 2*b) @ (a - b), " 29 direct", (lambda a, b: (3*a - b) @ (a + 2*b))(v(2, 0), v(cos(radians(60)), np.sin(radians(60)))))
print("(2a-b)(a+3b) direct", (lambda a, b: (2*a - b) @ (a + 3*b))(v(2, 0), 3*v(cos(radians(120)), np.sin(radians(120)))))
