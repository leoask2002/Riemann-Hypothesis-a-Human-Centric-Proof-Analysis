"""Deterministic, path-based field tags for the Alpöge project and Mathlib.

classify(path) returns labels and weights. classify_detail(path) also returns the
canonical module, rule and its evidence. A topic tag describes the module's
source context. It is not a classification of every theorem proved in the file.
See fields.md for the corpus, methodology and CLI examples.
"""

import argparse
import csv
import sys
from dataclasses import dataclass
from functools import lru_cache


UNKNOWN = "Unclassified"
ENGINEERING = "Proof engineering"
AN = "Analytic number theory"
NT = "Number theory (general)"
ALGNT = "Algebraic number theory"
AUT = "Modular and automorphic forms"
ARITH = "Arithmetic geometry"
GEOM = "Algebraic geometry"
REP = "Representation theory"
GROUP = "Group theory"
LIE = "Lie and topological groups"
HOM = "Homological algebra and cohomology"
RINGS = "Rings and commutative algebra"
FIELD = "Field theory and polynomials"
ALGEBRA = "Algebra (general)"
LINEAR = "Linear and multilinear algebra"
ANALYSIS = "Analysis (general)"
COMPLEX = "Complex analysis"
MEASURE = "Measure theory and integration"
TOPO = "Topology"
DIFF = "Differential and spectral geometry"
COMB = "Combinatorics"
LOGIC = "Logic and foundations"
CATEGORY = "Category theory"
ORDER = "Order theory"
PROB = "Probability"

# These are search handles into MSC2020, not official codes assigned to files.
MSC = {
    AN: "11L/11M/11N", NT: "11", ALGNT: "11R/11S", AUT: "11F", ARITH: "11G/14G",
    GEOM: "14", REP: "20C/22E/11F70", GROUP: "20", LIE: "22", HOM: "18G/20J",
    RINGS: "13/16", FIELD: "12", LINEAR: "15", ANALYSIS: "26/42/46/47",
    COMPLEX: "30/32", MEASURE: "28", TOPO: "54/55", DIFF: "53/58J",
    COMB: "05", LOGIC: "03", CATEGORY: "18", ORDER: "06", PROB: "60",
    ALGEBRA: "08/12/13/15/16/20", UNKNOWN: "", ENGINEERING: "",
}

ROOTS = frozenset(
    "BuildAid CompanionTheory Development Formalism GroundTheory Lemmata "
    "PositivityTheory ReciprocityTheory Supplements Mathlib".split()
)


def label_table(rows):
    """Keep one documented decision per component and reject conflicting rules."""
    result = {}
    for fields, names in rows:
        for name in names.split():
            if name in result:
                raise ValueError(f"Duplicate field rule for {name}")
            result[name] = fields
    return result


