"""OEIT: manual weighted competitor benchmarking (Python 3)."""
import csv
import math

WEIGHTS = {'Product Quality':15,'Price Competitiveness':15,'Product Portfolio':10,'Brand Strength':10,'Digital Presence':10,'Distribution Network':15,'Innovation':10,'Certification & Compliance':10,'Customer Service':5}

def assess(name, scores):
    if set(scores) != set(WEIGHTS):
        raise ValueError('Provide all nine criteria.')
    if any(not math.isfinite(v) or not 0 <= v <= 10 for v in scores.values()):
        raise ValueError('Scores must be finite numbers from 0 to 10.')
    return {'name':name, 'score':sum(scores[k]*w/10 for k,w in WEIGHTS.items()), 'strengths':'; '.join(k for k in WEIGHTS if scores[k]>=8), 'weaknesses':'; '.join(k for k in WEIGHTS if scores[k]<5), **scores}

def main():
    rows=[]
    print('OEIT Competitor Intelligence Tool — manual assessment')
    print('Score each criterion 0–10; higher means stronger. Use comparable evidence.')
    while True:
        name=input('Competitor name (blank to finish): ').strip()
        if not name: break
        scores={}
        for k in WEIGHTS:
            while True:
                try:
                    v=float(input(f'{k} (0–10): '))
                    if math.isfinite(v) and 0<=v<=10:
                        scores[k]=v; break
                except ValueError: pass
                print('Enter a number from 0 to 10.')
        rows.append(assess(name,scores))
    rows.sort(key=lambda r:r['score'],reverse=True)
    for i,r in enumerate(rows,1):
        print(f"{i}. {r['name']}: {r['score']:.1f}/100 | Strengths: {r['strengths'] or 'None'} | Weaknesses: {r['weaknesses'] or 'None'}")
    if rows:
        with open('competitor_results.csv','w',newline='',encoding='utf-8-sig') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]))
            writer.writeheader(); writer.writerows(rows)
        print('Saved competitor_results.csv')

if __name__=='__main__':
    main()
