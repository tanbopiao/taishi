# -*- coding: utf-8 -*-
"""taishi 单元测试：形量、规范形、全等、指纹与篡改现形。"""

import unittest

from taishi import TamperError, Taishi

SQUARE = [(0, 0), (4, 0), (4, 4), (0, 4)]
TRIANGLE = [(0, 0), (2, 0), (0, 2)]


class TestTaishi(unittest.TestCase):
    def test_area_exact(self):
        self.assertEqual(Taishi(SQUARE).area(), 16.0)
        self.assertEqual(Taishi(SQUARE).area2(), 32)
        self.assertEqual(Taishi(TRIANGLE).area(), 2.0)

    def test_perimeter(self):
        self.assertAlmostEqual(Taishi(SQUARE).perimeter(), 16.0)

    def test_centroid(self):
        cx, cy = Taishi(SQUARE).centroid()
        self.assertAlmostEqual(cx, 2.0)
        self.assertAlmostEqual(cy, 2.0)

    def test_fingerprint_translate_invariant(self):
        a = Taishi(SQUARE)
        b = a.translate(7, -3)
        self.assertEqual(a.fingerprint(), b.fingerprint())

    def test_congruent_rotation(self):
        rot90 = [(0, 0), (0, 4), (-4, 4), (-4, 0)]
        self.assertTrue(Taishi(SQUARE).congruent(Taishi(rot90)))

    def test_congruent_reflection(self):
        refl = [(0, 0), (0, 4), (4, 4), (4, 0)]
        self.assertTrue(Taishi(SQUARE).congruent(Taishi(refl)))

    def test_not_congruent(self):
        self.assertFalse(Taishi(SQUARE).congruent(Taishi(TRIANGLE)))

    def test_fingerprint_deterministic(self):
        self.assertEqual(Taishi(SQUARE).fingerprint(), Taishi(SQUARE).fingerprint())

    def test_fingerprint_changes_on_tamper(self):
        a = Taishi(SQUARE)
        tampered = Taishi([(0, 0), (4, 0), (4, 4), (0, 5)])
        self.assertFalse(tampered.verify(a.fingerprint()))

    def test_verify_ok(self):
        a = Taishi(SQUARE)
        _, fp = a.seal()
        self.assertTrue(a.verify(fp))

    def test_verify_shape_raises_on_tamper(self):
        a = Taishi(SQUARE)
        _, fp = a.seal()
        with self.assertRaises(TamperError):
            Taishi([(0, 0), (4, 0), (4, 4), (1, 4)]).verify_shape(fp)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            Taishi([(0, 0), (1, 1)])
        with self.assertRaises(ValueError):
            Taishi([(0, 0), (1, 1), (2, 2)])
        with self.assertRaises(ValueError):
            Taishi([(0, 0), (1.5, 0), (0, 1)])
        with self.assertRaises(ValueError):
            Taishi([(0, 0), (1, 1), (0, 0)])


if __name__ == "__main__":
    unittest.main()
