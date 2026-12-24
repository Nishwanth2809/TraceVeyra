"""Strict, dependency-free validation of an experiment *plan*, not its results.

Dataset access, provenance truth and semantic label leakage require separate review.
This module never loads telemetry, ground truth, model artifacts or remote URLs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

MAX_PLAN_BYTES = 2 * 1024 * 1024
METHODS = frozenset({
    'statistical', 'isolation_forest', 'fixed', 'availability_normalized',
    'quality_weighted', 'graph', 'quality_graph_deployment',
})
MODALITIES = frozenset({'logs', 'metrics', 'traces'})
IDENTIFIER = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,95}\Z')


class ProtocolError(ValueError):
    """A plan violates the versioned research contract."""


def _require(condition: bool, path: str, message: str) -> None:
    if not condition:
        raise ProtocolError(f'{path}: {message}')


def _object(value: Any, path: str, fields: set[str]) -> dict:
    _require(type(value) is dict, path, 'expected an object')
    _require(set(value) == fields, path,
             f'expected fields {sorted(fields)}; unknown or missing fields are forbidden')
    return value


def _identifier(value: Any, path: str) -> str:
    _require(type(value) is str and IDENTIFIER.fullmatch(value) is not None,
             path, 'expected a bounded identifier, not a path or URL')
    return value


def _list(value: Any, path: str, maximum: int, minimum: int = 1) -> list:
    _require(type(value) is list, path, 'expected an array')
    _require(minimum <= len(value) <= maximum, path,
             f'expected {minimum}..{maximum} entries')
    return value


def _unique_identifiers(value: Any, path: str, maximum: int,
                        minimum: int = 1) -> list[str]:
    items = _list(value, path, maximum, minimum)
    for item in items:
        _identifier(item, path)
    _require(len(set(items)) == len(items), path, 'duplicate identifiers')
    return items


def _fraction(value: Any, path: str) -> float:
    _require(type(value) in (int, float) and 0 <= value <= 1
             and math.isfinite(value), path, 'expected a finite fraction in [0, 1]')
    return float(value)


def validate_plan(value: Any) -> dict[str, Any]:
    """Return a summary only after all plan checks pass; never execute a method.

    Split membership uses globally unique, opaque incident/group identifiers.
    Multiple incidents from the same failure episode must share a group_id.
    """
    plan = _object(value, 'plan', {
        'schema_version', 'experiment_id', 'dataset', 'split_policy', 'splits',
        'methods', 'seeds', 'missingness', 'tuning_budget_per_method',
    })
    _require(type(plan['schema_version']) is int and plan['schema_version'] == 1,
             'schema_version', 'only integer version 1 is supported')
    _identifier(plan['experiment_id'], 'experiment_id')
    dataset = _object(plan['dataset'], 'dataset', {
        'name', 'version', 'manifest_sha256', 'kind', 'license_review',
    })
    for field in ('name', 'version'):
        _identifier(dataset[field], f'dataset.{field}')
    digest = dataset['manifest_sha256']
    _require(type(digest) is str and re.fullmatch(r'[0-9a-f]{64}', digest) is not None,
             'dataset.manifest_sha256', 'expected 64 lowercase hexadecimal characters')
    _require(dataset['kind'] in ('fixture', 'benchmark'), 'dataset.kind',
             'expected fixture or benchmark')
    _require(dataset['license_review'] in ('pending', 'reviewed'),
             'dataset.license_review', 'expected pending or reviewed')
    _require(plan['split_policy'] in ('incident_group', 'application'),
             'split_policy', 'expected incident_group or application; temporal splits not implemented')
    splits = _object(plan['splits'], 'splits', {'train', 'validation', 'test'})
    incidents: set[str] = set()
    owners: dict[str, str] = {}
    application_owners: dict[str, str] = {}
    sizes: dict[str, int] = {}
    for split, entries in splits.items():
        entries = _list(entries, f'splits.{split}', maximum=10000)
        sizes[split] = len(entries)
        for entry in entries:
            row = _object(entry, f'splits.{split}[]', {
                'incident_id', 'group_id', 'application_id',
            })
            for key, item in row.items():
                _identifier(item, f'splits.{split}[].{key}')
            incident = row['incident_id']
            _require(incident not in incidents, 'splits',
                     'incident identifiers must be unique across all splits')
            incidents.add(incident)
            group = row['group_id']
            _require(group not in owners or owners[group] == split, 'splits',
                     'failure episode group overlaps train/validation/test')
            owners[group] = split
            app_id = row['application_id']
            if plan['split_policy'] == 'application':
                _require(app_id not in application_owners or application_owners[app_id] == split,
                         'splits', 'application overlaps under application-disjoint policy')
                application_owners[app_id] = split
    methods = _unique_identifiers(plan['methods'], 'methods', maximum=len(METHODS))
    _require(set(methods) <= METHODS, 'methods', 'unsupported planned comparator')
    _require({'fixed', 'availability_normalized'} <= set(methods), 'methods',
             'include fixed and availability_normalized controls')
    seeds = _list(plan['seeds'], 'seeds', maximum=100)
    _require(all(type(seed) is int and 0 <= seed <= 2**32 - 1 for seed in seeds),
             'seeds', 'expected unsigned 32-bit integers, excluding booleans')
    _require(len(set(seeds)) == len(seeds), 'seeds', 'duplicate seeds')
    budget = plan['tuning_budget_per_method']
    _require(type(budget) is int and 1 <= budget <= 10000,
             'tuning_budget_per_method', 'expected integer 1..10000 shared by all methods')
    loss_plans = _list(plan['missingness'], 'missingness', maximum=100)
    loss_ids: set[str] = set()
    has_control = False
    for loss in loss_plans:
        loss = _object(loss, 'missingness[]', {
            'id', 'kind', 'fraction', 'modalities', 'service_ids', 'stale_after_seconds',
        })
        key = _identifier(loss['id'], 'missingness[].id')
        _require(key not in loss_ids, 'missingness', 'duplicate condition identifiers')
        loss_ids.add(key)
        kind = loss['kind']
        _require(type(kind) is str and kind in {
            'none', 'random', 'service_specific', 'stale', 'correlated_outage',
        }, 'missingness[].kind', 'unsupported missingness condition')
        fraction = _fraction(loss['fraction'], 'missingness[].fraction')
        modalities = _unique_identifiers(loss['modalities'], 'missingness[].modalities', 3, 0)
        _require(set(modalities) <= MODALITIES, 'missingness[].modalities', 'unknown modality')
        services = _unique_identifiers(loss['service_ids'], 'missingness[].service_ids', 1000, 0)
        stale = loss['stale_after_seconds']
        _require(type(stale) is int and 0 <= stale <= 86400,
                 'missingness[].stale_after_seconds', 'expected integer 0..86400')
        if kind == 'none':
            _require(fraction == 0 and not modalities and not services and stale == 0,
                     'missingness[]', 'no-loss control must have no modifications')
            has_control = True
        else:
            _require(fraction > 0 and bool(modalities), 'missingness[]',
                     'loss conditions need a positive fraction and at least one modality')
            if kind in ('service_specific', 'correlated_outage'):
                minimum = 2 if kind == 'correlated_outage' else 1
                _require(len(services) >= minimum, 'missingness[]',
                         f'{kind} requires at least {minimum} target services')
            else:
                _require(not services, 'missingness[]',
                         'random and stale apply across services in version 1')
            _require((stale > 0) == (kind == 'stale'), 'missingness[]',
                     'a positive stale delay is required only for stale conditions')
    _require(has_control, 'missingness', 'include an unchanged no-loss control')
    canonical = json.dumps(plan, sort_keys=True, separators=(',', ':'), allow_nan=False)
    return {
        'status': 'valid_plan_only',
        'experiment_id': plan['experiment_id'],
        'plan_sha256': hashlib.sha256(canonical.encode('utf-8')).hexdigest(),
        'split_sizes': sizes,
        'split_group_counts': {
            split: sum(owner == split for owner in owners.values()) for split in splits
        },
        'planned_record_evaluations': sizes['test'] * len(methods) * len(seeds) * len(loss_plans),
        'warnings': [
            'No data, methods, license rights, labels or dataset hash were verified or executed.',
            'Opaque identifiers and correct group assignments still require independent review.',
            'Method names are planned comparators, not implemented algorithms.',
        ],
    }


def _reject_duplicates(pairs: list[tuple[str, Any]]) -> dict:
    obj: dict = {}
    for key, value in pairs:
        _require(key not in obj, 'json', 'duplicate object key')
        obj[key] = value
    return obj


def load_plan(path: Path) -> Any:
    """Read at most a bounded JSON file; reject ambiguous/nonstandard JSON."""
    with path.open('rb') as stream:
        raw = stream.read(MAX_PLAN_BYTES + 1)
    _require(len(raw) <= MAX_PLAN_BYTES, 'file', 'plan exceeds 2 MiB limit')
    def reject_constant(value: str) -> None:
        raise ProtocolError('json: non-finite numbers are forbidden')
    return json.loads(raw.decode('utf-8'), object_pairs_hook=_reject_duplicates,
                      parse_constant=reject_constant)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description='Validate an offline research plan; never run experiments.')
    parser.add_argument('plan', type=Path)
    args = parser.parse_args(argv)
    try:
        result = validate_plan(load_plan(args.plan))
    except (ValueError, OSError, UnicodeError, RecursionError) as error:
        # Avoid printing private file contents or a traceback on invalid plans.
        if isinstance(error, ProtocolError):
            message = str(error)
        else:
            message = 'unable to read a bounded UTF-8 JSON plan'
        print(f'Invalid plan: {message}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