# Match complete path components only. The nearest recognized component wins.
PROJECT = label_table([
    ((AN,), "LFunctionBounds LandauZeroFreeBounds ZeroFreeRegion ZetaNonvanishing "
     "ZetaNonvanishingChebyshevWeights ZetaNonvanishingGeneralWeights ZetaRealNonvanish "
     "GammaFactorNonvanishing DirichletDensity DedekindLFunctions GL3MeanSquares"),
    ((AN, ALGNT), "Chebotarev AnalyticClassNumber"),
    ((ALGNT,), "LocalFields GlobalFields IdeleRoots AdelicGluing AdeleApproximation "
     "ArtinHasse CyclotomicNorms TameInertiaTowers GaloisValuations ClassFieldTheory "
     "NeutralLocalFields PrimeAboveExistence CyclotomicCharacters CyclotomicDiscriminants "
     "KummerTheory KummerExtensions CMTypeGalois IdeleLatticeFacts CyclotomicBounds "
     "PrimeDiscriminants ConductorsKronecker TeichmullerLogarithm QuadraticCharacters"),
    ((ARITH, ALGNT), "PAdicHodge IwasawaModules BlochKatoExtensions CrystallinePeriods "
     "WachModuleLifts WachLatticeTwists WeaklyAdmissibleFiltrations"),
    ((ARITH, GEOM), "ArithmeticGeometry AbelianVarietyTheory AbelianVarieties "
     "AutomorphicVarieties EtaleCohomology WeilConjectures EllipticTorsion "
     "SemistableReduction ComplexMultiplication"),
    ((ARITH, HOM), "SelmerPairing EtaleDuality EtaleTrace TateTwists"),
    ((ARITH, AUT), "ModularCurves HeightsAndTheta"), ((ARITH,), "WeilBound Heights"),
    ((ALGNT, ARITH), "FunctionField"), ((ALGNT, HOM), "GaloisCohomology"),
    ((AUT, ALGNT), "AutomorphicArithmetic"),
    ((AUT, REP), "AutomorphicTheory AutomorphicForms AutomorphicSpectrum ThetaLifts "
     "ThetaCorrespondence ThetaLiftIndependence WhittakerHecke HeckeVectors "
     "CuspidalAdmissibility JacquetSubsetSums SatakeDualWeyl MirabolicMackeyTheory "
     "HeckeStandardModules AdelicUnitaryGroups FormalDegreeBessel"),
    ((REP, LIE), "HarishChandraModules HarishChandraMultiplicity DiscreteSeries "
     "KFiniteVectors KFiniteAnalyticVectors RealGroups ReductiveGroups"),
    ((REP,), "Representations WeilRepresentations RepresentationTheoryGL "
     "GeneralUnitaryRepresentations GaloisIrreducibility RepresentationRank"),
    ((GROUP,), "PowerSubgroups BurnsideSurjectivity"),
    ((GROUP, LIE), "DiscreteGroups"), ((LIE,), "LieGroupReduction"),
    ((HOM, GROUP), "GroupCohomology ProfiniteCohomology TateCohomology"),
    ((GEOM, HOM), "SchemeCohomology EtaleSheaves CohomologicalPurity"),
    ((GEOM,), "ResolutionOfSingularities EmbeddedResolution ToricVarieties"),
    ((GEOM, ARITH), "HarderNarasimhan LatticeSlopes"), ((ALGNT, LINEAR), "GeometryOfNumbers "
     "SuccessiveMinima HermitianLattices DualLattices LatticeLocalGlobal"),
    ((RINGS,), "CommutativeAlgebra LocalRingCardinality AdicCompleteness "
     "AdicCompletionExports KrullDimension LyingOver DiscreteValuationQuotients "
     "DistinguishedUnitIdeals"),
    ((RINGS, FIELD), "Brauer FormalGroupLog FormalGroupWitt"),
    ((LINEAR,), "SmithDeterminants ScalarExtension SimultaneousEigenvectors "
     "SimultaneousEigenspaces HermitianSesquilinear DetNormLeProdRows "
     "DetMonotoneStarMulSelf PosDefOfRealQuadratic"),
    ((DIFF, ANALYSIS), "SpectralGeometry"),
    ((COMPLEX, GEOM), "KaehlerVanishing HermitianCurvature"),
    ((COMPLEX, ANALYSIS), "L2DbarEstimates"),
    ((MEASURE,), "MultivariateIntegrals DoubleCosetMeasures"),
    ((COMB,), "BehrendSets SubspaceCounting"), ((LOGIC,), "CurryModusPonens"),
    ((ANALYSIS,), "LogSumExpBounds SobolevGaussianKernels"),
])

# Mathlib paths have a separate vocabulary. Generic source directories and
# internal Lean data structures are left unclassified unless identified here.
MATHLIB = label_table([
    ((ALGEBRA,), "Algebra"),
    ((AN,), "LSeries LFunction RiemannZeta DirichletCharacter"),
    ((NT,), "NumberTheory"), ((AUT,), "ModularForms ModularFormsLevelOne"),
    ((ALGNT,), "NumberField LocalField Padics Cyclotomic"),
    ((ARITH, GEOM), "EllipticCurve AbelianVariety"),
    ((GEOM,), "AlgebraicGeometry"), ((CATEGORY,), "CategoryTheory"),
    ((GROUP,), "GroupTheory"), ((REP,), "RepresentationTheory"),
    ((RINGS,), "RingTheory"), ((FIELD,), "FieldTheory Polynomial MvPolynomial"),
    ((LINEAR,), "LinearAlgebra Matrix"), ((HOM,), "HomologicalAlgebra GroupCohomology"),
    ((TOPO,), "Topology AlgebraicTopology"), ((DIFF,), "DifferentialGeometry Manifold"),
    ((ANALYSIS,), "Analysis"), ((COMPLEX,), "Complex ComplexAnalysis"),
    ((MEASURE,), "MeasureTheory"), ((COMB,), "Combinatorics SimpleGraph"),
    ((LOGIC,), "Logic SetTheory ModelTheory Computability"),
    ((PROB,), "Probability"), ((ORDER,), "Order"),
])

