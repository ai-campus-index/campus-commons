import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('value_calculator', ROOT / 'skills/measure-ai-pilot-value/scripts/value_calculator.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ValueTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'examples/pilot-value.json').read_text())

    def test_capacity_is_not_cash(self):
        r = module.calculate(self.data)['results']
        self.assertAlmostEqual(r['net_capacity_hours'], 10/3)
        self.assertAlmostEqual(r['capacity_value_not_cash_savings'], 100)
        self.assertEqual(r['net_monthly_cash_impact'], -200)
        self.assertEqual(r['first_period_net_cash_impact'], -800)

    def test_zero_adoption_retains_costs(self):
        self.data['adoption_rate'] = 0
        r = module.calculate(self.data)['results']
        self.assertEqual(r['net_capacity_hours'], 0)
        self.assertEqual(r['net_monthly_cash_impact'], -200)

    def test_negative_capacity_preserved(self):
        self.data['review_minutes'] = 10
        self.assertLess(module.calculate(self.data)['results']['net_capacity_hours'], 0)

    def test_cash_separate_from_capacity(self):
        self.data['verified_monthly_cash_savings'] = 250
        self.assertEqual(module.calculate(self.data)['results']['net_monthly_cash_impact'], 50)

    def test_invalid_values_rejected(self):
        for value in [-1, float('nan'), float('inf'), True, '12']:
            with self.subTest(value=value):
                data = dict(self.data, baseline_minutes=value)
                with self.assertRaises(ValueError):
                    module.calculate(data)

    def test_invalid_rate_rejected(self):
        with self.assertRaises(ValueError):
            module.calculate(dict(self.data, adoption_rate=1.01))

    def test_missing_or_extra_fields_rejected(self):
        with self.assertRaises(ValueError):
            module.calculate({})
        with self.assertRaises(ValueError):
            module.calculate(dict(self.data, annual_roi=100))

    def test_overflow_rejected(self):
        with self.assertRaises(ValueError):
            module.calculate(dict(self.data, monthly_tasks=1e308, baseline_minutes=1e308))


if __name__ == '__main__':
    unittest.main()
