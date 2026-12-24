"""Deterministic teaching fixtures, independent of the existing simulator."""
import argparse
from datetime import datetime, timedelta, timezone

from .models import LogRecord, MetricPoint, SpanRecord, evidence_state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--age-seconds', type=int, default=30,
                        help='Seconds after the illustrated event when we investigate')
    args = parser.parse_args()
    if not 0 <= args.age_seconds <= 86400:
        parser.error('--age-seconds must be 0..86400')
    ended = datetime(2026, 12, 24, 12, 0, tzinfo=timezone.utc)
    common = dict(project_id='learning', service_name='Payments', event_time=ended,
                  ingested_at=ended + timedelta(seconds=2), source='fixture')
    trace = 'a' * 32
    span = 'b' * 16
    log = LogRecord(**common, severity='ERROR', body='Operation exceeded its time budget',
                    trace_id=trace, span_id=span)
    metric = MetricPoint(**common, name='demo.queue.depth', value=12, unit='{item}')
    operation = SpanRecord(**common, started_at=ended - timedelta(milliseconds=180),
                           trace_id=trace, span_id=span, parent_span_id='c' * 16,
                           operation='authorize', outcome='error')
    print('TEACHING FIXTURES: illustrative values, not collected measurements.')
    print(f'Log: {log.service_name} {log.severity}: {log.body}')
    print(f'Gauge: {metric.name} = {metric.value:g} {metric.unit}')
    print(f'Span: {operation.operation} duration={operation.duration_ms:g} ms; '
          f'parent={operation.parent_span_id}')
    cutoff = ended + timedelta(seconds=args.age_seconds)
    for record in (log, metric, operation):
        print(f'{type(record).__name__}: '
              f'{evidence_state(record, as_of=cutoff, max_age=timedelta(seconds=60))}')
    print('Absent log: ' + evidence_state(None, as_of=cutoff, max_age=timedelta(seconds=60)))


if __name__ == '__main__':
    main()
