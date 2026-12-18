"""Common style and helpers for the figures of the monograph (UNNS Research Collective).

Every figure is drawn in inches on a canvas of width W (the text width), in serif typography with
mathematical labels, on a transparent-compatible white background, and saved as a vector PDF.
Legend of the book: solid arrow = demonstrated map or step; dashed arrow = conceptual or conditional relation;
double-headed or plain line = adjacency only.
"""
import os
import matplotlib
import matplotlib.text
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Polygon, Ellipse
import numpy as np
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(os.path.dirname(HERE), "pdf")
W = 6.3
MINPT = 8.4          # minimum size (pt) of ordinary text in the assets; the assets are typeset at 98.8 percent
BOXES = []
LAYOUT = {}

plt.rcParams.update({
    "font.family": "cmr10",
    "font.serif": ["cmr10", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True,
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
    "font.size": 8.5,
    "axes.linewidth": 0.7,
    "lines.linewidth": 1.1,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 100,
    "savefig.dpi": 300,
    "text.usetex": False,
})

C = dict(blue="#0072B2", verm="#D55E00", green="#009E73", orange="#E69F00", purple="#CC79A7",
         sky="#56B4E9", ink="#1b1b1b", grey="#4d4d4d", light="#eaf1f7", pale="#f6f6f6", yellow="#F0E442",
         paleblue="#dcebf6", paleverm="#f8e1d3", palegreen="#d8f0e6", paleorange="#fbecc9", palepurple="#f2dcea")


def newfig(h, w=W):
    return plt.figure(figsize=(w, h))


def canvas(fig, rect=(0, 0, 1, 1), xlim=None, ylim=None):
    """Axes in inch coordinates covering `rect` (fractions of the figure)."""
    w, h = fig.get_size_inches()
    ax = fig.add_axes(rect)
    ax.set_xlim(*(xlim or (0, w * rect[2])))
    ax.set_ylim(*(ylim or (0, h * rect[3])))
    ax.axis("off")
    return ax


import re as _re

def fx(s):
    s = _re.sub(r'\\(mathbb|mathcal|mathsf|mathrm|mathbf) ([A-Za-z])', r'\\\1{\2}', s)
    s = _re.sub(r'\\(ge|le)(?![a-z])', r'\\\1q', s)
    s = s.replace('\\tfrac', '\\frac').replace('\\dfrac', '\\frac')
    s = _re.sub(r'\\(bigl|bigr|Bigl|Bigr|left|right)(?![a-z])', '', s)
    s = _re.sub(r'\\pmod\{([^}]*)\}', r'(\\mathrm{mod}\\ \1)', s)
    s = _re.sub(r'\\operatorname\{([^}]*)\}', r'\\mathrm{\1}', s)
    s = s.replace('\\bmod', '\\ \\mathrm{mod}\\ ')
    s = s.replace('\\lcm', '\\mathrm{lcm}').replace('\\iff', '\\Leftrightarrow')
    return s


def T(ax, x, y, s, size=8.5, ha="center", va="center", color=None, weight=None, style=None, **kw):
    return ax.text(x, y, fx(s), fontsize=size, ha=ha, va=va, color=color or C["ink"], fontweight=weight, fontstyle=style, **kw)


def box(ax, x, y, w, h, s="", fc=None, ec=None, lw=0.9, size=8.5, ls="-", rounding=0.05, color=None, **kw):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=%g" % rounding,
                       fc=fc or "white", ec=ec or C["ink"], lw=lw, ls=ls, zorder=2)
    ax.add_patch(p)
    if s:
        t = T(ax, x, y, s, size=size, color=color, zorder=3, **kw)
        BOXES.append((ax, p, t))
    return p


