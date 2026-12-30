"""Figures of MICS-I version 003.  Run from code/:  python3 make_figures.py
(after verify_mics_i_v003.py and alphabets_mics_i_v003.py, whose JSON files are read here)."""
import json, math
from fractions import Fraction as F
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from mics2_core import Config
from tail import Tail, dot
import verify_mics_i_v003 as V3

plt.rcParams.update({"font.size": 9, "figure.dpi": 150, "savefig.dpi": 220, "mathtext.fontset": "cm"})


def results():
    return json.load(open("verify_mics_i_v003.json"))



def out(name):
    plt.savefig(f"../figures/{name}.pdf", bbox_inches="tight")
    plt.close("all")


def cartesian(a, b):
    X, Y = np.meshgrid(a, b)
    return X, Y, np.column_stack([X.ravel(), Y.ravel()])


def fig_cone():
    """planar example: curvature, critical density and critical cone in the parameter plane"""
    t = Tail(V3.PLANAR4)
    a = np.linspace(-12, 24, 481)
    X, Y, th = cartesian(a, a)
    lm, lf = t.evaluate(th)
    fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.2))
    im = ax[0].pcolormesh(X, Y, np.clip(lf / math.log(10), -6, 12).reshape(X.shape), cmap="magma", shading="auto",
                          rasterized=True)
    plt.colorbar(im, ax=ax[0], label=r"$\log_{10}\,\Vert\mathcal{R}-1/4\Vert$", fraction=0.046)
    dens = np.exp(lm + 1.5 * lf)
    im = ax[1].pcolormesh(X, Y, np.clip(dens, 0, 0.03).reshape(X.shape), cmap="viridis", shading="auto",
                          rasterized=True)
    plt.colorbar(im, ax=ax[1], label=r"$\Vert\mathcal{R}-1/4\Vert^{3/2}\,dV/d\theta$", fraction=0.046)
    for x in ax:
        for u in ((1, 0), (1, 1)):
            x.plot([0, 24 * u[0]], [0, 24 * u[1]], color="white", lw=0.9, ls="--")
        x.set_aspect("equal")
        x.set_xlabel(r"$\theta_1$")
        x.set_xlim(-12, 24)
        x.set_ylim(-12, 24)
    ax[0].set_ylabel(r"$\theta_2$")
    ax[1].text(16, 7, r"$\sqrt{3}/81$", color="black", ha="center", fontsize=9)
    plt.tight_layout()
    out("fig01_critical_cone")


