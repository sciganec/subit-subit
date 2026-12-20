#!/usr/bin/env python3
"""Q-ALT6: перший крок до аксіоматизації логіки рамки F з X і N.

Перевіряє тотожності на 64 станах і рахує класи бісимуляції для різних мов.
Запуск: python3 spec/subit_alt/subit_alt_v0.3/verify_qalt6.py
"""
import sys

S = [(w, e, n) for w in range(4) for e in range(4) for n in range(4)]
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


def R(a, b, i):
    return a[:i] + a[i + 1:] == b[:i] + b[i + 1:]


def classes(atoms, mods):
    color = {s: tuple(A(s) for A in atoms) for s in S}
    uniq = {k: i for i, k in enumerate(sorted(set(color.values())))}
    color = {s: uniq[v] for s, v in color.items()}
    while True:
        sig = {}
        for s in S:
            parts = [color[s]]
            for m in mods:
                if m in "wen":
                    i = "wen".index(m)
                    parts.append(tuple(sorted({color[t] for t in S if R(s, t, i)})))
                else:
                    f = X if m == "X" else N
                    parts.append(color[f(s)])
            sig[s] = tuple(parts)
        uniq = {}
        c2 = {}
        for s in S:
            if sig[s] not in uniq:
                uniq[sig[s]] = len(uniq)
            c2[s] = uniq[sig[s]]
        if len(set(c2.values())) == len(set(color.values())):
            return len(set(c2.values()))
        color = c2


def main():
    checks = [
        ("X^4 = id", all(X(X(X(X(s)))) == s for s in S)),
        ("N^4 = N^2", all(N(N(N(N(s)))) == N(N(s)) for s in S)),
        ("N^2(w,e,n) = (e,e,e)", all(N(N(s)) == (s[1], s[1], s[1]) for s in S)),
    ]
    for i, name in enumerate("wen"):
        checks.append(
            (f"X комутує з R_{name}", all(R(X(a), X(b), i) == R(a, b, i) for a in S for b in S))
        )
    checks.append(
        ("R_n = рівність (w,e)", all(R(a, b, 2) == (a[:2] == b[:2]) for a in S for b in S))
    )
    checks.append(
        ("N не зберігає R_e", not all(R(N(a), N(b), 1) == R(a, b, 1) for a in S for b in S))
    )

    ok = True
    for name, val in checks:
        print(f"{'PASS' if val else 'FAIL'}: {name}")
        ok = ok and val

    A = lambda i, v: (lambda s, i=i, v=v: s[i] == v)
    atom_sets = [
        ("немає атомів", []),
        ("{w=0}", [A(0, 0)]),
        ("{w=e=n=0}", [A(0, 0), A(1, 0), A(2, 0)]),
        ("усі 12 координатних атомів", [A(i, v) for i in range(3) for v in range(4)]),
    ]
    mod_sets = [
        ("S5", ["w", "e", "n"]),
        ("S5+X", ["w", "e", "n", "X"]),
        ("S5+N", ["w", "e", "n", "N"]),
        ("S5+X+N", ["w", "e", "n", "X", "N"]),
    ]
    print("\nКласи бісимуляції:")
    print("| Атоми | " + " | ".join(name for name, _ in mod_sets) + " |")
    print("| :-- | " + " | ".join("--:" for _ in mod_sets) + " |")
    for aname, atoms in atom_sets:
        row = [str(classes(atoms, mods)) for _, mods in mod_sets]
        print(f"| {aname} | " + " | ".join(row) + " |")

    # Уточнення: вплив X залежить від наявності атома по осі n (X зсуває саме n).
    print("\nВплив X для всіх підмножин атомів {w=0, e=0, n=0}:")
    print("| Атоми | S5+N | S5+X+N |")
    print("| :-- | --: | --: |")
    names = ["w=0", "e=0", "n=0"]
    from itertools import combinations
    for r in range(4):
        for combo in combinations(range(3), r):
            atoms = [A(i, 0) for i in combo]
            label = "{" + ",".join(names[i] for i in combo) + "}" if combo else "немає"
            a = classes(atoms, ["w", "e", "n", "N"])
            b = classes(atoms, ["w", "e", "n", "X", "N"])
            print(f"| {label} | {a} | {b} |")

    print("\nQ-ALT6: перший крок перевірено; повна аксіоматизація лишається ВІДКРИТОЮ.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
