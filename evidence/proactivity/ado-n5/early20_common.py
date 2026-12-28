"""Common fast reliability for early-20 phase-10 work.

Model (ado.py / rotation-lemma-report): juror ability a at posterior
u=2Pr(A|h)-1 herds (votes sgn u, u unchanged) if |u|>=a; else
  u_A=(u+a)/(2+au-u^2), u_B=(u-a)/(2-au-u^2),
  Pr(vote A|u)=1/2+u(2+a^2-u^2)/(4a).
rho = Pr(majority correct), prior 1/2.  By symmetry rho = Pr_A(maj A).
We compute rho via the gain decomposition (gain-phase5-report, proved
identity): for order with suffix (z,w), z>w,
  rho = 1/2 + S + Gain_z + Gain_w,
  S = (1/2) E|u3|, Gain_z = sum_{|d3|=1} P (z-|u3|)_+^2/(4z),
  Gain_w = sum_{d4=0} P (w-|u4|)_+^2/(4w).
Histories are unconditional (prior 1/2).  Vectorised over samples:
a has shape (N,5) abilities a1..a5 (1-based), order is a digit string
of 0-based ranks, e.g. ADO='23410'.
"""
import numpy as np

ORDERS20 = """14320 41320 34210 43210 04132 04231 04321 14032 14230 24031
24130 34021 40132 40231 40321 41032 41230 42031 42130 43021""".split()
EXTRA = ["24310", "42310"]  # see report: synthesis row-1 discrepancy
ADO, DADO = "23410", "13420"


def histories(a, order):
    """After first three votes: arrays u (N,8), p (N,8), d (8,)."""
    N = a.shape[0]
    u = np.zeros((N, 1)); p = np.ones((N, 1)); d = np.zeros(1, dtype=int)
    for k in range(3):
        ab = a[:, int(order[k])][:, None]          # (N,1)
        herd = np.abs(u) >= ab
        pA = np.where(herd, (u > 0).astype(float),
                      0.5 + u * (2 + ab**2 - u**2) / (4 * ab))
        uA = np.where(herd, u, (u + ab) / (2 + ab * u - u**2))
        uB = np.where(herd, u, (u - ab) / (2 - ab * u - u**2))
        u = np.concatenate([uA, uB], axis=1)
        p = np.concatenate([p * pA, p * (1 - pA)], axis=1)
        d = np.concatenate([d + 1, d - 1])
    return u, p, d


def rho_gain(a, order):
    """rho and (S, Gain_z, Gain_w), vectorised. a:(N,5)."""
    u, p, d = histories(a, order)
    z = a[:, int(order[3])][:, None]; w = a[:, int(order[4])][:, None]
    S = 0.5 * np.sum(p * np.abs(u), axis=1)
    gz = np.sum(p * (np.abs(d) == 1)[None, :] *
                np.maximum(z - np.abs(u), 0)**2 / (4 * z), axis=1)
    # fourth vote: only histories that can reach d4=0, i.e. |d3|=1
    herd = np.abs(u) >= z
    pA = np.where(herd, (u > 0).astype(float),
                  0.5 + u * (2 + z**2 - u**2) / (4 * z))
    uA = np.where(herd, u, (u + z) / (2 + z * u - u**2))
    uB = np.where(herd, u, (u - z) / (2 - z * u - u**2))
    # d4=0: d3=1 & vote B, or d3=-1 & vote A
    gw = np.zeros(a.shape[0])
    m = (d == 1)[None, :]
    gw += np.sum(np.where(m, p * (1 - pA) *
                          np.maximum(w - np.abs(uB), 0)**2 / (4 * w), 0), axis=1)
    m = (d == -1)[None, :]
    gw += np.sum(np.where(m, p * pA *
                          np.maximum(w - np.abs(uA), 0)**2 / (4 * w), 0), axis=1)
    return 0.5 + S + gz + gw, S, gz, gw


def rho(a, order):
    return rho_gain(a, order)[0]


def gaps(a, orders=ORDERS20):
    """gap = max(rho_ADO,rho_DADO)-rho_rival, plus which candidate wins."""
    ra, rl = rho(a, ADO), rho(a, DADO)
    best = np.maximum(ra, rl)
    out = {o: best - rho(a, o) for o in orders}
    return out, ra, rl
