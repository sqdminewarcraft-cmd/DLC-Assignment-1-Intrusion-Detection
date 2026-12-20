"""Validate the archived experiment results without retraining models."""

import csv
import hashlib
import io
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ABC = ROOT / 'results/parts_abc/Amirlan_Abdu_DLC_Parts_ABC_results.zip'
PART_D = ROOT / 'results/part_d/Amirlan_Abdu_DLC_Part_D_results.zip'
EXPECTED_SHA256 = {
    ABC: 'ec73366c443f39322cafbe215a4c989a50470d4a8ac9e3f1ab4a310ba9ae7c73',
    PART_D: '8cc999a6babd3b3f2a2eaab15ac8f8caed9fdeddfd7d4ba1a512144f5d1b0dc0',
}


def read_rows(archive, filename):
    return csv.DictReader(io.StringIO(archive.read(filename).decode('utf-8')))


def verify_archive(path):
    with path.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == EXPECTED_SHA256[path], path
    with ZipFile(path) as archive:
        assert archive.testzip() is None, path
    print(f'OK: {path.name} (SHA-256 and ZIP integrity)')


def main():
    for path in EXPECTED_SHA256:
        verify_archive(path)

    expected_sizes = {'Train': 140_000, 'Validation': 30_000, 'Test': 30_000}
    with ZipFile(ABC) as archive:
        meta = json.loads(archive.read('experiment_metadata.json'))
        assert meta['split_sizes'] == expected_sizes
        assert len(json.loads(archive.read('features.json'))) == 65
        ids, days, files = set(), defaultdict(set), defaultdict(set)
        sizes, classes = Counter(), Counter()
        for row in read_rows(archive, 'split_manifest.csv'):
            row_id, split = row['raw_row_id'], row['split']
            assert row_id not in ids
            ids.add(row_id)
            sizes[split] += 1
            classes[(split, row['target'])] += 1
            days[row['capture_day']].add(split)
            files[row['capture_file']].add(split)
        assert sizes == expected_sizes
        assert len(ids) == 200_000
        assert all(len(group) == 1 for group in (*days.values(), *files.values()))
        assert classes[('Test', '1')] == 200
        assert classes[('Test', '0')] == 29_800
    print('OK: 200,000 unique rows, 65 features, capture-day/file separation and test counts')

    with ZipFile(PART_D) as archive:
        records = list(read_rows(archive, 'test_per_seed.csv'))
        assert len(records) == 5
        assert {int(r['seed']) for r in records if r['model'] == 'MLP'} == {42, 1024, 2026}
        assert {r['model'] for r in records} == {'MLP', 'Logistic Regression', 'Random Forest'}
        for row in records:
            tn, fp, fn, tp = (int(row[k]) for k in ('TN', 'FP', 'FN', 'TP'))
            assert tn + fp == 29_800 and tp + fn == 200
            assert math.isclose(float(row['recall']), tp / (tp + fn))
            assert math.isclose(float(row['FPR']), fp / (fp + tn))
    print('OK: five held-out runs, all MLP seeds, and confusion-matrix consistency')
    print('Verification completed; no models were retrained.')


if __name__ == '__main__':
    main()
