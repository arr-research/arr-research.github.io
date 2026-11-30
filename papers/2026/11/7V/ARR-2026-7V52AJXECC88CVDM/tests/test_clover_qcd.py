"""
Independent verification suite (4/4 pytest) for YM-42:
Exact Non-Perturbative Bounds for Clover-Improved (Sheikholeslami-Wohlert) SU(N) Lattice QCD.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "clover_qcd_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "CloverQcdCerts.lean"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")


def rand_sun(rng: np.random.Generator, N: int) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def rand_su_alg(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    x = 0.5 * (a - a.conj().T)
    x -= np.trace(x) / N * np.eye(N)
    return x


def expm_su(M: np.ndarray) -> np.ndarray:
    w, v = np.linalg.eig(M)
    return v @ np.diag(np.exp(w)) @ np.linalg.inv(v)


def gamma_4d():
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    Z2 = np.zeros((2, 2), dtype=complex)
    g0 = np.block([[Z2, I2], [I2, Z2]])
    g1 = np.block([[Z2, -1j * s1], [1j * s1, Z2]])
    g2 = np.block([[Z2, -1j * s2], [1j * s2, Z2]])
    g3 = np.block([[Z2, -1j * s3], [1j * s3, Z2]])
    g5 = g0 @ g1 @ g2 @ g3
    return [g0, g1, g2, g3], g5


def test_clover_norm_dichotomy_and_singlet_saturation():
    """Verify ||M_clov^(4D)||_op <= sqrt(3) for Abelian/commuting vs <= 3 for SU(N), saturated on SU(2) singlet."""
    gammas, g5 = gamma_4d()
    sig = {}
    for mu in range(4):
        for nu in range(mu + 1, 4):
            sig[(mu, nu)] = 0.5j * (gammas[mu] @ gammas[nu] - gammas[nu] @ gammas[mu])
            assert np.allclose(sig[(mu, nu)], sig[(mu, nu)].conj().T)
            assert np.allclose(sig[(mu, nu)] @ g5, g5 @ sig[(mu, nu)])
            assert np.allclose(sig[(mu, nu)] @ sig[(mu, nu)], np.eye(4))
    # Verify exact HS orthogonality Tr(sig_{mu,nu} sig_{a,b}) = 4 delta
    pairs = list(sig.keys())
    for p1 in pairs:
        for p2 in pairs:
            tr = np.trace(sig[p1] @ sig[p2])
            assert abs(tr - (4.0 if p1 == p2 else 0.0)) < 1e-12

    # Abelian N=1 max norm = sqrt(3):
    rng = np.random.default_rng(4201)
    for _ in range(50):
        F_ab = {p: rng.uniform(-1.0, 1.0) for p in pairs}
        M_ab = -0.5 * sum(sig[p] * F_ab[p] for p in pairs)
        nrm = np.linalg.norm(M_ab, ord=2)
        assert nrm <= math.sqrt(3.0) + 1e-12
    # Saturate Abelian bound at E_k = B_k = 1 (note B_2 = F_{31} = -F_{13}):
    F_ab_sat = {(0, 1): 1.0, (0, 2): 1.0, (0, 3): 1.0, (2, 3): 1.0, (1, 3): -1.0, (1, 2): 1.0}
    M_ab_max = -0.5 * sum(sig[p] * F_ab_sat[p] for p in pairs)
    assert abs(np.linalg.norm(M_ab_max, ord=2) - math.sqrt(3.0)) < 1e-12

    # Non-Abelian SU(2) exact saturation = 3.0 on spin-color singlet!
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    # Build valid SU(2) plaquettes i*sigma_k so F^H = sigma_k:
    # Pairs: (0,1)->s1, (0,2)->s2, (0,3)->s3, (2,3)->s1, (1,3)->-s2, (1,2)->s3
    F_su2 = {(0, 1): s1, (0, 2): s2, (0, 3): s3, (2, 3): s1, (1, 3): -s2, (1, 2): s3}
    for F in F_su2.values():
        U_p = 1j * F
        assert abs(np.linalg.det(U_p) - 1.0) < 1e-12
        assert np.allclose(U_p @ U_p.conj().T, np.eye(2))
    M_su2 = -0.5 * sum(np.kron(sig[p], F_su2[p]) for p in pairs)
    eigs = np.sort(np.real(np.linalg.eigvalsh(M_su2)))
    assert np.allclose(eigs, [-3.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0], atol=1e-12)
    assert abs(np.linalg.norm(M_su2, ord=2) - 3.0) < 1e-12


def test_2d_constant_su2_clover_exact_spectrum():
    """Verify exact 4-plaquette clover average Q_01 = P1+P2+P3+P4, peak ||M_clov||=1/4 at r=1/2, pi/2 Abelian saturation=1/2, and det D_SW(0)."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    sig01 = 0.5j * (s1 @ s2 - s2 @ s1)  # = -s3
    for r_row in data["exact_2d_su2"]:
        r_val = 1.0 / math.sqrt(2.0) if r_row["sin2_alpha"] == "1/sqrt(2)" else eval(r_row["sin2_alpha"])
        m0 = eval(r_row["m0"])
        csw = eval(r_row["c_sw"])
        al = math.asin(math.sqrt(r_val))
        U0 = math.cos(al) * np.eye(2) + 1j * math.sin(al) * s1
        U1 = math.cos(al) * np.eye(2) + 1j * math.sin(al) * s2
        # Build ALL FOUR oriented counterclockwise clover plaquettes explicitly!
        P1 = U0 @ U1 @ U0.conj().T @ U1.conj().T
        P2 = U1 @ U0.conj().T @ U1.conj().T @ U0
        P3 = U0.conj().T @ U1.conj().T @ U0 @ U1
        P4 = U1.conj().T @ U0 @ U1 @ U0.conj().T
        Q01 = P1 + P2 + P3 + P4
        F01 = (Q01 - Q01.conj().T) / 8.0j
        # Verify exact cancellation of sigma_1, sigma_2 -> F01 = -2 r (1-r) sigma_3
        assert np.allclose(F01, -2.0 * r_val * (1.0 - r_val) * s3, atol=1e-12)
        M_clov = -0.5 * np.kron(sig01, F01)
        assert abs(np.linalg.norm(F01, ord=2) - r_row["f_norm"]["lo_i"] / 1e12) < 1e-10
        assert abs(np.linalg.norm(M_clov, ord=2) - r_row["m_clov_norm"]["lo_i"] / 1e12) < 1e-10
        Pm0, Pp0 = 0.5 * (np.eye(2) - s1), 0.5 * (np.eye(2) + s1)
        Pm1, Pp1 = 0.5 * (np.eye(2) - s2), 0.5 * (np.eye(2) + s2)
        Dw0 = (m0 + 2.0) * np.eye(4) - np.kron(Pm0, U0) - np.kron(Pp0, U0.conj().T) - np.kron(Pm1, U1) - np.kron(Pp1, U1.conj().T)
        Dsw0 = Dw0 + csw * M_clov
        det_num = float(np.real(np.linalg.det(Dsw0)))
        assert abs(det_num - r_row["det_k0"]["lo_i"] / 1e12) < 1e-9
        # Verify gamma5-Hermiticity:
        g5 = np.kron(s3, np.eye(2))
        assert np.allclose(g5 @ Dsw0 @ g5, Dsw0.conj().T, atol=1e-12)

    # Also verify exact universal 2D saturation ||M_clov^(2D)|| = 1/2 via uniform Phi = pi/2 Abelian flux on L=4!
    L = 4
    u_ab = {}
    for x0 in range(L):
        for x1 in range(L):
            u_ab[(x0, x1, 0)] = 1.0 + 0j
            u_ab[(x0, x1, 1)] = np.exp(1j * (math.pi / 2.0) * x0)
    # Every site has all 4 counterclockwise plaquettes = +i -> F01^H = +1 -> ||M_clov|| = 1/2
    for x0 in range(L):
        for x1 in range(L):
            xm0, xm1, xp0, xp1 = (x0 - 1) % L, (x1 - 1) % L, (x0 + 1) % L, (x1 + 1) % L
            p1 = u_ab[(x0, x1, 0)] * u_ab[(xp0, x1, 1)] * np.conj(u_ab[(x0, xp1, 0)]) * np.conj(u_ab[(x0, x1, 1)])
            p2 = u_ab[(x0, x1, 1)] * np.conj(u_ab[(xm0, xp1, 0)]) * np.conj(u_ab[(xm0, x1, 1)]) * u_ab[(xm0, x1, 0)]
            p3 = np.conj(u_ab[(xm0, x1, 0)]) * np.conj(u_ab[(xm0, xm1, 1)]) * u_ab[(xm0, xm1, 0)] * u_ab[(x0, xm1, 1)]
            p4 = np.conj(u_ab[(x0, xm1, 1)]) * u_ab[(x0, xm1, 0)] * u_ab[(xp0, xm1, 1)] * np.conj(u_ab[(x0, x1, 0)])
            F_ab = ((p1 + p2 + p3 + p4) - np.conj(p1 + p2 + p3 + p4)) / 8.0j
            assert abs(F_ab - 1.0) < 1e-12