def sphere_grid(n=360):
    az = np.linspace(-180, 180, n)
    el = np.linspace(-90, 90, n // 2)
    A, E = np.meshgrid(np.radians(az), np.radians(el))
    U = np.stack([np.cos(E) * np.cos(A), np.cos(E) * np.sin(A), np.sin(E)], -1).reshape(-1, 3)
    return az, el, U


def exponent_on(t, U, quantity_forms):
    """rho at many directions: group the directions by ordering of levels"""
    c = t.c
    W = np.array([[float(x) for x in w] for w in c.W])
    h = U @ W.T
    order = np.argsort(-h, axis=1, kind="stable")
    rho = np.zeros(len(U))
    keys, inv = np.unique(order, axis=0, return_inverse=True)
    gap = np.diff(np.sort(h, axis=1), axis=1).min(1)        # distance from a tie of levels
    for i, key in enumerate(keys):
        sel = np.where(inv.ravel() == i)[0]
        u = [F(float(x)) for x in U[sel[np.argmax(gap[sel])]]]
        B = c.data(u)[3]
        forms = np.array([[float(x) for x in f] for f in quantity_forms(B)])
        rho[sel] = (U[sel] @ forms.T).max(1) if len(forms) else np.nan
    V = np.zeros(len(U))
    bases = [list(B) for B in t.bases]
    d = h.max(1, keepdims=True) - h
    V = np.min(np.stack([d[:, B].sum(1) for B in bases]), axis=0) / 2
    return rho, V


def lonlat(u):
    u = np.array(u, float)
    u /= np.linalg.norm(u)
    return math.degrees(math.atan2(u[1], u[0])), math.degrees(math.asin(u[2]))


def arc(ax, a, b, **kw):
    a, b = np.array(a, float), np.array(b, float)
    pts = [lonlat((1 - s) * a + s * b) for s in np.linspace(0, 1, 200)]
    x, y = np.array(pts).T
    x = x.copy()
    y = y.copy()
    jump = np.where(np.abs(np.diff(x)) > 180)[0]
    x[jump] = np.nan
    ax.plot(x, y, **kw)


def fig_sphere():
    """rank three: critical directions of {1,2,3,4,9} and of the five-point example"""
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 5.6), sharex=True)
    cases = [(V3.labelled([1, 2, 3, 4, 9]), r"$\{1,2,3,4,9\}$, $k=2$"), (V3.RANK3K3, r"five points, $k=3$")]
    for ax, (W, title) in zip(axes, cases):
        t = Tail(W)
        q, k, faces = t.critical()
        az, el, U = sphere_grid(720)
        rho, V = exponent_on(t, U, t.forms)
        val = np.clip(rho, 0, None) / V * float(q)
        im = ax.pcolormesh(az, el, val.reshape(len(el), len(az)), cmap="Blues", vmin=0, vmax=1, shading="auto",
                           rasterized=True)
        for gens, cell in faces:
            g = [[float(x) for x in e] for e in gens]
            if k == 2:
                arc(ax, g[0], g[1], color="crimson", lw=2.2)
            else:
                for i in range(len(g)):
                    arc(ax, g[i], g[(i + 1) % len(g)], color="crimson", lw=1.4)
            for e in g:
                ax.plot(*lonlat(e), "o", color="crimson", ms=4)
        ax.set_title(title, fontsize=9)
        ax.set_ylabel("latitude")
    axes[1].set_xlabel("longitude")
    fig.colorbar(im, ax=axes, label=r"$q_*\,\max(\rho,0)/V$", fraction=0.04)
    out("fig02_critical_sets")


def fig_profile():
    """flat square pyramid: the transverse profile whose integral is the tail constant"""
    t = Tail(V3.FLATSQUARE)
    q, k, faces = t.critical()
    gens, cell = faces[0]
    e = np.array(gens[0], float)
    e /= np.linalg.norm(e)
    basis = np.linalg.svd(e[None, :])[2][1:]
    a = np.linspace(-9, 9, 361)
    X, Y, P = cartesian(a, a)
    Z = P @ basis
    prof = t.limit_density(gens, cell, Z, float(q))
    total = prof.sum() * (a[1] - a[0]) ** 2
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))
    im = ax[0].pcolormesh(X, Y, prof.reshape(X.shape), cmap="viridis", shading="auto", rasterized=True)
    plt.colorbar(im, ax=ax[0], label=r"$A(z)\,B(z)^{3/2}$", fraction=0.046)
    ax[0].set_aspect("equal")
    ax[0].set_xlabel(r"$z_1$")
    ax[0].set_ylabel(r"$z_2$")
    for row, style in ((180, "-"), (220, "--"), (260, ":")):
        ax[1].semilogy(a, prof.reshape(X.shape)[row], style, lw=1.2, label=rf"$z_2={a[row]:.0f}$")
    ax[1].set_xlabel(r"$z_1$")
    ax[1].set_ylabel(r"$A\,B^{3/2}$")
    ax[1].legend(frameon=False)
    plt.tight_layout()
    out("fig03_transverse_profile")
    return float(total)


