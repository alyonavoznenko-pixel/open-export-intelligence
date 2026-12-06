"""OEIT market selection matrix. Manual assessments, not live market data."""
import csv
import math

WEIGHTS = {'attractiveness': 0.4, 'accessibility': 0.3, 'strategic_fit': 0.3}


def assess(country, attractiveness, accessibility, strategic_fit):
    values = dict(zip(WEIGHTS, map(float, (attractiveness, accessibility, strategic_fit))))
    if not country.strip() or any(not math.isfinite(v) or not 0 <= v <= 10 for v in values.values()):
        raise ValueError('Provide a country and finite scores between 0 and 10.')
    score = round(10 * sum(values[k] * w for k, w in WEIGHTS.items()), 2)
    priority = 'High' if score >= 80 else 'Medium' if score >= 60 else 'Low'
    return {'country': country.strip(), **values, 'score': score, 'priority': priority}


def rank(markets):
    return sorted(markets, key=lambda m: (-m['score'], m['country'].casefold()))


def main():
    markets = []
    print('OEIT Market Selection Matrix | Enter scores from 0 to 10; higher is better.')
    while True:
        country = input('Country (blank to finish): ').strip()
        if not country:
            break
        try:
            markets.append(assess(country, *(input(f'{k}: ') for k in WEIGHTS)))
        except ValueError as exc:
            print(f'Invalid assessment: {exc}. Try again.')
    if not markets:
        print('No assessments entered.')
        return
    results = rank(markets)
    for i, row in enumerate(results, 1):
        print(f"{i}. {row['country']}: {row['score']:.2f}/100 ({row['priority']})")
    with open('market_selection_results.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader()
        for row in results:
            safe = dict(row)
            if safe['country'].startswith(('=', '+', '-', '@')):
                safe['country'] = "'" + safe['country']
            writer.writerow(safe)
    print('Saved market_selection_results.csv')


if __name__ == '__main__':
    main()