def test_2d_lattice_clover_hessian_orthogonality_and_derivatives():
    """Verify exact orthogonality Tr((D_W')^dag M_clov') = 0, ||M_clov'||_HS, ||M_clov''||_1, and Hess S_SW on a 4x4 SU(2) lattice."""
    rng = np.random.default_rng(4202)
    L = 4
    N = 2
    V = L * L
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    sig01 = -s3

    def build_2d_sw(U_map, m0, csw):
        dim = V * 2 * N
        Dw = (m0 + 2.0) * np.eye(dim, dtype=complex)
        Mcl = np.zeros((dim, dim), dtype=complex)
        for x0 in range(L):
            for x1 in range(L):
                idx = x0 * L + x1
                for mu, (dx0, dx1), gam in [(0, (1, 0), s1), (1, (0, 1), s2)]:
                    y0, y1 = (x0 + dx0) % L, (x1 + dx1) % L
                    jdx = y0 * L + y1
                    Pm, Pp = 0.5 * (np.eye(2) - gam), 0.5 * (np.eye(2) + gam)
                    u = U_map[(x0, x1, mu)]
                    Dw[idx * 2 * N:(idx + 1) * 2 * N, jdx * 2 * N:(jdx + 1) * 2 * N] -= np.kron(Pm, u)
                    Dw[jdx * 2 * N:(jdx + 1) * 2 * N, idx * 2 * N:(idx + 1) * 2 * N] -= np.kron(Pp, u.conj().T)
                # 4 plaquettes around (x0, x1):
                xm0, xm1 = (x0 - 1) % L, (x1 - 1) % L
                xp0, xp1 = (x0 + 1) % L, (x1 + 1) % L
                p1 = U_map[(x0, x1, 0)] @ U_map[(xp0, x1, 1)] @ U_map[(x0, xp1, 0)].conj().T @ U_map[(x0, x1, 1)].conj().T
                p2 = U_map[(x0, x1, 1)] @ U_map[(xm0, xp1, 0)].conj().T @ U_map[(xm0, x1, 1)].conj().T @ U_map[(xm0, x1, 0)]
                p3 = U_map[(xm0, x1, 0)].conj().T @ U_map[(xm0, xm1, 1)].conj().T @ U_map[(xm0, xm1, 0)] @ U_map[(x0, xm1, 1)]
                p4 = U_map[(x0, xm1, 1)].conj().T @ U_map[(x0, xm1, 0)] @ U_map[(xp0, xm1, 1)] @ U_map[(x0, x1, 0)].conj().T
                Q = p1 + p2 + p3 + p4
                F01 = (Q - Q.conj().T) / 8.0j
                Mcl[idx * 2 * N:(idx + 1) * 2 * N, idx * 2 * N:(idx + 1) * 2 * N] = -0.5 * np.kron(sig01, F01)
        return Dw, Mcl

    U0 = {(x0, x1, mu): rand_sun(rng, N) for x0 in range(L) for x1 in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    eps = 1e-4
    Up = {e: U0[e] @ expm_su(eps * X[e]) for e in U0}
    Um = {e: U0[e] @ expm_su(-eps * X[e]) for e in U0}
    Dw0, M0 = build_2d_sw(U0, 2.5, 1.0)
    Dwp, Mp = build_2d_sw(Up, 2.5, 1.0)
    Dwm, Mm = build_2d_sw(Um, 2.5, 1.0)
    Dw_p = (Dwp - Dwm) / (2 * eps)
    M_p = (Mp - Mm) / (2 * eps)
    M_pp = (Mp - 2 * M0 + Mm) / (eps ** 2)
    # Exact HS orthogonality between off-diagonal Dw' and site-diagonal M_clov':
    assert abs(np.trace(Dw_p.conj().T @ M_p)) < 1e-10
    # In 2D (n_s=2, 2 plaquettes/link, 4 corners -> factor 8 for ||F'||_HS^2; ||sig01||_HS^2/4 = 1/2 -> <= 4; ||M''||_1 <= 8):
    m_p_hs2 = float(np.real(np.trace(M_p.conj().T @ M_p)))
    m_pp_tr1 = float(np.sum(np.linalg.svd(M_pp, compute_uv=False)))
    assert m_p_hs2 <= 4.0 + 1e-4
    assert m_pp_tr1 <= 8.0 + 1e-3
    # Verify finite-difference Hessian of S_SW = -2 Re ln det(D_W + c_SW M_clov):
    csw = 1.0
    m0 = 2.5
    delta_2d = m0 - 0.5 * csw
    vals_S = []
    for Dw_k, M_k in [(Dwm, Mm), (Dw0, M0), (Dwp, Mp)]:
        _, logabs = np.linalg.slogdet(Dw_k + csw * M_k)
        vals_S.append(-2.0 * float(logabs))
    hess_fd = (vals_S[2] - 2.0 * vals_S[1] + vals_S[0]) / (eps ** 2)
    # 2D bound: 2*( (2 + 8 csw)/delta + (2 + 4 csw^2)/delta^2 )
    h_2d_bound = 2.0 * ((2.0 + 8.0 * csw) / delta_2d + (2.0 + 4.0 * csw ** 2) / (delta_2d ** 2))
    assert abs(hess_fd) <= h_2d_bound + 1e-4


def test_lean_zero_axioms_and_json_parity():
    """Verify standalone Lean 4.36.0 compiles with 0 warnings, 0 sorry, and 0 axioms."""
    lean_text = LEAN_PATH.read_text(encoding="utf-8")
    assert "import " not in lean_text
    assert "sorry" not in lean_text
    for line in lean_text.splitlines():
        s = line.strip()
        if not s.startswith("--") and not s.startswith("#print"):
            assert not s.startswith("axiom ")
    res = subprocess.run(
        [str(LEAN_BIN), "-DwarningAsError=true", str(LEAN_PATH)],
        capture_output=True, text=True, check=False,
    )
    assert res.returncode == 0, f"Lean failed:\n{res.stdout}\n{res.stderr}"
    assert "does not depend on any axioms" in res.stdout
    assert "propext" not in res.stdout and "Classical.choice" not in res.stdout and "Quot.sound" not in res.stdout
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert len(data["all_beta_4d"]) == 8
    assert len(data["exact_2d_su2"]) == 6
    assert len(data["be4d_clover"]) == 8
