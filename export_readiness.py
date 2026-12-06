"""Preliminary export readiness self-assessment; Python 3, no dependencies."""
import math

CRITERIA = [
    ('Product Readiness', 15, 'Validate product-market fit and adapt packaging and specifications.'),
    ('Production Capacity', 10, 'Assess capacity, lead times and quality control.'),
    ('Financial Readiness', 15, 'Prepare an export budget and working capital plan.'),
    ('Certification & Compliance', 15, 'Verify destination-specific regulatory and certification requirements.'),
    ('Market Knowledge', 10, 'Research demand, competitors and target customers.'),
    ('Marketing & Sales', 10, 'Develop positioning, localized materials and a sales pipeline.'),
    ('Logistics & Supply Chain', 10, 'Compare freight options, customs procedures and delivery terms.'),
    ('Human Resources', 5, 'Assign export responsibilities and identify skills gaps.'),
    ('Management Commitment', 10, 'Agree on objectives, ownership and milestones.'),
]

def assess(scores):
    if len(scores) != len(CRITERIA) or any(not math.isfinite(s) or not 0 <= s <= 10 for s in scores):
        raise ValueError('Provide nine finite scores between 0 and 10.')
    total = sum(s * weight / 10 for s, (_, weight, _) in zip(scores, CRITERIA))
    priorities = sorted(((name, (10-s)*weight/10, advice) for s,(name,weight,advice) in zip(scores, CRITERIA) if s < 7), key=lambda x: -x[1])
    return total, priorities

def main():
    print('OEIT | Export Readiness Assessment')
    print('Score each criterion: 0 = not prepared, 5 = partially prepared, 10 = fully prepared.')
    scores = []
    for name, _, _ in CRITERIA:
        while True:
            try:
                score = float(input(f'{name} (0-10): '))
                if not math.isfinite(score) or not 0 <= score <= 10:
                    raise ValueError
                scores.append(score)
                break
            except ValueError:
                print('Enter a number between 0 and 10.')
    total, priorities = assess(scores)
    print(f'\nReadiness score: {total:.1f}/100')
    for name, _, advice in priorities:
        print(f'- {name}: {advice}')
    print('Preliminary self-assessment only. Verify legal and regulatory requirements separately.')

if __name__ == '__main__':
    main()
