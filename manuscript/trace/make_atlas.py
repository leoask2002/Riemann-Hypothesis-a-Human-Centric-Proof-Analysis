"""Typeset the 58-row register as an eight-sheet linked source atlas.

Run python make_atlas.py [path/to/register.json] [path/to/atlas.tex].
No dependencies outside the Python standard library are required.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
default = here / "register.json"
if not default.exists():
    default = here / "../v2/methods/register.json"
source = Path(sys.argv[1]) if len(sys.argv) > 1 else default
output = Path(sys.argv[2]) if len(sys.argv) > 2 else here / "atlas.tex"
rows = json.loads(source.read_text(encoding="utf-8"))

# Editorial abstracts identify the boundary of the comparison. The underlying
# record retains the longer prose, distinguishing a paper's work from our use.
gloss = {
    "A01": "Signed excursions can contradict a uniform upper bound. The arithmetic supply of intervals is separate.",
    "A02": "The loss must fit both the gap to the alleged zero and the construction's admissible range.",
    "A03": "The choice of smoothing weight determines the rational multiplier in the Mellin transform.",
    "A04": "Subtracting a main term removes a pole only with the correct coefficient for the chosen sum.",
    "A05": "Logarithmic differentiation reads off multiplicity. The smoothing multiplier then rescales the residue.",
    "A06": "At a common interior zero the orders add with positive weights before the common multiplier acts.",
    "A07": "The finite-field examples leave the fixed character identity in the number field to be proved.",
    "A08": "Logarithmic coordinates turn high derivatives into moments. The physical interval still has to be located.",
    "A09": "A gamma kernel places the peak. The two tails require estimates for the actual prime sum.",
    "A10": "The two exterior ranges have different costs. Both must fit the growth allowance for this kernel.",
    "A11": "A one-sided bound leaves large negative excursions possible. The test must preserve the relevant sign.",
    "A12": "A nearest pole dominates high derivatives only at admissible centers away from ties.",
    "A13": "After removal of a single pole, a larger circle gives a smaller exponential rate for the coefficients.",
    "A14": "The real residue's sign and the disk isolating a nonreal singularity require separate checks.",
    "A15": "A subsequence of lower bounds is useful only where the upper bound applies at the same order.",
    "A16": "The Euler product controls the open half-plane. Boundary nonvanishing needs an additional argument.",
    "A17": "In the open strip the omitted Euler factors have no zeros. This reasoning stops at real part zero.",
    "A18": "The functional equation pairs the character at a zero with its dual at the reflected point.",
    "A19": "The parity determines the gamma factor. Its finiteness and nonvanishing are domain-specific.",
    "A20": "The pole at one and the trivial zeros must be accounted for when removing completion factors.",
    "A21": "Reck uses a hypothesis. The Goldbach converse uses a zero condition and a bound. Equal classes remove an alternative.",
    "G01": "We specialize to four restrictions. The moving dyadic and quadratic conditions need separate checks.",
    "G02": "The primes must meet local conditions simultaneously and fall in the required analytic range.",
    "G03": "Short-interval counting requires uniformity as the field parameters vary.",
    "G04": "Packet and base-change results have hypotheses on the inner form and on the exceptional local data.",
    "G05": "At places dividing the coefficient prime, the precise compatibility statement depends on the weight.",
    "G06": "Variation in weight supplies a model for the passage to a limit. The odd-rank seed has its own conditions.",
    "G07": "Excluded. The step passes RowT twice. Neither citation demonstrates the action performed here.",
    "G08": "Duality relates local and global data. Uniform control of the negative twist remains open.",
    "G09": "The rank bound allows the full class number to grow along the tower.",
    "G10": "Separating the parity components after inverting two leaves an integral problem at two.",
    "G11": "A nonzero integer difference cannot carry a positive divisor larger than its absolute value.",
    "G12": "A finite exceptional set is useful only with a budget small enough to leave an interval of the required width.",
    "G13": "Local divisibility must be charged to one integer. Its relation to the cohomology length still needs proof.",
    "G14": "We sum the special-value identities over a range. The noncritical cohomology estimate remains open.",
    "G15": "Rescaling works only if all rank and conductor restrictions survive the same change of scale.",
    "G16": "Both cover midpoints. Added W: Alon and Shapira exclude every bounded weighted mean at the required density. The host is separate.",
    "G17": "One field must work for both estimates at the same point. The field may change from point to point.",
    "G18": "Completing at a specified place supplies the local field on which to perform harmonic analysis.",
    "G19": "A single comparison of periods does not guarantee compatibility along a chain of lifts.",
    "G20": "Both choices map to a common representation. The archimedean approximation needs a further argument.",
    "G21": "Preservation of a test depends on the actual kernel and allowed domain of representatives.",
    "G22": "The scalar is well defined only after controlling the kernels and recovering representatives.",
    "G23": "A special-value identity needs the correct measures, change of model and boundary multiplier.",
    "G24": "Continuing a family still leaves the identification of the particular coefficient used downstream.",
    "G25": "A finite test can distinguish forms without controlling the volume of the corresponding lattice.",
    "G26": "The shifted model and the dimension dependence of the height bound need to be specified.",
    "G27": "Counting sections requires an integral comparison map. Uniform supply on the moving grid is separate.",
    "G29": "Congruent rows force a divisor. The precise depth gained in repeated lifts needs an independent estimate.",
    "G30": "The slope method charges local and archimedean norms. The operator cost depends on the chosen family.",
    "G31": "Both examples trade multiplicity for cost in one determinant tradition. Neither builds the theta chain.",
    "G32": "Identifying the main term leaves a signed excess whose upper bound needs its own proof.",
    "G33": "Exceptional primes require separate treatment. The factor of two depends on the chosen normalization.",
    "G34": "A subgroup average retains the full annihilator. Additional surviving terms must be bounded.",
    "G35": "Accounting for losses has precedents. The numerical loss follows from the inequalities in this argument.",
    "G49": "Coherent realizations at all places give a model for assembling the data. The periods here differ.",
    "G50": "Each lift has a permitted rank range and parity. The full schedule must satisfy these at every step.",
    "G51": "Transfer compares local factors. A uniform arithmetic estimate on the resulting family requires more.",
}
headings = [
    ("Windows and families", "Which observable stays fixed while the auxiliary field changes?"),
    ("Moments and poles", "How does a one-sided bound exclude a singularity?"),
    ("The five conclusions", "Which zeros survive changes of conductor, duality and completion?"),
    ("Arithmetic data", "Which local conditions must a global object realize at once?"),
    ("The cost at each prime", "Which integer, group or tower controls the relevant valuation?"),
    ("Matching and transfer", "When do two local calculations describe the same global data?"),
    ("Height and multiplicity", "How much divisibility survives after the global cost is charged?"),
    ("Assembly and normalization", "Which errors can survive averaging and the final change of scale?"),
]
assert len(rows) == 58 and list(gloss) == [r["id"] for r in rows]
assert [sum(r["frozen"] == k for r in rows) for k in ("2+", "1", "0")] == [34, 14, 10]
assert [sum(r["status"] == k for r in rows) for k in ("derived", "open", "scope")] == [52, 5, 1]

def tex(s):
    table = {"&": r"\&", "§": r"\S{}", "ξ": r"\(\xi\)", "χ": r"\(\chi\)", "ζ": r"\(\zeta\)",
             "ψ": r"\(\psi\)", "ℓ": r"\(\ell\)", "ε": r"\(\varepsilon\)", "⇒": r"\(\Rightarrow\)",
             "’": "'", "–": "--", "ₙ": r"\({}_n\)", "_": r"\_", "#": r"\#", "%": r"\%"}
    return "".join(table.get(ch, ch) for ch in s)

def link(u, label):
    assert u.startswith("https://") or u.startswith("http://")
    assert not set(u).intersection("{}\\\n")
    return r"\href{" + u.replace("%",r"\%").replace("#",r"\#").replace("&",r"\&").replace("~",r"\string~") + "}{" + label + "}"

def brief(locator, date):
    if locator.startswith("Michel–Venkatesh, amplification"): return "Michel–Venkatesh, §§5.2.3–5.2.4, pp. 98–99"
    s = re.sub(r" \(" + re.escape(date[:4]) + r"(?: preprint)?\)", "", locator)
    # Remove a few repeated title fragments, preserving every numbered locator.
    for a, b in [("Theorems ", "Thms. "), ("Theorem ", "Thm. "), ("Propositions ", "Props. "),
                 ("Proposition ", "Prop. "), ("Corollary ", "Cor. "), ("Definitions ", "Defs. "),
                 ("introduction", "intro."), ("especially ", ""), ("A refinement for rational functions of Pólya’s method to construct Voronoi diagrams", "Pólya’s method for rational functions"),
                 ("first proof of the prime number theorem", "first proof"),
                 ("Weighted approximations by Gamma and Post–Widder operators", "Gamma and Post–Widder operators"),
                 ("L-functions and Tamagawa numbers of motives, §5, Definition 5.5 and subsequent Tamagawa number construction", "Tamagawa numbers of motives, §5, Def. 5.5 and following construction"),
                 ("main theorem, main vanishing theorem", "main vanishing theorem"),
                 ("Tate's thesis, local theory, Chapter II, Local Theory", "Tate's thesis, Ch. II, Local Theory"),
                 ("main classification theorems, ", ""), ("main theorem, Thm.", "Thm."),
                 ("original construction, ", ""),
                 ("Mellin transforms and asymptotics, intro., (1), and harmonic-sum factorization", "intro., (1), harmonic-sum factorization"),
                 ("Gamma and Post–Widder operators, §1, definition of the Post–Widder operator", "§1, definition of the Post–Widder operator"),
                 ("Measure-theoretic aspects of oscillations of error terms", "Oscillations of error terms"),
                 ("Analytic Combinatorics, Chapter IV, meromorphic asymptotics", "Analytic Combinatorics, Ch. IV"),
                 ("Primes in arithmetic progressions, translation, nonprincipal values at 1 and final progression argument", "translation, nonprincipal values at 1 and final progression argument"),
                 ("Artin’s conjecture, Turing’s method and the Riemann hypothesis, §1.3", "Artin’s conjecture, §1.3"),
                 ("BLGGT,", "Barnet-Lamb, Gee, Geraghty and Taylor,"),
                 ("Iwasawa modules attached to congruences of cusp forms", "Iwasawa modules"),
                 ("determinant argument on short arcs, §2", "short arcs, §2"),
                 ("(2021 version), On the slopes of the lattice of sections of Hermitian line bundles", "2021 version, slopes of lattices of sections"),
                 ("An explicit bound for the least prime ideal", "Least prime ideal")]:
        s = s.replace(a,b)
    return s

def location(r, side, ident):
    url = r[side + "_source"]
    line = url.rsplit("#L", 1)[1]
    assert line.isdecimal()
    return link(url, tex(r[ident]) + r"\,(L" + line + ")")

grades = {(r['id'],int(r['slot'])):r['grade'] for r in json.loads((here/'passages.json').read_text(encoding='utf8'))}

def entry(r):
    k=r["id"]
    status = {"derived":"derived", "open":r"\textbf{open}", "scope":r"\textbf{input only}"}[r["status"]]
    old = {"0":"components", "1":"one use", "2+":"two or more uses"}[r["frozen"]]
    pairs=r["comparisons"]
    assert len(pairs) == 2 and len({c["url"] for c in pairs}) == 2
    lines = [
        r"\vbox{\hsize=\linewidth\raggedright\parindent=0pt\parskip=0pt",
        r"\noindent\hypertarget{atlas-" + k + r"}{}\phantomsection\label{atlas:" + k + r"}"
        + r"{\fontsize{10}{11.6}\selectfont\textbf{\textcolor{atink}{"+k+r"}\enspace "+tex(r["name"] if k!="G07" else "Forward a representation input (original label withdrawn)")+r"}\par}",
        r"{\fontsize{9.7}{10.5}\selectfont\color{atink}Lean " + location(r, "producer", "prerequisite")
        + r"\,\(\to\)\,"+ location(r, "consumer", "consumer") + r"\hfill V1\enspace " + old
        + r"\qquad Local step\enspace " + status + r"\par}",
    ]
    for c in pairs:
        assert int(c["date"][:4]) < 2026
        time = c["date"][:4]
        if c.get("date_basis","").startswith("year in frozen bibliography"):
            time += "*"
        lines.append(r"\noindent\hangindent=31pt\hangafter=1\makebox[31pt][l]{"+link(c["date_evidence_url"],time)
                     +r"}\textbf{"+grades[k,c['slot']]+r"}\enspace "+link(c["url"],tex(brief(c["locator"], c["date"])))+r"\par")
    lines.append(r"{\itshape "+tex(gloss[k])+r"\par}}")
    return "\n".join(lines)

result = [r"""% Generated by make_atlas.py from methods/register.json. No external TeX inputs.
\clearpage
\begingroup
\definecolor{atink}{RGB}{24,66,90}
\definecolor{atrule}{RGB}{168,189,200}
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{1em}
\section{Source atlas for the 58 historical records}\label{app:atlas}
\fontsize{9.7}{11.25}\selectfont
These are the frozen pairs. The withdrawn entry records a supplied input and its original topic only.
W denotes a whole use, C a constituent, T a trade-off and U an unsupported transfer. V1 is the old count.
Select a graph ID for its source line, a year for its dating evidence or an author for the cited passage.
An asterisk marks a year taken from the frozen bibliography. The two uses can share a lineage.\par
\vskip7pt"""]
for page,(title,question) in enumerate(headings,1):
    group=[r for r in rows if int(r["chapter"][:2])==page]
    if page!=1:
        result.append(r"\clearpage")
    result.append(r"{\color{atink}\bfseries\fontsize{12}{14}\selectfont " + tex(title)
                  +r"\hfill{\fontsize{9.7}{11}\selectfont ATLAS\enspace 0" + str(page)+r"\,/\,08}\par}")
    result.append(r"\vskip2pt{\itshape "+tex(question)+r"\par}\vskip4pt{\color{atink}\hrule height 0.65pt}\vskip5pt")
    for n,r in enumerate(group):
        if n:
            result.append(r"\vskip1pt plus 1fill\relax{\color{atrule}\hrule height 0.32pt}\vskip3pt plus 1fill\relax")
        result.append(entry(r))
    if page!=1:
        result.append(r"""\vskip4pt plus 1fill\relax{\color{atink}\hrule height 0.55pt}\vskip4pt
{\fontsize{9.7}{10.5}\selectfont W whole use, C constituent, T trade-off, U unsupported here. V1 gives the earlier whole-use count.
An asterisk marks a year from the frozen bibliography. Select a year, passage or declaration ID to inspect the evidence.\par}""")
result.append("\\clearpage\n\\endgroup\n")
output.write_text("\n".join(result), encoding="utf8")
print("Wrote 58 method profiles in eight groups with 116 passage and 116 dating links.")
