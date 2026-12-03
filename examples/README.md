# ISSO HW3 format examples

These files show the HW3 contracts for the ISSO agent. All counters, timestamps, labels, and events are synthetic. They are not measured results, and the labels are not ground truth.

| File | What it shows |
| --- | --- |
| `config.example.toml` | A valid `dev` config. The model URL and name are placeholders. The key and password fields name environment variables. |
| `report.example.json` | A cut-down `dev` run with 3 rows, so `scan.alert_count` is 3. A real `dev` run has 30 rows. |
| `trace.example.jsonl` | One run with one kill during a model call, then a resume. |
| `ledger.example.jsonl` | The ledger export of the same run. `call-0002` is open, because the kill came during that call. |
| `evidence.example.json` | The final packet `/work/runs/run-001/evidence/dev-q07.json` of the same run. |
| `candidates.*.example.json` | The frozen candidate lists, copied from `hw2-isso`. They fix the IDs, the counts, and the row order. |
| `k8s/statefulset.example.yaml` | A StatefulSet with a headless Service and `volumeClaimTemplates`. It is not the HW3 stack. |
| `k8s/job-init.example.yaml` | A Job with an init container that waits for a port. It is not the HW3 stack. |

## The run in the examples

The trace, the ledger, the report, and the packet show one run, `run-001`.

1. Attempt 1 starts. The host lists the tools and restores the packets of the run. No packet has an item yet.
2. The model reads `about-your-visa::7`. The kill comes during the next model call, `call-0002`.
3. Attempt 2 starts. The host lists the tools again and restores the packets from the accepted state in Postgres.
4. The model classifies the pair as label 1. The runtime routes the pair to the evidence stage. The runtime accepts one packet item, and the server writes it.
5. The reply for `dev-q01::applying-your-i-20ds-2019::1` has no valid label, so that row has status `error`.
6. The accrued charge then reaches `budget.max_tokens`. The runtime starts no more calls, and the last row has status `budget_exhausted`.

The charge is 8000 tokens: 7200 input and 800 output. That sum equals `budget.used_tokens` and the sum over the `call_finished` rows. The open row has no charge and no `model_call` event.

## Tool names

The tool names come from the `hw2-isso` example trace. Your host discovers your own names through `tools/list`. `restore_packets` is a host-only control, as `set_alert` is in HW2. It never appears in the discovery list, and the dispatcher refuses a model request for it.

Its `packets` argument carries the accepted items of each packet. In both attempts of the example, no item is accepted yet, so the map is empty. The trace marks its events with `host_only: true`, an extra field.

## Hashes

The report echoes the corpus hash and the manifest hash of the `hw2-isso` example. Your report echoes the hash of your own frozen HW2 manifest.