# Exact exceptions are based on the declarations in the cited release files.
# Unqualified Main and Statements must not silently select this project's files.
REVIEWED = {
    "Main": ((AN,), "riemannHypothesis and LFunction_eq_zero_re"),
    "Statements": ((AN,), "RiemannZetaZerosOnLine and DirichletLZerosOnLine"),
    "Supplements.Kernels.MainTheorems": ((AN,), "allChi, rhOfAll and critAll"),
    "Lemmata.GeneralBFact.Imports": ((LINEAR,), "goal1 expands the determinant of a matrix product"),
}


@dataclass(frozen=True)
class Assignment:
    module: str
    fields: tuple
    rule: str
    evidence: str

    def weights(self):
        return dict.fromkeys(self.fields, 1.0 / len(self.fields))


@lru_cache(maxsize=32768)
def classify_detail(path: str) -> Assignment:
    source = path.strip().replace("\\", "/")
    raw = source.removesuffix(".lean").split("/")
    qualified_entry = raw[-3:-1] == ["lean", "src"] and raw[-1] in ("Main", "Statements")
    tokens = [part for component in raw for part in component.split(".") if part]
    # A checkout directory can itself be called Mathlib. Use the nearest actual
    # source-root segment so Windows, package-cache and plain module paths agree.
    starts = [i for i, token in enumerate(tokens) if token in ROOTS]
    if not starts and not qualified_entry:
        return Assignment(source, (UNKNOWN,), "unmatched", "")
    parts = tokens[starts[-1]:] if starts else [raw[-1]]
    module = ".".join(parts)
    last_name = source.rsplit("/", 1)[-1]
    if source.endswith("/") or ("/" in source and "." in last_name and not source.endswith(".lean")):
        return Assignment(module, (UNKNOWN,), "unmatched", "")
    if module in REVIEWED and (len(parts) > 1 or qualified_entry):
        fields, description = REVIEWED[module]
        return Assignment(module, fields, "reviewed-source", description)
    if parts[0] == "BuildAid":
        return Assignment(module, (ENGINEERING,), "support-directory", "BuildAid")
    if len(parts) > 1 and parts[0] == "Mathlib" and parts[1] in {"Tactic", "Lean", "Util", "Testing"}:
        return Assignment(module, (ENGINEERING,), "support-directory", ".".join(parts[:2]))
    table = MATHLIB if parts[0] == "Mathlib" else PROJECT
    for index in range(len(parts) - 1, 0, -1):
        token = parts[index]
        if token in table:
            return Assignment(module, table[token], "subject-component", ".".join(parts[:index + 1]))
    return Assignment(module, (UNKNOWN,), "unmatched", "")


def classify(path: str) -> dict[str, float]:
    return classify_detail(path).weights()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", nargs="?", help="UTF-8 file; default stdin")
    parser.add_argument("--column", help="read this named column from a headered TSV; default one path per line")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if not args.input:
        sys.stdin.reconfigure(encoding="utf-8-sig")
    stream = open(args.input, encoding="utf-8-sig", newline="") if args.input else sys.stdin
    try:
        if args.column:
            reader = csv.DictReader(stream, delimiter="\t")
            if args.column not in (reader.fieldnames or []):
                parser.error(f"missing TSV column {args.column!r}")
            paths = (row[args.column] for row in reader)
        else:
            paths = (line.strip() for line in stream)
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "module", "field", "weight", "numerator", "denominator", "msc", "rule", "evidence"))
        for path in paths:
            if not path:
                continue
            result = classify_detail(path)
            for field in result.fields:
                n = len(result.fields)
                writer.writerow((path, result.module, field, 1 / n, 1, n, MSC[field], result.rule, result.evidence))
    finally:
        if args.input:
            stream.close()


if __name__ == "__main__":
    main()
