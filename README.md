# HW3: Deploying and recovering the ISSO agent

COMS E6998-019 HW3 materials for the approved ISSO project. Take your HW2 ISSO MCP agent and deploy it on Kubernetes. The agent keeps its state in Postgres, resumes after a kill, and classifies each of your three frozen query sets in full.

Read the [assignment PDF](briefs/hw3-isso.pdf). The [LaTeX source](briefs/hw3-isso.tex) contains the same assignment. This brief replaces the class HW3 brief for this submission.

Label **1 means relevant**. Label **0 means irrelevant**. Each accepted label-1 pair adds one grounded item to the evidence packet of its question.

There is no starter code. You design and write the agent, the MCP server, the Dockerfiles, and the manifests.

## Build the brief

With Tectonic installed, run:

```sh
cd briefs
tectonic hw3-isso.tex
```

The brief uses `listings`. It needs neither shell escape nor Pygments.

## Repository contents

| Path | Purpose |
| --- | --- |
| `briefs/hw3-isso.pdf` | The assignment brief |
| `briefs/hw3-isso.tex` | The brief source |
| `briefs/scan/` | The `[scan]` block for each query set, and `counts.json` with the pair counts |
| `config.schema.json` | The config contract after TOML parsing. It changes the HW2 keys for the model, `[run]`, `[checkpoint]`, `[postgres]`, and `[mcp] url`. |
| `report.schema.json` | The `report.json` and evidence-packet contracts |
| `trace.schema.json` | The contract for each line of `trace.jsonl` |
| `ledger.schema.json` | The contract for each line of the ledger export |
| `cluster/kind-config.yaml` | The staff KIND cluster. Test your stack on it before you submit. |
| `examples/` | A config, a report, a trace, a ledger, a packet, the frozen candidate lists, and two Kubernetes pattern examples |
| `tests/` | Staff checks of the schemas, the examples, the brief, and the counts |

Read the [example notes](examples/README.md) for the run that the examples show. All example values are synthetic.

| Query set | `[scan]` block | Pairs |
| --- | --- | ---: |
| `dev` | `briefs/scan/dev.toml` | 30 |
| `heldout-a` | `briefs/scan/heldout-a.toml` | 24 |
| `heldout-b` | `briefs/scan/heldout-b.toml` | 24 |

Use the prepared inputs and the manifest that your HW2 submission froze. The [HW2 ISSO repository](https://github.com/comse6998-019/hw2-isso) gives their formats. Never put labels, embeddings, or secrets in this repository or on a PVC.

## Run the staff tests

The tests use Python 3.12. They need no network. The kubectl dry runs skip when no API server answers.

```sh
python3.12 -m venv .venv
.venv/bin/pip install pytest jsonschema pyyaml
.venv/bin/pytest
```

## Test on the staff cluster

Create the staff cluster from the repository root. Deploy your stack on it before you submit.

```sh
kind create cluster --config cluster/kind-config.yaml
```

## Staff deployment steps

Your own `README.md` must tell staff how to do these steps. Give the exact commands, in order, from a fresh clone to a finished run (brief, Section "README"):

1. Build each image with `docker build`.
2. Load each image with `kind load docker-image`. The staff cluster cannot pull from a private registry.
3. Make the two Secrets, for the model key and the Postgres password. Use `kubectl create secret generic` from environment variables that staff set. Or use a Kustomize `secretGenerator` that reads a git-ignored `k8s/.env`. Never commit a Secret value.
4. Apply the manifests. Use one file with `kubectl apply -f k8s/app.yaml`, or Kustomize with `kubectl apply -k k8s/`. Staff do not accept Helm.
5. Copy the frozen prepared inputs and the manifest to the input PVC.
6. Start a run with one command that reads `HW3_RUN_ID` and applies the agent Job. Keep the Job outside the main apply, for example in `k8s/run/agent-job.yaml`. The same command writes `HW3_RUN_ID` into `[run] id` of the agent config.
7. Get `report.json`, `trace.jsonl`, the packets, and the ledger export from `/work/runs/<run_id>/` and Postgres.

The agent container runs a small init as PID 1. Your README names the command that finds the agent PID (brief, Section "How staff test the deployment").
