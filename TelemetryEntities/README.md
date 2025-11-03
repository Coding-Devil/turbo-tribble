# Telemetry Entities 📊

**Prefix**: `tele:`

## What's Modeled Here

Observability data emitted by network functions:
- **Metrics** — Numeric time-series (CPU, memory, throughput)
- **KPIs** — Key Performance Indicators (registration success rate, latency)
- **Alarms** — Critical/warning/info alerts
- **Logs** — Structured or unstructured log messages

## Key Classes

- `tele:Telemetry` — Base class for all observability data
- `tele:Metric` — Numeric measurements
- `tele:KPI` — Business/operational indicators
- `tele:Alarm` — Event-based alerts
- `tele:Log` — Log entries

## Properties

- `tele:emittedBy` — Links telemetry data to its source network function

## Why This Matters

You can't manage what you can't measure. This module lets you:
- Track which NF generated what metric/alarm
- Query for all telemetry from a specific site or cluster
- Build observability dashboards
- Correlate alarms with configuration or dimensioning issues

## Example

```turtle
tele:amf-reg-success-rate a tele:KPI ;
  rdfs:label "AMF Registration Success %" ;
  tele:emittedBy core:amf-bangalore-01 .
```

## Connected To

- **CoreNetworkEntities** via `tele:emittedBy` — Telemetry comes from NFs

## Future Extensions

- `tele:timestamp` — When the measurement occurred
- `tele:value` — Actual metric value
- `tele:threshold` — Alarm thresholds
- `tele:severity` — Critical/warning/info levels