def fig_sampling():
    """volume of the large-curvature set against the tail law"""
    cases = results()["tail_law_sampling"]["cases"]
    fig, ax = plt.subplots(1, 3, figsize=(7.6, 2.7))
    names = [("four_points_planar", r"four planar points, $k=2$", 1),
             ("labels_1_2_3_4_9", r"$\{1,2,3,4,9\}$, $k=2$", 1),
             ("five_points_rank_three", r"five points, $k=3$", 2)]
    for x, (name, title, deg) in zip(ax, names):
        d = cases[name]
        L, y, e, C = (np.array(d["logT"]), np.array(d["scaled_volume"]), np.array(d["standard_error"]), d["constant"])
        s = np.linspace(L[0], L[-1], 200)
        # leading term fixed by the theorem, lower-order terms fitted
        low = np.polyfit(L, y - C * L ** deg, deg - 1, w=1 / e)
        x.plot(s, C * s ** deg + np.polyval(low, s), color="crimson", lw=1.1, label="leading coefficient from theorem")
        x.errorbar(L, y, 3 * e, fmt="ko", ms=3.5, lw=0.8, label="sampled volume")
        x.set_title(title, fontsize=9)
        x.set_xlabel(r"$\log T$")
    ax[0].set_ylabel(r"$T^{3/2}\,\mathrm{Vol}\{\Vert\mathcal{R}-1/4\Vert>T\}$")
    ax[0].legend(frameon=False, fontsize=7)
    plt.tight_layout()
    out("fig04_tail_law")


def fig_concentration():
    t = Tail(V3.PLANAR4)
    rng = np.random.default_rng(11)
    q = 1.5
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))
    colours = ("#9ecae1", "#4292c6", "#08306b")
    for L, colour in zip((20.0, 60.0, 180.0), colours):
        tilt = 1 - 1.0 / (q * L)
        pts, wts = [], []
        for cell, gens in t.simplices():
            E = np.array(gens, float)
            rate = E @ np.array(cell["V"], float) - tilt * q * (E @ np.array(cell["rho"], float))
            mass = abs(np.linalg.det(E)) / np.prod(rate)
            s = rng.exponential(1.0, (600000, len(rate))) / rate
            theta = s @ E
            lm, lf = t.evaluate(theta)
            hit = lf > L
            pts.append(theta[hit] / L)
            wts.append(np.exp(lm[hit] + s[hit] @ rate + q * L) * mass)
        P, w = np.concatenate(pts), np.concatenate(wts)
        w = w / w.sum()
        choose = rng.choice(len(w), 500, p=w)
        ax[0].plot(P[choose, 0], P[choose, 1], ".", ms=2.2, color=colour, label=rf"$\log T={L:.0f}$")
        ax[1].hist(P[:, 1] / P[:, 0], bins=np.linspace(-0.3, 1.3, 65), weights=w, histtype="step", color=colour,
                   density=True, lw=1.2, label=rf"$\log T={L:.0f}$")
    ax[0].plot([1, 1], [0, 1], color="crimson", lw=1.5, label="limit segment")
    ax[0].set_xlim(0.7, 2.0)
    ax[0].set_ylim(-0.35, 1.55)
    ax[0].set_xlabel(r"$\theta_1/\log T$")
    ax[0].set_ylabel(r"$\theta_2/\log T$")
    ax[0].legend(frameon=False, fontsize=7, loc="upper right")
    ax[1].plot([0, 0, 1, 1], [0, 1, 1, 0], color="crimson", lw=1.3, label="limit law")
    ax[1].set_xlabel(r"$\theta_2/\theta_1$")
    ax[1].set_ylabel("density")
    ax[1].set_ylim(0, 1.6)
    ax[1].legend(frameon=False, fontsize=7, ncol=2, loc="upper center")
    plt.tight_layout()
    out("fig05_concentration")


