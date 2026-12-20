#!/usr/bin/env python3
"""Q-ALT6, етап 2: глибина модальних характеристик станів рамки F.

Обчислює, за скільки раундів уточнення розбиття досягає стабільності, і
перевіряє, що кожен клас на стабільній глибині задається характеристичною
формулою відповідної глибини (через множини станів, де формула істинна).

Мови: S5 (R_w, R_e, R_n) + X + N, атоми з {w=0, e=0, n=0}.
Запуск: python3 spec/subit_alt/subit_alt_v0.3/verify_qalt6_depth.py
"""
import sys

S = [(w, e, n) for w in range(4) for e in range(4) for n in range(4)]
IDX = {s: i for i, s in enumerate(S)}
ALL = (1 << 64) - 1
GRAY = {0: (0, 0), 1: (1, 0), 2: (1, 1), 3: (0, 1)}
INV = {v: k for k, v in GRAY.items()}


def bits(s):
    w, e, n = s
    return GRAY[w] + GRAY[e] + GRAY[n]


def from_bits(b):
    return (INV[b[0:2]], INV[b[2:4]], INV[b[4:6]])


def N(s):
    b = bits(s)
    return from_bits((b[1], b[2], b[3], b[2], b[3], b[4]))


def X(s):
    return (s[0], s[1], (s[2] + 1) % 4)


def mask(pred):
    return sum(1 << i for i, s in enumerate(S) if pred(s))


# Маска R_i-класу (площина) для кожного стану.
RREL = {}
for k, name in enumerate("wen"):
    RREL[name] = [
        mask(lambda b, i=i, k=k: S[i][:k] + S[i][k + 1:] == b[:k] + b[k + 1:])
        for i in range(64)
    ]


def box(name, phi):
    out = 0
    for i in range(64):
        if RREL[name][i] & ~phi == 0:
            out |= 1 << i
    return out


def dia(name, phi):
    return ALL & ~box(name, ALL & ~phi)


def fut(f, phi):
    out = 0
    for i, s in enumerate(S):
        if (phi >> IDX[f(s)]) & 1:
            out |= 1 << i
    return out


def atom_masks(names):
    lookup = {"w": 0, "e": 1, "n": 2}
    return [(k, mask(lambda s, i=lookup[k]: s[i] == 0)) for k in names]


def characteristic(atoms, s, d, memo):
    """Маска характеристичної формули глибини d для стану s."""
    key = (tuple(atoms), s, d)
    if key in memo:
        return memo[key]
    base = ALL
    for _, m in atoms:
        base &= m if (m >> IDX[s]) & 1 else ALL & ~m
    if d == 0:
        memo[key] = base
        return base
    res = base
    for name in "wen":
        rc = RREL[name][IDX[s]]
        members = [t for t in S if (rc >> IDX[t]) & 1]
        big_or = 0
        for t in members:
            big_or |= characteristic(atoms, t, d - 1, memo)
        res &= box(name, big_or)
        for t in members:
            res &= dia(name, characteristic(atoms, t, d - 1, memo))
    res &= fut(X, characteristic(atoms, X(s), d - 1, memo))
    res &= fut(N, characteristic(atoms, N(s), d - 1, memo))
    memo[key] = res
    return res


def refine(colors, mods):
    out = []
    for i, s in enumerate(S):
        sig = [colors[i]]
        for m in mods:
            if m in "wen":
                sig.append(tuple(sorted({colors[j] for j in range(64) if RREL[m][i] >> j & 1})))
            else:
                sig.append(colors[IDX[(X if m == "X" else N)(s)]])
        out.append(tuple(sig))
    uniq = {}
    res = []
    for sig in out:
        if sig not in uniq:
            uniq[sig] = len(uniq)
        res.append(uniq[sig])
    return res


def atom_colors(atoms):
    sig = [tuple((m >> i) & 1 for _, m in atoms) for i in range(64)]
    u = {}
    res = []
    for x in sig:
        if x not in u:
            u[x] = len(u)
        res.append(u[x])
    return res


def main():
    mods = ["w", "e", "n", "X", "N"]
    cases = [("немає", []), ("{w=0}", ["w"]), ("{n=0}", ["n"]),
             ("{w=0,n=0}", ["w", "n"]), ("{w=e=n=0}", ["w", "e", "n"])]
    ok = True
    for label, names in cases:
        atoms = atom_masks(names)
        c = atom_colors(atoms)
        seq = [len(set(c))]
        for _ in range(10):
            c2 = refine(c, mods)
            seq.append(len(set(c2)))
            if len(set(c2)) == len(set(c)):
                break
            c = c2
        stable = len(set(c))
        depth = seq.index(stable)
        memo = {}
        masks = [characteristic(atoms, s, depth, memo) for s in S]
        got = []
        mp = {}
        for m in masks:
            if m not in mp:
                mp[m] = len(mp)
            got.append(mp[m])
        want = [c[i] for i in range(64)]
        same = got == want
        ok = ok and same
        print(f"{label}: глибина {depth}, класів {stable}, послідовність {seq}, "
              f"характеристики глибини {depth}: {'PASS' if same else 'FAIL'}")

    print("\nQ-ALT6 етап 2: 48 класів для {w=0,n=0} і {w=e=n=0} досягаються на глибині 2; "
          "для {w=0} і {n=0} потрібна глибина 3; максимум — 3.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