def arrow(ax, p, q, kind="solid", color=None, lw=1.0, rad=0.0, label=None, lpos=0.5, loff=(0, 0.1), lsize=7.5,
          head=7, shrinkA=0, shrinkB=0, lcolor=None, zorder=1):
    ls = {"solid": "-", "dashed": (0, (4, 2.5)), "dotted": (0, (1, 2))}.get(kind, "-")
    style = "-|>" if kind != "line" else "-"
    if kind == "double":
        style = "<|-|>"
        ls = "-"
    a = FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=head, lw=lw, color=color or C["ink"], ls=ls,
                        connectionstyle="arc3,rad=%g" % rad, shrinkA=shrinkA, shrinkB=shrinkB, zorder=zorder)
    ax.add_patch(a)
    if label:
        mx = p[0] + (q[0] - p[0]) * lpos + loff[0]
        my = p[1] + (q[1] - p[1]) * lpos + loff[1]
        T(ax, mx, my, label, size=lsize, color=lcolor or color or C["ink"], zorder=4)
    return a


def node(ax, x, y, s="", r=0.16, fc=None, ec=None, size=7.5, lw=0.9, color=None, zorder=3):
    c = Circle((x, y), r, fc=fc or "white", ec=ec or C["ink"], lw=lw, zorder=zorder)
    ax.add_patch(c)
    if s:
        t = T(ax, x, y, s, size=size, color=color, zorder=zorder + 1)
        BOXES.append((ax, c, t))


def hline(ax, x0, x1, y, **kw):
    ax.plot([x0, x1], [y, y], **kw)


def _fit_boxes(fig, rend):
    """Wrap and grow boxes whose text does not fit (text size is never reduced)."""
    ax_list = set(id(a) for a in fig.axes)
    for ax, p, t in list(BOXES):
        if id(ax) not in ax_list: continue
        inv = ax.transData.inverted()
        def ext():
            bb = t.get_window_extent(rend); (x0, y0), (x1, y1) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)]); return x1 - x0, y1 - y0
        if isinstance(p, Circle):
            w, h = ext(); need = (w * w + h * h) ** 0.5 / 2 + 0.03
            if need > p.get_radius(): p.set_radius(need)
            continue
        bw, bh = p.get_width(), p.get_height()
        w, h = ext()
        if w > bw - 0.06:
            txt = t.get_text()
            if "\n" not in txt or True:
                toks = []; cur = ""; inm = False
                for ch in txt.replace("\n", " "):
                    if ch == "$": inm = not inm
                    if ch == " " and not inm: toks.append(cur); cur = ""
                    else: cur += ch
                toks.append(cur)
                toks = [k for k in toks if k]
                best = None
                for target in range(len(toks), 0, -1):
                    pass
                lines = []; line = ""
                maxw = bw - 0.08
                for k in toks:
                    cand = (line + " " + k).strip()
                    t.set_text(cand); cw, _ = ext()
                    if cw <= maxw or not line: line = cand
                    else: lines.append(line); line = k
                lines.append(line)
                t.set_text("\n".join(lines))
        w, h = ext()
        x, y = p.get_x(), p.get_y()
        nw, nh = max(bw, w + 0.08), max(bh, h + 0.07)
        if nw != bw or nh != bh:
            p.set_x(x - (nw - bw) / 2); p.set_y(y - (nh - bh) / 2); p.set_width(nw); p.set_height(nh)


