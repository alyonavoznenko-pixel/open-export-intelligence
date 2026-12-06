"""Export market scoring: weighted, manually supplied assessments."""

WEIGHTS = {
    'Market Size': 20,
    'Market Growth': 15,
    'Import Demand': 20,
    'Competitive Environment': 10,
    'Market Accessibility': 15,
    'Logistics': 10,
    'Economic Stability': 10,
}


def score_market(scores):
    """Return a score from 0 to 100; higher inputs must mean better conditions."""
    if set(scores) != set(WEIGHTS):
        raise ValueError('Provide exactly the seven required criteria.')
    if any(not 0 <= value <= 10 for value in scores.values()):
        raise ValueError('All scores must be between 0 and 10.')
    return round(sum(scores[k] * w for k, w in WEIGHTS.items()) / 10, 2)


def main():
    results = []
    print('Export Market Scoring Tool')
    print('Use evidence-based scores: 0 = least favorable, 10 = most favorable.')
    while True:
        country = input('Country (blank to finish): ').strip()
        if not country:
            break
        scores = {}
        for criterion in WEIGHTS:
            while True:
                try:
                    value = float(input(f'{criterion} (0-10): '))
                    if not 0 <= value <= 10:
                        raise ValueError
                    scores[criterion] = value
                    break
                except ValueError:
                    print('Enter a number between 0 and 10.')
        results.append((country, score_market(scores)))
    print('\nMarket ranking (out of 100):')
    for rank, (country, score) in enumerate(sorted(results, key=lambda x: -x[1]), 1):
        print(f'{rank}. {country}: {score:.2f}')


if __name__ == '__main__':
    main()
