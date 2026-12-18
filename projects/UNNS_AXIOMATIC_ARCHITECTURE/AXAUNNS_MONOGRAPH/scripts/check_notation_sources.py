#!/usr/bin/env python3
"""For every notation entry of NOTATION.md, find the first frozen release whose REGISTER.md contains the symbol,
and compare with the release named in the Source column.  Writes stage3/NOTATION_SOURCE_CHECK.csv.
Reads the frozen registers only.  Usage: python3 scripts/check_notation_sources.py [--frozen PATH]"""
import argparse, csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(HERE)
# (label, regex, release named in NOTATION.md before Stage 3)
ENT = [
 ("nesting graph G_k, k>=2 (definition of the degree)", r"\\mathcal G_k", "v001"),
 ("composition H.F = apply F first", r"apply\s+\$?`?\$?F\$?`?\$?\s+first|H\\cdot F", "v005"),
 ("label N", r"\blabel\b", "v001"),
 ("multiplier formula (N+1)^k/N^(k-1), unnamed", r"\(N\+1\)\^\{?k\}?\}?\{?N\^\{?k-1", "v001"),
 ("r_N (symbol)", r"r_N\b", "v003"),
 ("r_N^(k) (general degree)", r"r\^\{\(k\)\}_N", "v004"),
 ("perp (symbol, degree 2)", r"\\perp\b", "v003"),
 ("x perp_k N (subscript k)", r"\\perp_k|\\perp_\{k\}", "v001"),
 ("rho_k(w) content", r"\\rho_k\(|\\rho\(w\)|\\rho_k\\bigl\(|\\rho\(", "v003"),
 ("A(w), Q(w) and rho_k=A Q^k", r"Q\(w\)|A\(w\)", "v003"),
 ("B(w)=prod(N+1)", r"B\(w\)|B\(c\)|B_0|\\prod\(N\+1\)", "v003"),
 ("h(n)", r"\bh\(\d|\bh\(A_0\)|h\(n\)|h\(\\prod", "v007"),
 ("M (multiplier monoid, degree 2)", r"\\mathsf M\b", "v003"),
 ("M_k multiplier monoid (degree k)", r"\\mathsf M_k", "v005"),
 ("C_k universal cancellative quotient", r"\\mathsf C_k", "v006"),
 ("Gamma_k(rho) fibre graph", r"\\Gamma_k", "v006"),
 ("U_k", r"\bU_k\b|U_k\^", "v008"),
 ("U_k^ab", r"U_k\^\{\\mathrm\{ab\}\}", "v008"),
 ("eta_k", r"\\eta_k", "v007"),
 ("G_k universal group", r"(?<!\\mathcal )G_k\b", "v007"),
 ("G_k^G", r"G_k\^\{\\mathrm\s*G\}|G_k\^\{\\mathrm\{G\}\}", "v008"),
 ("A_k(R)", r"\\mathcal A_k\(", "v010"),
 ("J_R", r"J_R\b|J_\{R\}", "v010"),
 ("B_k(R)", r"B_k\(R\)", "v010"),
 ("dyadic schedule a_j, N_j=2^{a_j}", r"N_j=2\^\{a_j\}|dyadic schedule", "v011"),
 ("s_m, A_m, Q_m", r"s_m\b|A_m\b|Q_m\b", "v011"),
 ("Theta_m", r"\\Theta_m", "v012"),
 ("neutral label", r"neutral", "v011"),
 ("S_N, M_N", r"S_N\b|M_N\b", "v012"),
 ("A_k mathsf (route monoid)", r"\\mathsf A_k", "v005"),
]
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen", default=next((q for q in (os.path.join(os.path.dirname(WS), "investigations"), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")) if os.path.isdir(q)), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")))
    ap.add_argument("--out", default=os.path.join(WS, "stage3", "NOTATION_SOURCE_CHECK.csv"))
    a = ap.parse_args()
    regs = {}
    for v in range(1, 13):
        p = os.path.join(a.frozen, "AXA_I_v%03d" % v, "REGISTER.md")
        regs[v] = open(p, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
    rows = []
    for label, pat, claimed in ENT:
        rx = re.compile(pat)
        first = None
        for v in range(1, 13):
            for i, l in enumerate(regs[v]):
                if rx.search(l):
                    first = (v, i + 1, re.sub(r"\s+", " ", l.strip())[:110]); break
            if first: break
        f = ("v%03d" % first[0]) if first else "not found"
        cl = claimed
        status = "agrees" if f == cl else "differs"
        rows.append([label, cl, f, first[1] if first else "", first[2] if first else "", status])
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["symbol", "release_named_before_stage3", "first_release_with_symbol_in_register", "line", "line_excerpt", "comparison"])
        w.writerows(rows)
    for r in rows: print(r[0], r[1], r[2], r[5])
if __name__ == "__main__": main()
