"""Check the pinned source anchors for both Sernau editions and sample the pilot bounds."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
from pathlib import Path
from urllib.request import urlopen


PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
RAW = f"https://raw.githubusercontent.com/lsernau/grh-lean/{PIN}/"
COMPACT = "grh-compact/src/"
READABLE = "grh/src/"
ANCHORS = {
    COMPACT + "Main.lean": {
        "theorem riemannHypothesis :": 4,
        "theorem riemannZeta_eq_zero_re :": 6,
        "theorem LFunction_ne_zero_of_half_lt_re :": 8,
        "theorem LFunction_eq_zero_re :": 10,
        "theorem LFunction_eq_zero_re_of_isPrimitive :": 12,
    },
    READABLE + "Main.lean": {
        "theorem riemannHypothesis :": 5,
        "theorem riemannZeta_eq_zero_re :": 8,
        "theorem LFunction_ne_zero_of_half_lt_re :": 13,
        "theorem LFunction_eq_zero_re :": 17,
        "theorem LFunction_eq_zero_re_of_isPrimitive :": 21,
    },
    COMPACT + "Statements.lean": {},
    READABLE + "Statements.lean": {},
    COMPACT + "New/Main.lean": {
        "lemma star_inequality": 121,
        "lemma eventually_primeError_le_rpow": 149,
        "let D' := {D with logX₁ := u": 159,
        "lemma New.grh": 174,
        "lemma New.zeta_zeros_on_line": 200,
    },
    COMPACT + "New/Data/DataExist.lean": {
        "lemma exists_data": 49,
    },
    COMPACT + "New/Endgame/OneSidedCriterion.lean": {
        "lemma entireL_ne_zero_of_primeError_le": 28,
        "lemma IsPolar.eventually_moment_le": 41,
        "lemma IsPolar.exists_window_sub_mul_le": 73,
        "let k := ⌈t ^ 2 / 9⌉₊": 80,
    },
    COMPACT + "New/Endgame/PrimeError.lean": {
        "lemma isPolar_primeError": 69,
    },
    COMPACT + "New/Endgame/ShortAndEnough.lean": {
        "lemma Data.remainder_eq": 86,
        "lemma Data.short_forms": 138,
        "lemma Data.enough_forms": 173,
    },
    COMPACT + "New/Endgame/LongForms.lean": {
        "lemma Data.integral_forms_long": 63,
        "lemma Data.exists_family_covolumeSq_le": 78,
    },
    COMPACT + "Lib/Analytic/Landau/PolarLandau.lean": {
        "def IsPolar": 34,
        "lemma laplace_pow": 47,
    },
    READABLE + "New/Reduction/OneSidedBound.lean": {
        "lemma eventually_abs_primeRemainder_exp_le": 95,
        "lemma eventually_primeRemainder_natCast_le": 125,
        "theorem eventually_primeRemainder_le_rpow": 200,
        "theorem grh": 239,
    },
    READABLE + "New/Reduction/Zeros/PrimeNumberTheorem.lean": {
        "theorem eventually_abs_primeRemainder_le": 217,
    },
    READABLE + "New/Reduction/ShortAndEnough.lean": {
        "theorem span_short_integralRamified_eq_top": 254,
        "theorem indexLe_normalizedPoincare": 373,
        "theorem enough_forms": 448,
    },
    READABLE + "New/Determinant/Twist/LongForms.lean": {
        "theorem integral_forms_long": 214,
        "    TwistedLattice.covolume_add_index_nonneg": 241,
    },
    READABLE + "New/Reduction/MainInequality.lean": {
        "theorem star_inequality": 87,
        "add_nonneg D.mainAmount_nonneg h_loss_pos.le": 137,
    },
    READABLE + "New/Reduction/Zeros/Criterion.lean": {
        "theorem New.LFunction_ne_zero_of_primeRemainder_le": 37,
        "exists_entireL_quadTwist_ne_zero": 55,
    },
    COMPACT + "New/Heights/OneDeterminant.lean": {
        "def IsSpread": 90,
        "lemma exists_few_translates": 97,
    },
    COMPACT + "New/Filling/FillingTheorem.lean": {
        "lemma Data.ramifiedColumns_fill_rows": 22,
    },
    COMPACT + "Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean": {
        "lemma zero_density_quadTwist": 147,
        "lemma exists_entireL_quadTwist_ne_zero": 193,
    },
}


def audit_source(archive, checks):
    path, ranges = checks
    if archive is not None:
        data = (archive / path).read_bytes()
    else:
        with urlopen(RAW + path, timeout=25) as response:
            data = response.read()
    content = data.decode("utf-8")
    lines = content.splitlines()
    located = {}
    for needle, line_number in ranges.items():
        assert needle in lines[line_number - 1], (path, needle, line_number)
        located[needle] = line_number
    return {
        "sha256": hashlib.sha256(data).hexdigest(),
        "lines": len(lines),
        "anchors": located,
    }, content


def run(archive):
    with ThreadPoolExecutor(max_workers=8) as pool:
        sources = dict(zip(
            ANCHORS, pool.map(lambda item: audit_source(archive, item), ANCHORS.items())
        ))
    assert sources[COMPACT + "Statements.lean"][1] == sources[READABLE + "Statements.lean"][1]
    moment_samples = []
    for radius in (3.001, 3.1, 3.5, 3.9):
        delta = math.log(radius / 3)
        t = max(9, math.ceil(99 / delta))
        k = (t * t + 8) // 9
        upper_logs = [
            8 * t - (k + 1) * delta,
            3 * t - t * t + (k + 1) * math.log(3),
            math.log(3) + 3 * t - k * delta,
        ]
        assert all(x < -math.log(3) for x in upper_logs)
        moment_samples.append({"radius": radius, "t": t, "k": k, "upper_logs": upper_logs})
    # For E'(v)=-e^(-v/4) sin(v) a zero and a point above e^(-t)
    # both lie in each sampled admissible window.
    for t in (9, 36, 1000):
        first_zero = math.ceil(t / math.pi) * math.pi
        first_peak = math.pi / 2 + math.ceil((t - math.pi / 2) / (2 * math.pi)) * 2 * math.pi
        assert t <= first_zero <= t * t and t <= first_peak <= t * t
        assert -first_peak / 4 > -t
    return {
        "pin": PIN,
        "source_files": {p: s[0] for p, s in sources.items()},
        "same_statements": True,
        "numerical_selector_samples": moment_samples,
        "damped_sine_counterexample_checked_at": [9, 36, 1000],
        "scope": "Pinned source anchors, statement byte equality and numerical sanity checks only",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Optional local checkout at the stated pin")
    parser.add_argument("--receipt", type=Path)
    options = parser.parse_args()
    receipt = json.dumps(run(options.archive), indent=2, ensure_ascii=False) + "\n"
    if options.receipt is not None:
        options.receipt.write_text(receipt, encoding="utf-8")
    else:
        print(receipt, end="")
