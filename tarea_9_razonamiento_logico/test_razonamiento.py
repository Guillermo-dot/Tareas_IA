import unittest
from pathlib import Path

from razonamiento import Rule, backward, forward, load, parse


class ChainingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.facts, cls.rules = load(Path(__file__).with_name("kb.yaml"))

    def test_forward_fixed_point_and_order(self):
        expected = list(map(parse, ["Miembro(Ana)", "Miembro(Marta)", "Becario(Ana)",
                                    "AccesoNoche(Ana)", "AccesoNoche(Marta)"]))
        for q, proved in [("AccesoNoche(Ana)", True), ("AccesoNoche(Luis)", False),
                          ("AccesoNoche(Marta)", True)]:
            answer, inferred, trace = forward(self.facts, self.rules, parse(q))
            self.assertEqual(expected, inferred)
            self.assertEqual(proved, answer)
            self.assertIn("Punto fijo", trace[-2])

    def test_backward_relevance_and_rule_order(self):
        yes, trace = backward(self.facts, self.rules, parse("AccesoNoche(Ana)"))
        joined = "\n".join(trace)
        self.assertTrue(yes)
        self.assertIn("R_miembro_est", joined)
        self.assertNotIn("R_beca", joined)
        self.assertNotIn("Becario", joined)
        self.assertNotIn("Luis", joined)
        yes, trace = backward(self.facts, self.rules, parse("AccesoNoche(Marta)"))
        joined = "\n".join(trace)
        self.assertTrue(yes)
        self.assertLess(joined.index("R_miembro_est"), joined.index("R_miembro_prof"))
        self.assertIn("Estudiante(Marta)", joined)

    def test_add_luis_credential(self):
        facts = self.facts + [parse("TieneCredencial(Luis)")]
        expected = list(map(parse, ["Miembro(Ana)", "Miembro(Luis)", "Miembro(Marta)",
                                    "Becario(Ana)", "Becario(Luis)", "AccesoNoche(Ana)",
                                    "AccesoNoche(Luis)", "AccesoNoche(Marta)"]))
        yes, inferred, _ = forward(facts, self.rules, parse("AccesoNoche(Luis)"))
        self.assertTrue(yes)
        self.assertEqual(expected, inferred)
        self.assertTrue(backward(facts, self.rules, parse("AccesoNoche(Luis)"))[0])

    def test_backward_cycle_cut(self):
        rule = Rule("R_ciclo", (parse("P(x)"),), parse("P(x)"))
        yes, trace = backward([], [rule], parse("P(Ana)"))
        self.assertFalse(yes)
        self.assertTrue(any("CICLO" in event for event in trace))


if __name__ == "__main__":
    unittest.main()