def _layout_report(fig, rend, name):
    texts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_text().strip() and t.get_visible() and t.get_figure() is not None and '\\mathdefault' not in t.get_text()]
    ext = [(t, t.get_window_extent(rend)) for t in texts]
    owner = {}
    for ax, p, t in BOXES: owner[id(t)] = p
    issues = []
    for i in range(len(ext)):
        ti, bi = ext[i]
        for j in range(i + 1, len(ext)):
            tj, bj = ext[j]
            ox = min(bi.x1, bj.x1) - max(bi.x0, bj.x0); oy = min(bi.y1, bj.y1) - max(bi.y0, bj.y0)
            if ox > 1.5 and oy > 1.5: issues.append("text-text: %r | %r" % (ti.get_text()[:28], tj.get_text()[:28]))
    for ax in fig.axes:
        for p in ax.patches:
            if isinstance(p, FancyArrowPatch): continue
            bb = p.get_window_extent(rend)
            for t, b in ext:
                if owner.get(id(t)) is p: continue
                inter_x = min(bb.x1, b.x1) - max(bb.x0, b.x0); inter_y = min(bb.y1, b.y1) - max(bb.y0, b.y0)
                if inter_x > 1.5 and inter_y > 1.5:
                    inside = b.x0 >= bb.x0 - 0.5 and b.x1 <= bb.x1 + 0.5 and b.y0 >= bb.y0 - 0.5 and b.y1 <= bb.y1 + 0.5
                    if not inside and not (bb.x0 >= b.x0 - 0.5 and bb.x1 <= b.x1 + 0.5 and bb.y0 >= b.y0 - 0.5 and bb.y1 <= b.y1 + 0.5):
                        issues.append("text-edge: %r" % t.get_text()[:28])
    pats = [p for ax in fig.axes for p in ax.patches if not isinstance(p, FancyArrowPatch)]
    pbb = [(p, p.get_window_extent(rend)) for p in pats]
    for i in range(len(pbb)):
        for j in range(i + 1, len(pbb)):
            (pi, a), (pj, b) = pbb[i], pbb[j]
            ox = min(a.x1, b.x1) - max(a.x0, b.x0); oy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 3 and oy > 3:
                ai = a.contains(b.x0, b.y0) and a.contains(b.x1, b.y1); bi = b.contains(a.x0, a.y0) and b.contains(a.x1, a.y1)
                if not ai and not bi: issues.append("shape-shape overlap at (%d,%d)" % (a.x0, a.y0))
    sizes = [t.get_fontsize() for t in texts]
    LAYOUT[name] = dict(min_pt=round(min(sizes), 2) if sizes else None, n_text=len(texts), issues=issues)


def save(fig, name):
    os.makedirs(PDF, exist_ok=True)
    rend = fig.canvas.get_renderer()
    for t in fig.findobj(matplotlib.text.Text):
        if t.get_text().strip(): t.set_fontsize(max(t.get_fontsize(), MINPT))
    _fit_boxes(fig, rend)
    fig.canvas.draw()
    _layout_report(fig, rend, name)
    for ax in fig.axes:
        for art in ax.get_children():
            try: art.set_clip_on(False)
            except Exception: pass
    fig.savefig(os.path.join(PDF, name + ".pdf"), facecolor="white", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    del BOXES[:]


def plotfig(h, rect=(0.11, 0.17, 0.86, 0.76), w=W):
    fig = newfig(h, w)
    ax = fig.add_axes(rect)
    ax.tick_params(labelsize=7.5, width=0.6, length=3)
    ax.grid(True, lw=0.3, color="#d0d0d0")
    ax.set_axisbelow(True)
    return fig, ax


# ---------------------------------------------------------------- registry of figures
REGISTRY = []


NUMERIC = {95, 96, 100, 103, 104, 105, 108, 109, 110, 114, 125, 126}


def fig(index, slug, title, chap, anchor, ref, caption, source, h=2.6):
    """Register a figure.  `anchor` is the label after whose environment (or section opening) the figure is placed;
    `ref` is the sentence that introduces it; `caption` is the LaTeX caption body; `source` names the defining result
    and the data used."""
    def deco(f):
        import inspect
        kind = ("numerical visualization" if index in NUMERIC else "exact arithmetic illustration" if "assert" in inspect.getsource(f) else "theorem-based conceptual diagram")
        REGISTRY.append(dict(index=index, slug=slug, title=title, chap=chap, anchor=anchor, ref=ref,
                             caption=caption, source=source, h=h, func=f, kind=kind))
        return f
    return deco


def run(entry):
    f = entry["func"]
    figobj = newfig(entry["h"])
    name = "fig%03d_%s" % (entry["index"], entry["slug"])
    try:
        f(figobj)
        save(figobj, name)
    except Exception:
        plt.close("all")
        q = os.path.join(PDF, name + ".pdf")
        if os.path.exists(q): os.remove(q)
        raise
    return name


import textwrap as _tw

def wrap(s, n):
    """wrap plain text at n characters (math segments are not split mid-formula when written without spaces)"""
    return "\n".join(_tw.wrap(s, n))


def axes(fig, rect, **kw):
    ax = fig.add_axes(rect, **kw)
    ax.tick_params(labelsize=7.5, width=0.6, length=3)
    ax.grid(True, lw=0.3, color="#d0d0d0")
    ax.set_axisbelow(True)
    return ax
