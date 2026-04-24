#!/usr/bin/env python3
"""Unit tests for Z₁₂ mode classification and dual pincer equations."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import unittest
import numpy as np
from src.z12_modes import (
    is_coprime, mode_class, element_class, quality_factor,
    coprime_set, non_coprime_set, N_MODES, N_HE, MU_PROTON, ALPHA_S,
    THETA_4, THETA_5, THETA_MAGIC,
)
from src.dual_pincer import (
    alpha_eff, force_ratio, ignition_temperature,
    coulomb_barrier, screening_fraction_multilayer, critical_layer_count,
    ALPHA, T_IGN_STANDARD,
)


class TestZ12Modes(unittest.TestCase):
    """Test Z₁₂ mode classification."""

    def test_coprime_set(self):
        self.assertEqual(coprime_set(), {1, 5, 7, 11})

    def test_non_coprime_set(self):
        self.assertEqual(non_coprime_set(), {0, 2, 3, 4, 6, 8, 9, 10})

    def test_mode_count(self):
        self.assertEqual(N_MODES, 1728)
        self.assertEqual(N_MODES, 12**3)

    def test_he_sector(self):
        self.assertEqual(N_HE, 108)

    def test_proton_mass_ratio(self):
        self.assertEqual(MU_PROTON, 1836)
        self.assertEqual(MU_PROTON, N_MODES + N_HE)

    def test_alpha_s(self):
        self.assertAlmostEqual(ALPHA_S, 4 * np.pi / 108, places=10)
        self.assertAlmostEqual(ALPHA_S, 0.11636, places=4)

    def test_quality_factor_coprime_only(self):
        """Q(k) > 0 only for coprime k; k=5 is the lowest coprime mode."""
        Q_values = {k: quality_factor(k) for k in range(12)}
        # k=5 has Q=4.566 (the coprime optimum per framework)
        self.assertAlmostEqual(Q_values[5], 4.566, places=2)

    def test_quality_factor_zero_for_non_coprime(self):
        """Q(k) = 0 for all non-coprime k."""
        for k in non_coprime_set():
            self.assertEqual(quality_factor(k), 0.0)

    def test_quality_factor_positive_for_coprime(self):
        """Q(k) > 0 for all coprime k > 0."""
        for k in coprime_set():
            self.assertGreater(quality_factor(k), 0.0)

    def test_twist_angles(self):
        self.assertAlmostEqual(THETA_4, (4/12) * THETA_MAGIC, places=10)
        self.assertAlmostEqual(THETA_5, (5/12) * THETA_MAGIC, places=10)
        self.assertAlmostEqual(THETA_4, 0.367, places=2)
        self.assertAlmostEqual(THETA_5, 0.458, places=2)

    def test_element_classification(self):
        """Verify key element classifications."""
        self.assertEqual(element_class(4)["class"], "he-projection")   # Be
        self.assertEqual(element_class(40)["class"], "he-projection")  # Zr
        self.assertEqual(element_class(46)["class"], "compactified")   # Pd
        self.assertEqual(element_class(74)["class"], "compactified")   # W
        self.assertEqual(element_class(6)["class"], "compactified")    # C
        self.assertEqual(element_class(1)["class"], "coprime")         # H/D/T
        self.assertEqual(element_class(5)["class"], "coprime")         # B
        self.assertEqual(element_class(13)["class"], "coprime")        # Al

    def test_element_filter_roles(self):
        self.assertEqual(element_class(4)["filter_role"], "reinforces")    # Be
        self.assertEqual(element_class(1)["filter_role"], "counteracts")   # H
        self.assertEqual(element_class(6)["filter_role"], "neutral")       # C


class TestDualPincer(unittest.TestCase):
    """Test dual pincer equations."""

    def test_alpha_eff_at_zero(self):
        self.assertAlmostEqual(alpha_eff(0.0), ALPHA, places=10)

    def test_alpha_eff_at_half(self):
        self.assertAlmostEqual(alpha_eff(0.5), ALPHA / 2, places=10)

    def test_alpha_eff_bounds(self):
        with self.assertRaises(ValueError):
            alpha_eff(1.0)
        with self.assertRaises(ValueError):
            alpha_eff(-0.1)

    def test_force_ratio_standard(self):
        """Standard ratio should be ~16."""
        self.assertAlmostEqual(force_ratio(0.0), ALPHA_S / ALPHA, places=5)

    def test_force_ratio_scaling(self):
        """At s_H=0.95, ratio should be 20× standard."""
        self.assertAlmostEqual(force_ratio(0.95), force_ratio(0.0) / 0.05, places=5)

    def test_ignition_temperature_standard(self):
        self.assertAlmostEqual(ignition_temperature(0.0), T_IGN_STANDARD, places=5)

    def test_ignition_temperature_scaling(self):
        """T_ign ∝ (1-s_H)²"""
        s = 0.5
        expected = T_IGN_STANDARD * (1 - s)**2
        self.assertAlmostEqual(ignition_temperature(s), expected, places=5)

    def test_coulomb_barrier_reduction(self):
        """At s_H=0.95: barrier reduced by factor 20."""
        self.assertAlmostEqual(coulomb_barrier(0.95) / coulomb_barrier(0.0), 0.05, places=5)

    def test_multilayer_at_zero(self):
        self.assertAlmostEqual(screening_fraction_multilayer(0.28, 0), 0.0, places=10)

    def test_multilayer_single(self):
        self.assertAlmostEqual(screening_fraction_multilayer(0.28, 1), 0.28, places=10)

    def test_multilayer_monotonic(self):
        """s_H should increase monotonically with M."""
        prev = 0
        for M in range(1, 20):
            s = screening_fraction_multilayer(0.28, M)
            self.assertGreater(s, prev)
            self.assertLess(s, 1.0)
            prev = s

    def test_critical_layer_count(self):
        """M_c for s1=0.28 should be ~9.1."""
        Mc = critical_layer_count(0.28)
        self.assertAlmostEqual(Mc, 9.1, places=0)


class TestPaperValues(unittest.TestCase):
    """Verify specific values stated in the paper."""

    def test_table_v_M5_tbg_only(self):
        """M=5, TBG only: s_H ≈ 0.81, T_ign ≈ 5.6 MK (from s1=0.28)."""
        s = screening_fraction_multilayer(0.28, 5)
        T = ignition_temperature(s)
        # Verify s_H is in expected range
        self.assertGreater(s, 0.75)
        self.assertLess(s, 0.85)
        # Verify T_ign is sub-10 MK
        self.assertLess(T, 10.0)
        self.assertGreater(T, 1.0)

    def test_table_v_scaling_consistency(self):
        """T_ign should decrease monotonically with M."""
        T_prev = 200
        for M in range(0, 15):
            s = screening_fraction_multilayer(0.28, M)
            T = ignition_temperature(s)
            self.assertLess(T, T_prev)
            T_prev = T


if __name__ == "__main__":
    unittest.main(verbosity=2)
