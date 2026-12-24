"""Small validated records for learning and the next ingestion component.

These internal records are not the full OpenTelemetry data model or an OTLP parser.
No scenario label or injected root-cause field belongs in this contract.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import math
import re
from typing import ClassVar, Literal


class TelemetryError(ValueError):
    """An observation violates the internal telemetry contract."""


def _check(condition: bool, message: str) -> None:
    if not condition:
        raise TelemetryError(message)


def _text(value: str, field: str, limit: int) -> None:
    _check(type(value) is str and 0 < len(value) <= limit and bool(value.strip()),
           f'{field} must be nonempty text of at most {limit} characters')


def _utc(value: datetime) -> datetime:
    _check(isinstance(value, datetime) and value.tzinfo is not None
           and value.utcoffset() is not None, 'timestamps must include a timezone')
    try:
        return value.astimezone(timezone.utc)
    except (OverflowError, ValueError) as error:
        raise TelemetryError('timestamp cannot be represented in UTC') from error


def _hex_id(value: str, length: int, field: str) -> None:
    _check(type(value) is str and re.fullmatch(r'[0-9a-f]{%d}' % length, value) is not None
           and value != '0' * length, f'{field} must be nonzero lowercase {length}-digit hex')


@dataclass(frozen=True, kw_only=True)
class Observation:
    """Shared identity and timing; ingested_at is the backend arrival time."""
    schema_version: ClassVar[int] = 1
    project_id: str
    service_name: str
    event_time: datetime
    ingested_at: datetime
    source: Literal['fixture', 'collected']

    def __post_init__(self):
        _text(self.project_id, 'project_id', 96)
        _text(self.service_name, 'service_name', 96)
        _check(self.source in ('fixture', 'collected'), 'source must be fixture or collected')
        object.__setattr__(self, 'event_time', _utc(self.event_time))
        object.__setattr__(self, 'ingested_at', _utc(self.ingested_at))
        # Preserve future/skewed event times for explicit quality assessment.
        # Never silently clamp clocks or infer a normal observation from bad timing.


@dataclass(frozen=True, kw_only=True)
class LogRecord(Observation):
    severity: Literal['TRACE', 'DEBUG', 'INFO', 'WARN', 'ERROR', 'FATAL']
    body: str
    trace_id: str | None = None
    span_id: str | None = None

    def __post_init__(self):
        super().__post_init__()
        _check(self.severity in ('TRACE', 'DEBUG', 'INFO', 'WARN', 'ERROR', 'FATAL'),
               'unsupported log severity')
        _text(self.body, 'body', 2048)
        if self.trace_id is not None:
            _hex_id(self.trace_id, 32, 'trace_id')
        if self.span_id is not None:
            _check(self.trace_id is not None, 'span correlation requires trace_id')
            _hex_id(self.span_id, 16, 'span_id')


@dataclass(frozen=True, kw_only=True)
class MetricPoint(Observation):
    """Scalar gauge only in v1. Counters/histograms need richer contracts."""
    name: str
    value: float
    unit: str

    def __post_init__(self):
        super().__post_init__()
        _text(self.name, 'name', 128)
        _text(self.unit, 'unit', 32)
        _check(type(self.value) in (int, float), 'metric value must be numeric, excluding bool')
        try:
            finite = math.isfinite(self.value)
        except OverflowError:
            finite = False
        _check(finite, 'metric value must be finite and representable')
        object.__setattr__(self, 'value', float(self.value))


@dataclass(frozen=True, kw_only=True)
class SpanRecord(Observation):
    """A completed operation. event_time is its end time in this internal schema."""
    started_at: datetime
    trace_id: str
    span_id: str
    operation: str
    outcome: Literal['unset', 'ok', 'error']
    parent_span_id: str | None = None

    def __post_init__(self):
        super().__post_init__()
        object.__setattr__(self, 'started_at', _utc(self.started_at))
        _check(self.started_at <= self.event_time, 'span end precedes start')
        _hex_id(self.trace_id, 32, 'trace_id')
        _hex_id(self.span_id, 16, 'span_id')
        if self.parent_span_id is not None:
            _hex_id(self.parent_span_id, 16, 'parent_span_id')
            _check(self.parent_span_id != self.span_id, 'a span cannot parent itself')
        _text(self.operation, 'operation', 128)
        _check(self.outcome in ('unset', 'ok', 'error'), 'unsupported span outcome')

    @property
    def duration_ms(self) -> float:
        return (self.event_time - self.started_at).total_seconds() * 1000


def evidence_state(record: Observation | None, *, as_of: datetime,
                   max_age: timedelta) -> str:
    """Assess one record's availability/freshness, never a service's health.

    A missing record remains unknown. End-time freshness is used for completed
    spans. Pipeline completeness, timestamp trust and graph validity need later checks.
    """
    cutoff = _utc(as_of)
    _check(isinstance(max_age, timedelta) and max_age >= timedelta(0),
           'max_age must be a nonnegative timedelta')
    if record is None:
        return 'missing'
    _check(isinstance(record, Observation), 'expected an observation or None')
    if record.ingested_at > cutoff:
        return 'not_yet_ingested'
    if record.event_time > cutoff or record.event_time > record.ingested_at:
        return 'clock_skew'
    if cutoff - record.event_time > max_age:
        return 'stale'
    return 'fresh'
