"""Run: python -B analysis/fields_test.py"""

import unittest

from fields import AN, ARITH, ENGINEERING, GEOM, HOM, LINEAR, UNKNOWN, classify, classify_detail


class FieldAssignmentTests(unittest.TestCase):
    def test_reviewed_release_files(self):
        expected = {
            "lean/src/Main.lean": AN,
            "lean/src/Statements.lean": AN,
            "lean/src/Lemmata/GeneralBFact/Imports.lean": LINEAR,
            "Supplements.Kernels.MainTheorems": AN,
        }
        for path, field in expected.items():
            self.assertEqual(classify(path), {field: 1})
            self.assertEqual(classify_detail(path).rule, "reviewed-source")

    def test_actual_paths_and_context(self):
        self.assertEqual(classify("GroundTheory.ArithmeticGeometry.SchemeCohomology"), {GEOM: .5, HOM: .5})
        name = "GroundTheory.FunctionField.WeilDifferential"
        self.assertEqual(classify(name), classify("lean/src/GroundTheory/FunctionField/WeilDifferential.lean"))
        self.assertEqual(sum(classify(name).values()), 1)
        self.assertIn(ARITH, classify(name))
        self.assertEqual(classify("Formalism.LandauZeroFreeBounds.SiegelWalfiszAP"), {AN: 1})
        self.assertEqual(classify("BuildAid.D1"), {ENGINEERING: 1})

    def test_unqualified_names_and_non_source_inputs(self):
        for name in ("Main", "Main.lean", "foo/src/Main.lean", "Statements", "goal1",
                     "Lemmata.GeneralBFactAltForm.Imports", "lean/src/BuildAid/D1.olean"):
            self.assertEqual(classify(name), {UNKNOWN: 1}, name)
        self.assertEqual(classify("Mathlib.Tactic.LinearAlgebra"), {ENGINEERING: 1})
        self.assertEqual(classify("Mathlib.NumberTheory.LSeries.Basic"), {AN: 1})


if __name__ == "__main__":
    unittest.main()
