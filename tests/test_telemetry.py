"""Behavior checks for the first normalized telemetry contract."""
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timedelta, timezone
import unittest

from traceveyra.telemetry.models import (
    LogRecord, MetricPoint, SpanRecord, TelemetryError, evidence_state,
)


class TestTelemetry(unittest.TestCase):
    def setUp(self):
        self.time = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)
        self.common = dict(project_id='learning', service_name='Payments',
                           event_time=self.time, ingested_at=self.time + timedelta(seconds=2),
                           source='fixture')

    def log(self, **fields):
        return LogRecord(**(self.common | dict(severity='ERROR', body='Operation failed') | fields))

    def span(self, **fields):
        return SpanRecord(**(self.common | dict(
            started_at=self.time - timedelta(milliseconds=180), trace_id='a'*32,
            span_id='b'*16, parent_span_id='c'*16, operation='authorize', outcome='error',
        ) | fields))

    def test_log_correlation_and_immutable_record(self):
        record = self.log(trace_id='a'*32, span_id='b'*16)
        self.assertEqual(record.trace_id, 'a'*32)
        with self.assertRaises(FrozenInstanceError):
            record.body = 'rewritten'

    def test_unknown_scenario_field_is_not_in_contract(self):
        with self.assertRaises(TypeError):
            self.log(injected_root_cause='Payments')

    def test_timezone_required_and_equivalent_offsets_normalized(self):
        for field in ('event_time', 'ingested_at'):
            with self.subTest(field=field), self.assertRaises(TelemetryError):
                self.log(**{field: self.time.replace(tzinfo=None)})
        offset_time = self.time.astimezone(timezone(timedelta(hours=5, minutes=30)))
        record = self.log(event_time=offset_time)
        self.assertEqual(record.event_time, self.time)
        self.assertIs(record.event_time.tzinfo, timezone.utc)

    def test_missing_and_late_records_are_not_available(self):
        cutoff = self.time + timedelta(seconds=1)
        self.assertEqual(evidence_state(None, as_of=cutoff, max_age=timedelta(seconds=60)), 'missing')
        self.assertEqual(evidence_state(self.log(), as_of=cutoff,
                                        max_age=timedelta(seconds=60)), 'not_yet_ingested')

    def test_unrepresentable_utc_timestamp_is_a_validation_error(self):
        extremes = (datetime.min.replace(tzinfo=timezone(timedelta(hours=14))),
                    datetime.max.replace(tzinfo=timezone(timedelta(hours=-12))))
        for value in extremes:
            with self.subTest(year=value.year), self.assertRaisesRegex(TelemetryError, 'represented'):
                self.log(event_time=value)

    def test_freshness_boundary_and_stale_arrival(self):
        record = self.log()
        for age, expected in ((2, 'fresh'), (60, 'fresh'), (61, 'stale')):
            with self.subTest(age=age):
                self.assertEqual(evidence_state(record, as_of=self.time + timedelta(seconds=age),
                                                max_age=timedelta(seconds=60)), expected)
        late = replace(record, ingested_at=self.time + timedelta(seconds=120))
        self.assertEqual(evidence_state(late, as_of=late.ingested_at,
                                        max_age=timedelta(seconds=60)), 'stale')

    def test_clock_skew_is_preserved_and_explicit(self):
        record = self.log(event_time=self.time + timedelta(seconds=5))
        self.assertEqual(record.event_time, self.time + timedelta(seconds=5))
        self.assertEqual(evidence_state(record, as_of=self.time + timedelta(seconds=10),
                                        max_age=timedelta(seconds=60)), 'clock_skew')

    def test_completed_span_duration_and_parent(self):
        record = self.span()
        self.assertAlmostEqual(record.duration_ms, 180)
        self.assertEqual(record.parent_span_id, 'c'*16)
        self.assertEqual(self.span(parent_span_id=None).duration_ms, record.duration_ms)
        with self.assertRaises(TelemetryError):
            self.span(parent_span_id='b'*16)
        with self.assertRaises(TelemetryError):
            self.span(started_at=self.time + timedelta(seconds=1))

    def test_correlation_ids_validated(self):
        for value in ('0'*32, 'a'*31, 'z'*32, 123):
            with self.subTest(value=value), self.assertRaises(TelemetryError):
                self.span(trace_id=value)
        with self.assertRaises(TelemetryError):
            self.log(span_id='b'*16)
        with self.assertRaises(TelemetryError):
            self.log(trace_id='a'*32, span_id='0'*16)

    def test_finite_scalar_gauges_and_legitimate_zero(self):
        record = MetricPoint(**self.common, name='demo.queue.depth', value=0, unit='{item}')
        self.assertEqual(record.value, 0.0)
        for value in (None, True, '12', float('nan'), float('inf'), 10**1000):
            with self.subTest(value_type=type(value).__name__), self.assertRaises(TelemetryError):
                replace(record, value=value)

    def test_invalid_metadata_and_evidence_policy_rejected(self):
        for fields in (dict(body=' '), dict(body='x'*2049), dict(severity='UNKNOWN'),
                       dict(source='injected'), dict(service_name='')):
            with self.subTest(fields=list(fields)), self.assertRaises(TelemetryError):
                self.log(**fields)
        with self.assertRaises(TelemetryError):
            evidence_state(self.log(), as_of=self.time, max_age=timedelta(seconds=-1))
        with self.assertRaises(TelemetryError):
            evidence_state(self.log(), as_of=self.time.replace(tzinfo=None), max_age=timedelta(0))


if __name__ == '__main__':
    unittest.main()
