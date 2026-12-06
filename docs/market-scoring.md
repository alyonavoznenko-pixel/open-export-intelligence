# Export Market Scoring Tool

## Overview

The Export Market Scoring Tool helps businesses
evaluate and prioritize potential export markets
using a weighted multi-criteria assessment.

## Requirements

- Python 3
- No external dependencies

## How to Run

Run the following command in your terminal:

    python3 market_scoring.py

Enter a target country and assess each criterion
on a scale from 0 to 10.

Higher scores represent more favorable conditions.

## Scoring Methodology

| Criterion | Weight |
|---|---:|
| Market Size | 20% |
| Market Growth | 15% |
| Import Demand | 20% |
| Competitive Environment | 10% |
| Market Accessibility | 15% |
| Logistics | 10% |
| Economic Stability | 10% |

The final score ranges from 0 to 100.

## Recommended Data Sources

- UN Comtrade
- World Bank Open Data
- International Trade Centre
- Eurostat
- IMF
- WTO

## Limitations

The current version requires manual input.
It does not automatically retrieve market data.

The proposed weights are preliminary and should
be adapted to specific industries and business needs.

Results support decision-making but should not
replace comprehensive market research.

## Future Development

- Automated trade data integration
- Customizable scoring weights
- Excel and CSV export
- Interactive dashboards
- Industry-specific scoring models
