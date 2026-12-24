"""Research-boundary regressions; no datasets or external services required."""
import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path

from traceveyra.research.protocol import ProtocolError, load_plan, main, validate_plan

EXAMPLE = Path(__file__).resolve().parents[1] / 'experiments/plans/planning-fixture.json'


class TestProtocol(unittest.TestCase):
    def setUp(self):
        self.plan = load_plan(EXAMPLE)

    def test_plan_validation_never_claims_execution(self):
        result = validate_plan(self.plan)
        self.assertEqual(result['status'], 'valid_plan_only')
        self.assertEqual(result['split_sizes'], {'train': 1, 'validation': 1, 'test': 1})
        self.assertEqual(result['planned_record_evaluations'], 60)
        self.assertEqual(result['split_group_counts'], {'train': 1, 'validation': 1, 'test': 1})
        self.assertTrue(result['warnings'])

    def test_identity_independent_of_json_object_key_order(self):
        reversed_keys = dict(reversed(list(self.plan.items())))
        self.assertEqual(validate_plan(self.plan)['plan_sha256'],
                         validate_plan(reversed_keys)['plan_sha256'])
        modified = copy.deepcopy(self.plan)
        modified['seeds'] = [101]
        self.assertNotEqual(validate_plan(self.plan)['plan_sha256'],
                            validate_plan(modified)['plan_sha256'])

    def test_unknown_label_fields_rejected_at_each_boundary(self):
        for target in ('root', 'dataset', 'incident', 'loss'):
            plan = copy.deepcopy(self.plan)
            obj = {'root': plan, 'dataset': plan['dataset'],
                   'incident': plan['splits']['test'][0],
                   'loss': plan['missingness'][0]}[target]
            obj['root_cause_service'] = 'do-not-read'
            with self.subTest(target=target), self.assertRaises(ProtocolError):
                validate_plan(plan)

    def test_repeated_incident_rejected_within_and_across_splits(self):
        for split in ('train', 'validation', 'test'):
            plan = copy.deepcopy(self.plan)
            plan['splits'][split].append(copy.deepcopy(plan['splits']['train'][0]))
            with self.subTest(split=split), self.assertRaisesRegex(ProtocolError, 'unique'):
                validate_plan(plan)

    def test_group_leakage_rejected_even_with_different_incident_ids(self):
        self.plan['splits']['test'][0]['group_id'] = 'g001'
        with self.assertRaisesRegex(ProtocolError, 'group overlaps'):
            validate_plan(self.plan)

    def test_multiple_windows_from_one_group_allowed_in_same_split(self):
        row = copy.deepcopy(self.plan['splits']['train'][0])
        row['incident_id'] = 'i004'
        self.plan['splits']['train'].append(row)
        result = validate_plan(self.plan)
        self.assertEqual(result['split_sizes']['train'], 2)
        self.assertEqual(result['split_group_counts']['train'], 1)

    def test_application_disjoint_policy(self):
        self.plan['split_policy'] = 'application'
        with self.assertRaisesRegex(ProtocolError, 'application overlaps'):
            validate_plan(self.plan)
        for split in self.plan['splits']:
            self.plan['splits'][split][0]['application_id'] = split
        validate_plan(self.plan)

    def test_empty_partition_and_unsupported_temporal_policy_rejected(self):
        self.plan['splits']['test'] = []
        with self.assertRaises(ProtocolError):
            validate_plan(self.plan)
        self.plan = load_plan(EXAMPLE)
        self.plan['split_policy'] = 'temporal'
        with self.assertRaises(ProtocolError):
            validate_plan(self.plan)

    def test_unmodified_control_required(self):
        self.plan['missingness'] = self.plan['missingness'][1:]
        with self.assertRaisesRegex(ProtocolError, 'control'):
            validate_plan(self.plan)

    def test_invalid_loss_semantics(self):
        cases = [
            (0, 'fraction', 0.1),
            (1, 'fraction', float('nan')),
            (1, 'fraction', float('inf')),
            (1, 'fraction', True),
            (1, 'fraction', -0.1),
            (1, 'fraction', 1.1),
            (1, 'fraction', 10**1000),
            (1, 'modalities', ['unknown']),
            (1, 'modalities', ['logs', 'logs']),
            (1, 'service_ids', ['service-a']),
            (2, 'service_ids', []),
            (3, 'stale_after_seconds', 0),
            (4, 'service_ids', ['service-a']),
            (4, 'stale_after_seconds', 60),
        ]
        for index, field, value in cases:
            plan = copy.deepcopy(self.plan)
            plan['missingness'][index][field] = value
            with self.subTest(index=index, field=field, value=value), self.assertRaises(ProtocolError):
                validate_plan(plan)

    def test_fair_controls_and_unique_methods_required(self):
        for methods in (['quality_weighted'], ['fixed', 'fixed'],
                        ['fixed', 'availability_normalized', 'unimplemented-name']):
            self.plan['methods'] = methods
            with self.subTest(methods=methods), self.assertRaises(ProtocolError):
                validate_plan(self.plan)

    def test_invalid_seed_and_budget_types(self):
        for seeds in ([True], [1, 1], [-1], [2**32], [], [1.5]):
            plan = copy.deepcopy(self.plan)
            plan['seeds'] = seeds
            with self.subTest(seeds=seeds), self.assertRaises(ProtocolError):
                validate_plan(plan)
        for budget in (True, 0, 10001, 1.5):
            plan = copy.deepcopy(self.plan)
            plan['tuning_budget_per_method'] = budget
            with self.subTest(budget=budget), self.assertRaises(ProtocolError):
                validate_plan(plan)

    def test_paths_and_unbounded_identifiers_rejected(self):
        for identifier in ('../answer', 'C:/dataset/Payments_fault', 'https://example.com', 'x'*97):
            self.plan['splits']['test'][0]['incident_id'] = identifier
            with self.subTest(identifier=identifier), self.assertRaises(ProtocolError):
                validate_plan(self.plan)

    def test_strict_schema_version_and_dataset_hash(self):
        for version in (True, 1.0, 2):
            plan = copy.deepcopy(self.plan)
            plan['schema_version'] = version
            with self.subTest(version=version), self.assertRaises(ProtocolError):
                validate_plan(plan)
        self.plan['dataset']['manifest_sha256'] = 'not-a-digest'
        with self.assertRaises(ProtocolError):
            validate_plan(self.plan)

    def test_loader_rejects_ambiguous_and_nonstandard_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'invalid.json'
            for content in ('{"schema_version":1,"schema_version":2}', '{"fraction":NaN}',
                            '{"fraction":Infinity}'):
                path.write_text(content, encoding='utf-8')
                with self.subTest(content=content), self.assertRaises(ProtocolError):
                    load_plan(path)
            path.write_bytes(b' ' * (2 * 1024 * 1024 + 1))
            with self.assertRaisesRegex(ProtocolError, '2 MiB'):
                load_plan(path)

    def test_cli_success_and_safe_failure(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main([str(EXAMPLE)]), 0)
        self.assertEqual(json.loads(output.getvalue())['status'], 'valid_plan_only')
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'private.json'
            path.write_text('{private-telemetry-payload', encoding='utf-8')
            error = io.StringIO()
            with contextlib.redirect_stderr(error):
                self.assertEqual(main([str(path)]), 2)
            self.assertNotIn('private-telemetry-payload', error.getvalue())
            self.assertNotIn('Traceback', error.getvalue())

    def test_cli_handles_oversized_integer_and_deep_json_without_traceback(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'invalid.json'
            for content in ('{"schema_version":' + '9'*5000 + '}', '['*2000 + ']'*2000):
                path.write_text(content, encoding='utf-8')
                error = io.StringIO()
                with self.subTest(size=len(content)), contextlib.redirect_stderr(error):
                    self.assertEqual(main([str(path)]), 2)
                self.assertNotIn('Traceback', error.getvalue())


if __name__ == '__main__':
    unittest.main()
