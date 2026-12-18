"""Recompute the published comparisons from aggregate measurements on Python 3."""
import csv
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    with (HERE / name / 'results.csv').open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact(row, task):
    n = int(row[task + '_n'])
    score = D(row[task + ('_accuracy' if task == 'math' else '_em')])
    count = round(n * score)
    require(0 <= count <= n and abs(D(count) / n - score) <= D('0.00005'), 'Inconsistent rounded rate')
    return count


def verify():
    qa = load('qa-adapters')
    require([r['method'] for r in qa] == ['0-shot', '3-shot', 'QLoRA'], 'Unexpected QA methods')
    for row in qa:
        require([int(row[t + '_n']) for t in ('qa', 'passage', 'math')] == [330, 350, 327], 'Question counts')
        mean = sum(D(row[k]) for k in ['qa_f1', 'passage_f1', 'math_accuracy']) / 3
        require(abs(mean - D(row['task_mean'])) <= D('0.0001'), 'Task mean outside rounding tolerance')
        for key in ('qa', 'passage', 'math'):
            exact(row, key)
    counts = [exact(row, 'passage') for row in qa]
    require(counts == [180, 219, 245], 'Passage counts')
    print(f'Passage exact matches {counts} of 350, change {counts[-1]-counts[0]:+d} ({100*(counts[-1]-counts[0])/350:+.2f} pp)')

    ner = load('entity-evaluation')
    require(len(ner) == 4, 'Expected two systems on each matched split')
    for split in ('Dev-500', 'Test-500'):
        scores = {}
        for row in (r for r in ner if r['scope'] == split):
            require(row['sentences'] == '500', 'Matched subset size')
            p, r, f = (D(row[key]) for key in ('precision', 'recall', 'entity_f1'))
            require(all(0 < v <= 1 for v in (p, r, f)), 'Invalid entity metric')
            require(abs(2*p*r/(p+r) - f) <= D('0.00011'), 'F1 outside rounding tolerance')
            scores[row['system']] = f
        delta = scores['BERT'] - scores['Qwen 10-shot']
        require(delta == (D('0.2567') if split == 'Dev-500' else D('0.2445')), 'Mismatch in entity F1')
        print(f'{split} entity F1 difference {delta*100:+.2f} points on a 0–100 scale')

    original, swap = load('bird-parts')
    diffs = [D(swap[k])-D(original[k]) for k in ('target_score', 'head_wing_interaction', 'prototype_158')]
    require(diffs == [D('4.56'), D('-4.31'), D('-6.99')], 'Gull score differences')
    print('Gull score, interaction and prototype changes', *(f'{d:+.2f}' for d in diffs))

    svr, ls = load('kernel-regression')
    require(all(r['grid_points'] == '10201' and r['repetitions'] == '40' for r in (svr, ls)), 'Timing protocol')
    fit = D(svr['fit_median_ms']) / D(ls['fit_median_ms'])
    predict = D(ls['grid_predict_median_ms']) / D(svr['grid_predict_median_ms'])
    require(round(fit, 2) == D('14.01') and round(predict, 2) == D('5.05'), 'Timing ratios')
    print(f'Fit time ratio (SVR / LS-SVM) {fit:.2f}×, grid prediction ratio (LS-SVM / SVR) {predict:.2f}×')


if __name__ == '__main__':
    verify()