def fig_distance():
    t = Tail(V3.PLANAR4)
    Rs = np.arange(8.0, 73.0, 4.0)
    step, half = 0.1, 162.0
    axis = np.arange(-half, half, step) + step / 2
    I = {1.5: np.zeros(len(Rs)), 2.0: np.zeros(len(Rs))}
    for x0 in np.array_split(axis, 240):
        X, Y = np.meshgrid(x0, axis, indexing="ij")
        theta = np.column_stack([X.ravel(), Y.ravel()])
        d = V3.boundary_levels(t, theta)
        m = d <= Rs[-1]
        theta, d = theta[m], d[m]
        if not len(theta):
            continue
        lm, lf = t.evaluate(theta)
        for p in I:
            dens = np.exp(lm + p * lf)
            which = np.searchsorted(Rs, d)
            I[p] += np.cumsum(np.bincount(which, weights=dens, minlength=len(Rs))[:len(Rs)]) * step * step
    lead = results()["distance_laws"]["predicted_coefficient"]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
    low = np.polyfit(Rs[-6:], I[1.5][-6:] - lead * Rs[-6:] ** 2, 1)
    s = np.linspace(8, 72, 200)
    ax[0].plot(s, lead * s ** 2 + np.polyval(low, s), color="crimson", lw=1.1, label=r"$a R^2+$ linear term")
    ax[0].plot(Rs, I[1.5], "ko", ms=3.2, label=r"$\int_{\delta_\partial<R}\Vert\mathcal{R}-1/4\Vert^{3/2}dV$")
    ax[0].set_xlabel(r"$R$")
    ax[0].legend(frameon=False, fontsize=7.5)
    ax[1].semilogy(Rs, I[2.0], "ko", ms=3.2, label=r"$p=2$")
    ax[1].semilogy(s, I[2.0][-1] * np.exp((s - 72) / 3), color="crimson", lw=1.1, label=r"slope $M(2)=1/3$")
    ax[1].set_xlabel(r"$R$")
    ax[1].legend(frameon=False, fontsize=7.5)
    plt.tight_layout()
    out("fig06_distance_laws")


def fig_heights():
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))
    data = results()["height_bound_alphabets"]["data"]
    D = np.array([float(F(o[3])) for o in data])
    g = np.array([float(F(o[2]) - 1) for o in data])
    ax[0].loglog(D, g, "o", ms=2.5, color="#2171b5", alpha=0.6, label="alphabets over 2, 3, 5")
    s = np.logspace(np.log10(D.min()), np.log10(D.max()), 100)
    ax[0].loglog(s, 1 / (2 * s), color="crimson", lw=1.1, label=r"$1/(2\Delta)$")
    ax[0].set_title("rank two and three", fontsize=9)
    rng = __import__("random").Random(7)
    pts = []
    for H in (3, 5, 8, 13, 21):
        for _ in range(400):
            W = V3.random_points(rng, 2, rng.choice((4, 4, 5, 6)), 0, H)
            q = Config(W).exponents()[0]
            if q is not None:
                pts.append((float(V3.determinant_bound(W)), float(q - 1)))
    P = np.array(pts)
    ax[1].loglog(P[:, 0], P[:, 1], "o", ms=2.2, color="#238b45", alpha=0.5, label="random planar integer points")
    s = np.logspace(np.log10(max(P[:, 0].min(), 3)), np.log10(P[:, 0].max()), 100)
    ax[1].loglog(s, 1 / (2 * (s - 1)), color="crimson", lw=1.1, label=r"$1/(2(\Delta-1))$")
    ax[1].set_title("rank two", fontsize=9)
    for x in ax:
        x.set_xlabel(r"$\Delta$")
        x.legend(frameon=False, fontsize=7.5)
    ax[0].set_ylabel(r"$q_*-1$")
    plt.tight_layout()
    out("fig07_height_bound")


def fig_family():
    rows = results()["rank_family"]["rows"]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
    marks = {2: ("o", "#08519c"), 3: ("s", "#238b45"), 4: ("^", "#d94801"), 5: ("D", "#6a51a3")}
    for r, (mk, colour) in marks.items():
        sub = [o for o in rows if o["r"] == r]
        H = np.array([o["H"] for o in sub])
        N = np.array([o["N"] for o in sub], float)
        bound = np.array([float(F(o["bound_on_q"]) - 1) for o in sub])
        ax[0].loglog(H, bound, mk + "-", ms=3.5, lw=0.9, color=colour, label=rf"$r={r}$")
        ax[0].loglog(H, H.astype(float) ** -r / 2, ":", lw=0.8, color=colour)
        with_q = [o for o in sub if "q" in o]
        if with_q:
            ax[1].semilogx([o["H"] for o in with_q],
                           [float((F(o["q"]) - 1) * 2 * F(o["delta"])) for o in with_q], mk + "-", ms=3.5, lw=0.9,
                           color=colour, label=rf"$r={r}$")
    ax[0].set_xlabel(r"$H$")
    ax[0].set_ylabel(r"upper bound for $q_*-1$")
    ax[0].legend(frameon=False, fontsize=7.5)
    ax[1].axhline(1, color="crimson", lw=1)
    from matplotlib.ticker import NullFormatter
    for x in ax:
        x.set_xticks([2, 3, 5, 10, 20, 40])
        x.set_xticklabels(["2", "3", "5", "10", "20", "40"])
        x.xaxis.set_minor_formatter(NullFormatter())
    ax[1].set_xlabel(r"$H$")
    ax[1].set_ylabel(r"$2\Delta\,(q_*-1)$")
    ax[1].legend(frameon=False, fontsize=7.5)
    plt.tight_layout()
    out("fig08_rank_family")


