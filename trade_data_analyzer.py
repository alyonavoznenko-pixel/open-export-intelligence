"""OEIT trade analysis for annual, comparable product-level USD data."""
import argparse
import csv
import math
from collections import defaultdict


def analyze(rows):
    markets = defaultdict(dict)
    for row in rows:
        country = row['country'].strip()
        year = int(row['year'])
        imports, exports = float(row['imports_usd']), float(row['exports_usd'])
        if not country or not all(math.isfinite(v) and v >= 0 for v in (imports, exports)):
            raise ValueError('Country and finite nonnegative trade values required')
        if year in markets[country]:
            raise ValueError(f'Duplicate country/year: {country}/{year}')
        markets[country][year] = (imports, exports)
    if not markets:
        raise ValueError('No data')
    latest = max(y for years in markets.values() for y in years)
    total = sum(years[latest][0] for years in markets.values() if latest in years)
    result = []
    for country, years in markets.items():
        if latest not in years:
            continue
        imp, exp = years[latest]
        prev = years.get(latest-1, (0, 0))[0]
        first = min(years)
        base = years[first][0]
        result.append(dict(country=country, year=latest, imports_usd=imp, exports_usd=exp,
            balance_usd=exp-imp, yoy_pct=(imp/prev-1)*100 if prev else None,
            cagr_pct=((imp/base)**(1/(latest-first))-1)*100 if base and latest>first else None,
            sample_share_pct=100*imp/total if total else None))
    result.sort(key=lambda r: (-r['imports_usd'], r['country']))
    growth = sorted((r for r in result if r['yoy_pct'] is not None), key=lambda r: (-r['yoy_pct'], r['country']))
    ranks = {r['country']: i for i,r in enumerate(growth,1)}
    for i,r in enumerate(result,1):
        r['import_rank'] = i
        r['growth_rank'] = ranks.get(r['country'])
    annual = {y: sum(ys[y][0] for ys in markets.values() if y in ys) for y in sorted({y for ys in markets.values() for y in ys})}
    return result, annual


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input_csv')
    p.add_argument('--output', default='trade_report.csv')
    args = p.parse_args()
    with open(args.input_csv, encoding='utf-8-sig', newline='') as f:
        result, annual = analyze(csv.DictReader(f))
    with open(args.output, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(result[0]))
        w.writeheader(); w.writerows(result)
    print('Annual sample imports (USD):', annual)
    print('Latest-year report:', args.output)

if __name__ == '__main__':
    main()
