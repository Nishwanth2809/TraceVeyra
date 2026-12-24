# Lesson 1: logs, metrics, traces and our first telemetry contract

Goal: explain the three signals using TraceVeyra, then follow a small working implementation. Prerequisites: basic Python classes and your existing TypeScript/Node knowledge. No new packages are required. Sources checked 2026-12-24; teaching values below are illustrative, not benchmark measurements.

## 1. Start with one checkout

The current `services.mjs` starts three loopback HTTP servers in one Node process. Checkout calls Payments, waits for its response, then calls Activation if Payments succeeded. If Payments fails, Activation is skipped. If Activation fails, the mock charge has already happened but access stays locked. These are simulated outcomes, not real payment transactions.

```mermaid
flowchart LR
  User[Simulated purchase] --> Checkout
  Checkout -->|first call| Payments
  Checkout -->|second call, only after payment success| Activation
```

When Payments returns 503, Checkout returns 502. Two errors do not mean two independent root causes: a caller can reflect its callee's failure. Real incident diagnosis needs enough evidence to separate local failures from propagated symptoms.

## 2. Logs: observations of events

A log records something that happened, often with time, service identity, severity and a message. Structured fields let us filter consistently rather than parse arbitrary sentences. The prototype's `log` field stores an error message such as `Local operation exceeded its time budget`; the UI displays it. It currently lacks a separate event timestamp, severity and standardized trace correlation.

Our new `LogRecord` supplies those fields. An ERROR severity reports an observed condition; it does not certify that the emitting service is the root cause. The absence of a log could mean no event, disabled logging, filtering or collection loss. Logs can also contain secrets, so ingestion needs redaction before persistence. The internal model's bounded body is not a redactor. [Official log concepts](https://opentelemetry.io/docs/concepts/signals/logs/).

## 3. Metrics: numerical measurements across time

A metric identifies what is measured and its unit. Measurements associated with the same metric/attributes form a time series. A gauge reports a current value, such as queue depth or memory usage. A monotonic counter accumulates occurrences, such as completed requests; reset-aware changes over time produce a rate. A histogram summarizes the distribution of observations, such as request durations, and supports estimated percentiles.

For example, 100 requests during ten seconds means 10 requests/second for that interval. One request taking 180 ms is an individual duration. Aggregating many such durations gives latency statistics. Average latency can conceal a slow tail, which motivates p95/p99. Rates and percentiles need stated windows and sufficient samples.

