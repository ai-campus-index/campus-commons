"""Bounded monthly scenario calculator. No network or model calls."""
import argparse
import json
import math
from pathlib import Path

FIELDS = (
    'monthly_tasks', 'adoption_rate', 'baseline_minutes', 'ai_minutes',
    'review_minutes', 'loaded_hourly_cost', 'monthly_operating_cost',
    'one_time_setup_cost', 'verified_monthly_cash_savings',
)


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError('Input must be a JSON object.')
    if set(data) != set(FIELDS):
        raise ValueError('Provide exactly these fields: ' + ', '.join(FIELDS))
    for key in FIELDS:
        value = data[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f'{key} must be numeric, not a string or boolean.')
        if not math.isfinite(value) or value < 0:
            raise ValueError(f'{key} must be finite and nonnegative.')
    if data['adoption_rate'] > 1:
        raise ValueError('adoption_rate must be between 0 and 1.')
    tasks = data['monthly_tasks'] * data['adoption_rate']
    gross = tasks * (data['baseline_minutes'] - data['ai_minutes']) / 60
    review = tasks * data['review_minutes'] / 60
    net = gross - review
    cash = data['verified_monthly_cash_savings'] - data['monthly_operating_cost']
    result = {
        'adopted_monthly_tasks': tasks,
        'gross_capacity_hours': gross,
        'review_hours': review,
        'net_capacity_hours': net,
        'capacity_value_not_cash_savings': net * data['loaded_hourly_cost'],
        'verified_monthly_cash_savings': data['verified_monthly_cash_savings'],
        'monthly_operating_cost': data['monthly_operating_cost'],
        'net_monthly_cash_impact': cash,
        'first_period_net_cash_impact': cash - data['one_time_setup_cost'],
    }
    if not all(math.isfinite(v) for v in result.values()):
        raise ValueError('Inputs are too large for a finite calculation.')
    return {
        'scenario_only': True,
        'period': 'month',
        'results': result,
        'limitations': [
            'Cash-savings evidence must be verified by the user; this script does not verify it.',
            'Review minutes must include rework; operating cost must include all recurring costs.',
            'Capacity value is not added to cash savings; quality and mission outcomes need separate review.',
            'This scenario does not establish causality, annual ROI, or a published Index score.',
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        print(json.dumps(calculate(data), indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError) as exc:
        parser.exit(2, f'Invalid scenario: {exc}\n')


if __name__ == '__main__':
    main()
