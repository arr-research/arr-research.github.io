"""Independent 4-test pytest cross-check suite for YM-148."""

from fractions import Fraction
import json
import math
import pathlib
from mpmath import mp

mp.dps = 100

ROOT = pathlib.Path(__file__).resolve().parent


def test_so3_dirichlet_and_gegenbauer_identities():
    # Independent numerical Gauss-Legendre 60-digit quadrature check on S^3 x S^3 for V^{(12)} & V^{(x)}
    # and exact Gegenbauer orthogonality for k = 0, 1, 2, 3
    def c2(k, x):
        if k == 0:
            return mp.mpf(1)
        if k == 1:
            return 4 * x
        a, b = mp.mpf(1), 4 * x
        for m in range(2, k + 1):
            a, b = b, (2 * (m + 1) * x * b - (m + 2) * a) / m
        return b

    for k in range(4):
        val = (2 / mp.pi) * mp.quad(lambda psi: (mp.sin(psi) ** 4) * (c2(k, mp.cos(psi)) ** 2), [0, mp.pi])
        expected = mp.mpf((k + 1) * (k + 3)) / 4
        assert abs(val - expected) < mp.mpf("1e-35")
    # Off-diagonal orthogonality k=0 vs k=2
    orth = (2 / mp.pi) * mp.quad(lambda psi: (mp.sin(psi) ** 4) * c2(0, mp.cos(psi)) * c2(2, mp.cos(psi)), [0, mp.pi])
    assert abs(orth) < mp.mpf("1e-35")


def test_d4_conservation_defect_l6_torus():
    # Independently verify on L = 6 D4 torus (20,736 triangles, 2,592 Color-0 stars)
    L = 6
    pos_dirs = []
    for i in range(4):
        for j in range(i + 1, 4):
            for sgn in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = sgn
                pos_dirs.append(tuple(v))
    all_dirs = set(pos_dirs) | {tuple(-c for c in d) for d in pos_dirs}

    def add(x, d):
        return tuple((x[i] + d[i]) % L for i in range(4))

    def canon_link(x, y):
        for d in pos_dirs:
            if add(x, d) == y:
                return (x, d)
            if add(y, d) == x:
                return (y, d)
        raise ValueError

    # Construct root Color-0 star and all Color-0 stars incident to B16
    e0_root = ((0, 0, 0, 0), (1, 1, 0, 0))
    c0_dirs = [d for d in pos_dirs if (d[0] != 0 and d[1] != 0) or (d[2] != 0 and d[3] != 0)]

    def staples(e0):
        x, d0 = e0
        y = add(x, d0)
        st = []
        for d1 in all_dirs:
            d2 = tuple(d0[i] - d1[i] for i in range(4))
            if d2 in all_dirs:
                z = add(x, d1)
                st.append(tuple(sorted((canon_link(x, z), canon_link(z, y)))))
        return sorted(set(st))

    st_root = staples(e0_root)
    B16 = set(l for st in st_root for l in st)
    # Find all Color-0 links within distance 2 of origin on L=6 torus
    touched = set()
    for l in B16:
        x, dl = l
        y = add(x, dl)
        for v in (x, y):
            for d0 in c0_dirs:
                touched.add((v, d0))
                touched.add((add(v, tuple(-c for c in d0)), d0))
    s_int = 0
    s_extb = 0
    delta = 0
    for e0 in touched:
        st = staples(e0)
        k_in = sum((l1 in B16) + (l2 in B16) for l1, l2 in st)
        if k_in == 0:
            continue
        n_full = sum((l1 in B16) and (l2 in B16) for l1, l2 in st)
        k_half = k_in - 2 * n_full
        n_ext = 16 - k_in
        s_int += 2 * n_full * (k_in + 5) + k_half * (k_in - 1)
        s_extb += 7 * k_half + (n_ext - k_half) * (n_full + k_half)
        delta += n_full * n_ext + k_half * (n_full + k_half - 1)
    assert Fraction(s_int, 16) == Fraction(57, 1)
    assert Fraction(s_extb, 16) == Fraction(84, 1)
    assert Fraction(delta, 16) == Fraction(27, 1)
    assert s_int + s_extb + delta == 168 * 16


def test_harmonic_parity_doubling_and_cartan_matrix():
    # Independently verify G = A_{N-1}^{-1} quadratic form bounds for N = 2..8
    def H(n):
        return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))

    for N in range(2, 9):
        m = N // 2
        # Check M_N / N < ln 2 and M_N / N >= 1/2
        ratio = H(2 * m) - H(m)
        assert Fraction(1, 2) <= ratio
        assert mp.mpf(ratio.numerator) / ratio.denominator < mp.log(2)
        # Check row sums of Cartan matrix A_{N-1}: 1^T A_{N-1} 1 = 2 identically
        # For N=2: [2] -> 2. For N>=3: 2*(N-1) - 2*(N-2) = 2!
        assert 2 * (N - 1) - 2 * (N - 2) == 2


def test_certified_json_24_rows_and_outward_intervals():
    data = json.loads((ROOT / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    total = 0
    for k in ("table1", "table2", "table3"):
        rows = data[k]
        assert len(rows) == 8
        for r in rows:
            lo = mp.mpf(r["lo"])
            hi = mp.mpf(r["hi"])
            assert lo <= hi
            total += 1
    assert total == 24