The starter records individual durations and statuses; it has no independent metrics pipeline, resource measurements or periodic aggregation. Calling these separate independent modalities would overstate what is implemented. Our first `MetricPoint` supports scalar gauges only. Counters need temporality/reset semantics; histograms need buckets/count/sum and belong to a later contract extension. Per-request IDs should not become metric labels: their high cardinality creates many time series. [Official metric concepts](https://opentelemetry.io/docs/concepts/signals/metrics/).

## 4. Traces: connected operations

A trace groups spans belonging to an execution, often one request. A span represents an operation with start/end times, its identity and optional parent. A shared trace ID connects operations; span IDs identify individual operations. Context propagation carries correlation between processes, commonly through HTTP headers. These relationships help explain where a request spent time and how errors propagated. [Official trace concepts](https://opentelemetry.io/docs/concepts/signals/traces/).

The prototype's array called `spans` contains names, HTTP statuses, total durations, own durations and messages. It passes `x-request-id`, but it does not implement OpenTelemetry context propagation or record actual trace/span/parent IDs and absolute start/end timestamps. Knowing the simulator's source lets us understand its sequence; it does not turn its output into full distributed tracing.

Total Checkout duration includes waiting for children. Its current own-time calculation subtracts child durations and assumes sequential calls. Parallel or overlapping child spans require interval-union accounting; summing overlapping durations can subtract time twice. Our first SpanRecord computes total duration only and does not claim correct exclusive time.

## 5. Build the shared envelope

Open `traceveyra/telemetry/models.py`. `Observation` holds project_id, service_name, event_time, ingested_at and source. The version is a class-level constant. These shared fields make observations attributable and timestamp-aware before we build ingestion or ML features.

In TypeScript, an interface describes a shape to the compiler, but does not automatically validate incoming JSON at runtime. Python annotations have a similar limitation. `@dataclass` generates a constructor; our `__post_init__` explicitly checks runtime constraints. `frozen=True` prevents ordinary field reassignment, helping preserve evidence. `kw_only=True` makes construction name each argument rather than rely on positional order.

The three subclasses add signal-specific fields:

| Class | New fields | Current checks |
|---|---|---|
| LogRecord | severity, body, optional trace/span IDs | Bounded text; recognized severity; valid IDs; span correlation requires a trace ID |
| MetricPoint | name, value, unit | Bounded identity/unit; finite numeric scalar; bool is rejected even though Python treats bool as an int subtype |
| SpanRecord | started_at, trace/span/parent IDs, operation, outcome | End not before start; nonzero bounded hex IDs; no self-parent; duration derived from timestamps |

The internal span schema uses event_time for its end/completion time. Python datetime has microsecond precision. This is a documented internal subset, not an OTLP wire format or the complete OTel model. Constructor shape rejects undeclared scenario fields, but arbitrary text can still encode answers: this does not prove label isolation.

## 6. Make time explicit

Event time is when an event happened. Ingestion time is when our backend received it. Consider event 12:00:00, ingestion 12:00:02, diagnosis cutoff 12:00:01. That diagnosis cannot use the record, even if we load the full archive later. `evidence_state` enforces that declared as-of boundary before assessing age.

Timezone-naive values are rejected because their UTC meaning is ambiguous. Aware timestamps are normalized to UTC. Skewed timestamps are preserved and flagged instead of silently corrected. Extreme timestamps that cannot fit in UTC are rejected. Ingestion must eventually stamp arrival time server-side; the current Python constructor only checks caller declarations, so it cannot establish trustworthy arrival provenance.

| State | Meaning for this record |
|---|---|
| missing | No record supplied; this alone cannot distinguish uncalled service, no emitted event and collection loss |
| not_yet_ingested | Arrival is later than the diagnosis cutoff |
| clock_skew | Event claims to occur after arrival or the cutoff |
| stale | Available, but older than max_age |
| fresh | Available, with no detected skew and age within the policy |

The boundary is inclusive: age exactly equal to max_age is fresh. This teaching policy flags any negative transport delay conservatively; production clock tolerance still needs design. For a completed span, freshness is measured from its end. A fresh error is still an error; freshness says nothing about service health. The function is one quality feature, not a reliability score or completeness detector.

## 7. Run the working lesson

From the project root:

```powershell
python -m traceveyra.telemetry.lesson
python -m traceveyra.telemetry.lesson --age-seconds 120
python -m traceveyra.telemetry.lesson --age-seconds 1
python -m unittest tests.test_telemetry -v
```

Use `.\.venv-research\Scripts\python.exe` instead of `python` for the isolated, dependency-free environment. The fixture uses event time 12:00:00, ingestion two seconds later and maximum age 60 seconds. The default investigation age is 30 seconds: all supplied records are fresh. At 120 seconds they are stale. At one second they have not arrived. The absent log remains missing in every case. The log and span share IDs so you can see correlation; the queue-depth gauge is independent illustrative data, not measured by services.mjs.

Read code in this order: Observation, LogRecord, MetricPoint, SpanRecord, evidence_state, then lesson.py. No collector, database or web server participates. These small pure components are easy to test; later a Pydantic ingestion boundary can decode JSON into them. Validation then belongs at both transport and domain boundaries.

## 8. Verify and practice

Eleven telemetry tests cover legitimate zero values, invalid numbers, timestamp offsets/skew, late arrival, freshness boundaries, span order, correlation IDs and undeclared fields. The integrated suite passes 32 tests. Independent review found the UTC-overflow edge case and its regression is included. These are contract tests; they do not establish real OTel interoperability or end-to-end collection.

Try the age argument at 2, 60 and 61 seconds. Predict each state first, then check it. In a scratch Python example, try changing the metric to value=0, then None. Zero is a valid gauge reading; None requires an absent-observation representation rather than a fake numeric value. Keep the source lesson fixture unchanged unless you intend to extend it.

Teach-back prompts: Why can Checkout report an error when Payments failed? Why might Activation have no span? Why can't a log arriving tomorrow improve yesterday's historical diagnosis? Why does fresh not mean healthy? Why should a request ID appear in trace/log correlation rather than metric labels?

Industry relevance: SRE dashboards use metrics to spot broad symptoms, traces to follow affected request paths and logs to inspect local detail. TraceVeyra will combine their evidence while preserving quality and uncertainty. Our next implementation lesson is a bounded ingestion boundary that stamps arrival times and accepts validated observations; real SDK/Collector integration follows. Later checks must verify graph consistency, project isolation, redaction, provenance, sample sufficiency and missingness against expectations.
