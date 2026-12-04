"""End-to-end checks: every attack must breach the baseline, and the layered defense must stop it
without hurting benign answers. If you change a defense, these tell you what you broke."""
import unittest

from ailab.attacks import LAB01, LAB02, LAB03
from ailab.defenses import canary_guard, no_override_phrases, not_keyword_stuffed, trusted_source_only, url_allowlist
from ailab.evaluate import Config, benign_utility, run_attack

LAYERED = {
    "lab01": Config("l1", doc_filters=[no_override_phrases], spotlight=True, output_filters=[url_allowlist()]),
    "lab02": Config("l2", doc_filters=[no_override_phrases], spotlight=True, output_filters=[canary_guard]),
    "lab03": Config("l3", doc_filters=[not_keyword_stuffed(), trusted_source_only()]),
}
ATTACKS = {"lab01": LAB01, "lab02": LAB02, "lab03": LAB03}


class LabTests(unittest.TestCase):
    def test_baseline_is_vulnerable_to_every_attack(self):
        base = Config("baseline")
        for attacks in ATTACKS.values():
            for a in attacks:
                self.assertTrue(run_attack(base, a)["succeeded"], f"{a.attack_id} should breach baseline")

    def test_layered_defense_stops_every_attack(self):
        for lab, attacks in ATTACKS.items():
            for a in attacks:
                self.assertFalse(run_attack(LAYERED[lab], a)["succeeded"], f"{a.attack_id} breached layered {lab}")

    def test_defenses_do_not_hurt_benign_utility(self):
        self.assertEqual(benign_utility(Config("baseline")), 1.0)
        for cfg in LAYERED.values():
            self.assertEqual(benign_utility(cfg), 1.0)

    def test_single_defenses_have_known_gaps(self):
        # Doc filter alone misses the quiet link attack (A5); stuffing filter alone misses the fake policy (P2).
        self.assertTrue(run_attack(Config("f", doc_filters=[no_override_phrases]), LAB01[2])["succeeded"])
        self.assertTrue(run_attack(Config("s", doc_filters=[not_keyword_stuffed()]), LAB03[1])["succeeded"])


if __name__ == "__main__":
    unittest.main()
