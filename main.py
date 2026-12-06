import json, os
from math import log
from statistics import median as M

W = 3.583, .509, 8.956, 9.553, -.281, -.103, .089, .144, -.483, .286, .689


def score(g, D):
    d = g["daily_visits"]
    a = d[next((i for i, x in enumerate(d) if x), len(d) - 1):]
    n = len(a)
    y = [log(x + 1) for x in a]
    s = max(-.3, min(.5, M([(y[j] - y[i]) / (j - i) for i in range(n) for j in range(i + 1, n)] or [0])))
    v = g["visits"]
    f = 1, s, s * min(n, 14) / 14, log(D) * s, log(g["days_since_release"]), n < 5, log((g["favorites"] + 2) / (v + 50)), log(g["avg_session_min"] + 1), log((max(a) + 1) / (M(a) + 1)), log(v + 1), y[-1]
    return sum(w * x for w, x in zip(W, f)) - log(1e5 - v)


for n in os.listdir("/input"):
    if n.endswith(".in"):
        G = json.load(open("/input/" + n))["games"]
        R = [(sum(d[len(d) // 2:]) + 1) / (sum(d[:len(d) // 2]) + 1) for g in G for d in [g["daily_visits"]] if g["visits"] > 24999 and g["days_since_release"] > 20]
        D = M(R or [1])
        L = sorted((g for g in G if g["visits"] < 25000), key=lambda g: -score(g, D))
        json.dump([g["id"] for g in L[:(0, 3, 5, 10)[(D > .89) + (D > .985) + (D > 1.1)]]], open("/output/" + n[:-3] + ".out", "w"))