def fig_separation():
    u = np.array([1.0, 0, 1])
    z = np.array([0.3, -0.2, 0.4])
    ts = np.linspace(0, 14, 281)
    theta = ts[:, None] * u + z
    fig, ax = plt.subplots(figsize=(4.8, 2.9))
    for quantity, label, style, colour in (("operator", r"$\Vert\mathcal{R}-1/4\Vert$", "-", "#08519c"),
                                           ("ricci", r"$\Vert\mathrm{Ric}-1/2\,g\Vert$", "--", "#238b45"),
                                           ("scalar", r"$|S-3/2|$", "-", "#cb181d")):
        _, lf = Tail(V3.BIPYRAMID, None, quantity).evaluate(theta)
        ax.semilogy(ts, np.exp(lf), style, color=colour, lw=1.3, label=label)
    ax.set_xlabel(r"$t$  (direction $u=(1,0,1)$)")
    ax.legend(frameon=False, fontsize=8)
    out("fig09_scalar_separation")


def fig_two_spheres():
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 5.4), sharex=True)
    for ax, quantity, label in zip(axes, ("operator", "scalar"), (r"$\rho$ (curvature operator)", r"$\rho_S$ (scalar)")):
        t = Tail(V3.BIPYRAMID, None, quantity)

        def forms(B, t=t):
            return t.forms(B)
        az, el, U = sphere_grid(720)
        rho, V = exponent_on(t, U, forms)
        val = np.where(np.isfinite(rho), rho, 0) / V
        im = ax.pcolormesh(az, el, val.reshape(len(el), len(az)), cmap="RdBu_r", vmin=-1, vmax=1, shading="auto",
                           rasterized=True)
        ax.plot(*lonlat((1, 0, 1)), "ko", ms=4)
        ax.set_title(label, fontsize=9)
        ax.set_ylabel("latitude")
    axes[1].set_xlabel("longitude")
    fig.colorbar(im, ax=axes, label=r"exponent divided by $V$", fraction=0.04)
    out("fig10_two_exponents")


def fig_alphabets():
    fig, ax = plt.subplots(figsize=(5.6, 2.8))
    sing = [o for o in json.load(open("alphabets_mics_i_v003.json")) if o["q"] and o["rank"] == 3]
    bins = np.linspace(1.0, 1.52, 53)
    ax.hist([[float(F(o["q"])) for o in sing if o["k"] == k] for k in (1, 2)], bins=bins, stacked=True,
            color=["#9ecae1", "#cb181d"], label=[r"$k=1$ (no logarithm)", r"$k=2$ (factor $\log T$)"])
    ax.set_yscale("log")
    ax.set_ylim(0.7, 400)
    ax.set_xlabel(r"$q_*$")
    ax.set_ylabel("number of alphabets")
    ax.legend(frameon=False, fontsize=8)
    out("fig11_alphabets")


if __name__ == "__main__":
    import sys
    todo = [fig_cone, fig_sphere, fig_profile, fig_sampling, fig_concentration, fig_distance, fig_heights,
            fig_family, fig_separation, fig_two_spheres, fig_alphabets]
    for f in todo:
        if len(sys.argv) > 1 and f.__name__ not in sys.argv[1:]:
            continue
        print(f.__name__, f(), flush=True)
