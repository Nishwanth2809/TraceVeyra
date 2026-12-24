"""Validate local evidence records and export a reviewable literature matrix.

This checks record structure, not source truth, peer review or research novelty.
"""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ('papers_rca.json', 'papers_robustness.json', 'papers_deployment.json')
FIELDS = ('id', 'title', 'authors', 'year', 'venue', 'publication_status',
          'verified_url', 'additional_urls', 'methodology', 'dataset',
          'evaluation_metrics', 'limitations', 'relevance', 'verification_depth',
          'accessed_date')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate without writing the CSV')
    args = parser.parse_args()
    papers = []
    for source in SOURCES:
        data = json.loads((ROOT / 'docs/research' / source).read_text(encoding='utf-8'))
        rows = data['papers'] if isinstance(data, dict) else data
        if not isinstance(rows, list):
            raise ValueError(f'{source}: expected paper records')
        for paper in rows:
            if not isinstance(paper, dict) or not set(FIELDS) <= paper.keys():
                raise ValueError(f'{source}: incomplete record')
            if any(paper[field] in ('', None, [], {}) for field in FIELDS if field != 'additional_urls'):
                raise ValueError(f'{source}: empty required evidence field')
            if not isinstance(paper['authors'], list) or not isinstance(paper['evaluation_metrics'], list):
                raise ValueError(f'{source}: authors/metrics must be arrays')
            if type(paper['year']) is not int or not 1900 <= paper['year'] <= 2026:
                raise ValueError(f'{source}: check publication year')
            if not paper['verified_url'].startswith('https://'):
                raise ValueError(f'{source}: expected primary-source HTTPS URL')
            papers.append(paper)
    for field in ('id', 'title'):
        values = [paper[field].strip().casefold() for paper in papers]
        if len(set(values)) != len(values):
            raise ValueError(f'duplicate paper {field}')
    if not args.check:
        destination = ROOT / 'docs/research/LITERATURE_MATRIX.csv'
        with destination.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction='ignore')
            writer.writeheader()
            for paper in papers:
                writer.writerow({field: json.dumps(paper[field], ensure_ascii=False)
                                 if isinstance(paper[field], (list, dict)) else paper[field]
                                 for field in FIELDS})
        print('Wrote docs/research/LITERATURE_MATRIX.csv')
    print(f'{len(papers)} unique records validated structurally; source truth requires scholarly review.')


if __name__ == '__main__':
    main()
