# fixture-catalog

Deterministic evaluation fixtures for the **potato box** knowledge workspace.

Every record is generated from a fixed seed so a benchmark run is reproducible on any
machine. Records are append-only: a change to one record is a reviewable diff, and the
catalog is validated in CI before merge.

## Layout

```
records/rec-XXXXXX-<nonce>.json   one generated record per file
schema/record.schema.json         JSON Schema for a record
tools/validate.py                 schema + digest check used by CI
```

## Record shape

| field | type | meaning |
| --- | --- | --- |
| `record_id` | string | stable id, `rec-` + zero padded index |
| `phase` | enum | ingest / normalize / index / retrieve / rerank / evaluate / archive |
| `metric` | enum | metric under observation |
| `value` | number | measured value in the fixture window |
| `sample_size` | integer | number of samples in the window |
| `digest` | string | sha256 of the seed material, used to detect drift |
| `window` | object | `start` date and `span_hours` |

## Why this exists

The workspace benchmark needs inputs whose provenance is auditable. A record can be
recomputed from its seed and compared by digest, so a failing run can be attributed to
the pipeline rather than to the data.

## Validation

```bash
python tools/validate.py records/
```

CI runs the same command on every pull request.
