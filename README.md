<p align="center">
  <a href="https://astropulse.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://astropulse.io/images/brand/astropulse-logo-on-dark.svg">
      <img src="https://astropulse.io/images/brand/astropulse-logo-on-light.svg" alt="AstroPulse" width="240">
    </picture>
  </a>
</p>

<h1 align="center">AstroPulse Python SDK</h1>

<p align="center">
  Serve and train AI models on your own Kubernetes clusters, from Python.
</p>

<p align="center">
  <a href="https://pypi.org/project/astropulse/"><img src="https://img.shields.io/pypi/v/astropulse" alt="PyPI"></a>
  <a href="https://github.com/astropulseinc/astropulse-python/actions/workflows/ci.yml"><img src="https://github.com/astropulseinc/astropulse-python/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue" alt="Python 3.10 to 3.14">
  <a href="https://github.com/astropulseinc/astropulse-python/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License: Apache-2.0"></a>
</p>

<p align="center">
  <a href="https://astropulse.io/docs/latest/platform/python-sdk"><b>Documentation</b></a> ·
  <a href="https://astropulse.io/docs/api/">API reference</a> ·
  <a href="https://github.com/astropulseinc/astropulse-python/tree/main/examples">Examples</a> ·
  <a href="https://astropulse.io">astropulse.io</a>
</p>

---

The official Python client for the [AstroPulse Platform](https://astropulse.io). Name a model and a
GPU, and the platform runs it on a cluster you own, in AWS, Google Cloud, Azure or your own
Kubernetes.

- **Serve models.** Deploy from Hugging Face or a bucket, with autoscaling, and call the result with
  the `openai` package.
- **Train and fine-tune.** Run a built-in recipe or your own code, then serve the model it produced.
- **Run what you shipped.** Roll back, and read history, metrics and cost.
- **Decide who gets in.** Keep a model inside the cluster, or put an access policy on its endpoint.
- **Use it in automation.** Typed methods and errors, a deadline on every request, safe retries, and
  service-account keys for CI.

[Install](#install) · [Quickstart](#quickstart) · [Call the model](#call-the-model) ·
[Train a model](#train-a-model) · [Operate](#operate-what-you-deployed) · [Errors](#errors) ·
[Configuration](#configuration)

## Install

```bash
python3 -m pip install astropulse
```

Supports Python 3.10 to 3.14. If your system Python refuses with "externally-managed-environment",
install into a virtual environment.

Create an API key in the [console](https://astropulse.io) under **Organization settings → API Keys**,
and export it:

```bash
export ASTROPULSE_API_KEY=...
```

For CI and anything long-running, use a [service account](#service-accounts) key instead.

## Quickstart

You need:

- A cluster on the platform: [create one](https://astropulse.io/docs/latest/platform/cluster/deploy) or
  [register one you already run](https://astropulse.io/docs/latest/platform/cluster-pipeline/cluster-registration).
  It needs the [Certificates](https://astropulse.io/docs/latest/platform/cluster-pipeline/add-ons/cert-manager) and
  [Model Serving](https://astropulse.io/docs/latest/platform/cluster-pipeline/add-ons/model-serving) add-ons and, for this
  example, a pool that offers an L4 GPU.
- An [application profile](https://astropulse.io/docs/latest/platform/application-pipeline/application-profile),
  `prod-inference` here: the cluster and resource tier the model runs on.

This deploys a model that only workloads in the cluster can call:

```python
from astropulse import Client
from astropulse.models import (
    ApplicationManifest, ApplicationRequest, ApplicationSource,
    Model, ModelAccelerator, ModelGPU, ModelResources, ModelScaling,
)

ap = Client()  # reads ASTROPULSE_API_KEY

ap.applications.deploy_application(
    ApplicationManifest(
        api_version="platform.astropulse.io/v1",
        kind="Application",
        spec=ApplicationRequest(
            name="qwen-chat",
            profile_name="prod-inference",
            source=ApplicationSource(
                type="Model",
                model=Model(
                    uri="hf://Qwen/Qwen3-8B",
                    resources=ModelResources(
                        accelerator=ModelAccelerator(gpu=ModelGPU(model="l4", count_per_replica=1)),
                    ),
                    scaling=ModelScaling(min_replicas=1, max_replicas=4),
                ),
            ),
        ),
    )
)

application = ap.wait_until_serving("qwen-chat")
print(application.model.internal_endpoint)
```

`wait_until_serving` blocks until the new revision is serving. It raises `DeploymentFailed` or
`WaitTimeout` if it can't get there. To check a deploy without starting it, pass `dry_run=True` to
`deploy_application`.

### Expose it outside the cluster

Add `external_access` to the `ApplicationRequest`, with a [domain](https://astropulse.io/docs/latest/platform/custom-domains/overview)
you have verified and an [access policy](https://astropulse.io/docs/latest/platform/access-policies/overview)
that says who may call the endpoint. The cluster also needs the
[Gateway](https://astropulse.io/docs/latest/platform/cluster-pipeline/add-ons/gateway) add-on.

```python
from astropulse.models import EndpointAccessPolicyReference, ExternalAccess

external_access = ExternalAccess(
    domain="example.com",
    access_policy_ref=EndpointAccessPolicyReference(name="partner-keys"),
)
```

The address is then `application.model.external_endpoint`.

## Call the model

The endpoint speaks the OpenAI API, so use the `openai` package (`python3 -m pip install openai`).
From a workload in the same cluster:

```python
from openai import OpenAI

chat = OpenAI(base_url=application.model.internal_endpoint, api_key="unused")
answer = chat.chat.completions.create(
    model=application.model.served_model_name,
    messages=[{"role": "user", "content": "hello"}],
)
print(answer.choices[0].message.content)
```

From outside, use `external_endpoint` and a key from the endpoint's access policy as `api_key`. That
is a different key from `ASTROPULSE_API_KEY`.

Always send `served_model_name` as the model. The runtime does not answer to the Hugging Face
repository name.

## Train a model

Fine-tune an open model with a built-in recipe. You need:

- A cluster with a GPU node and the
  [Model Training](https://astropulse.io/docs/latest/platform/cluster-pipeline/add-ons/model-training) add-on, with its
  workspace storage set.
- An application profile for that cluster, `gpu-training` here.

The base model and dataset are public, and the recipe sizes the run:

```python
from astropulse.models import Training, TrainingInput, TrainingRunRecipe

ap.applications.deploy_application(
    ApplicationManifest(
        api_version="platform.astropulse.io/v1",
        kind="Application",
        spec=ApplicationRequest(
            name="chat-sft",
            profile_name="gpu-training",
            source=ApplicationSource(
                type="Training",
                training=Training(
                    type="Recipe",
                    recipe=TrainingRunRecipe(name="astro-sft", settings={"epochs": "2"}),
                    base_model=TrainingInput(uri="hf://Qwen/Qwen3-0.6B"),
                    dataset=TrainingInput(
                        uri="hf://HuggingFaceTB/everyday-conversations-llama3.1-2k"
                    ),
                ),
            ),
        ),
    )
)

run = ap.applications.get_application("chat-sft").data.run
if run:  # None until the platform has a run to report
    for condition in run.conditions or []:
        print(condition.type.value, condition.status.value)
```

A training run ends rather than serves, so read its `run` instead of calling `wait_until_serving`.
The conditions are `Admitted`, `Running`, `Succeeded` and `Failed`, each `Unknown` until the cluster
reports the run. `cancel_application("chat-sft")` stops it and `rerun_application("chat-sft")` starts it again.

Once it succeeds, serve what it saved by naming the run in place of a `uri`. The run's workspace
must be on Shared storage, or Model Training must publish its models to a bucket, and the cluster that
serves it needs the Certificates and Model Serving add-ons.

```python
from astropulse.models import ModelFromRun

model = Model(from_run=ModelFromRun(application="chat-sft", version="v1"))
```

See [training](https://astropulse.io/docs/latest/platform/application-pipeline/application-resource/source/training)
for your own code, more GPUs and nodes, and checkpoints, and
[serving a run](https://astropulse.io/docs/latest/platform/application-pipeline/application-resource/source/training/serving)
for the storage choices.

## Operate what you deployed

```python
from astropulse.models import ApplicationRollbackRequest

metrics = ap.applications.get_application_metrics_series("qwen-chat", window="1h").data
if metrics.inference_summary:
    print(metrics.inference_summary.requests_per_second)

cost = ap.applications.get_application_cost_summary("qwen-chat", window="7d").data
for total in cost.costs or []:
    print(total.amount, total.currency)

ap.applications.rollback_application(
    "qwen-chat",
    application_rollback_request=ApplicationRollbackRequest(to_version="v1"),
)
```

`list_application_history` lists the versions you can go back to. Cost needs the
[cost visibility](https://astropulse.io/docs/latest/platform/cluster-pipeline/add-ons/cost-visibility) add-on.

## Errors

```python
from astropulse import AstroPulseError, NotFoundException

try:
    ap.applications.get_application("qwen-chat")
except NotFoundException as error:
    print(error.data.code.value)  # NotFound: branch on this, not on the message
    print(error.data.trace_id)    # include this in a support request
except AstroPulseError as error:
    print(error)                  # anything else the package raises
```

Every error the platform, the network or the SDK's own setup causes derives from
`AstroPulseError`:

| Error                                         | When                                                                     |
| --------------------------------------------- | ------------------------------------------------------------------------ |
| `ApiException` and its per-status subclasses  | The platform answered with an error.                                     |
| `ApiConnectionError`                          | The request got no answer: the host refused it, or the connection broke. |
| `ApiTimeoutError` (also a `TimeoutError`)     | The platform did not answer within the client's `timeout`.               |
| `ApiValueError`, `ApiTypeError`, ...          | The SDK could not build the request, such as no API key being found.     |
| `DeploymentFailed`, `WaitTimeout`             | `wait_until_serving` saw a failed deploy, or ran out of time.            |

A programming error is not one of these, so `except AstroPulseError` never hides a bug. Arguments
that conflict or are out of range raise the builtin `TypeError` or `ValueError`. The generated
methods validate their arguments and raise `pydantic.ValidationError`, which is a `ValueError`.

## Configuration

```python
ap = Client(timeout=(5, 30), retries=None)
```

| Option     | Default                     | Notes                                                                     |
| ---------- | --------------------------- | ------------------------------------------------------------------------- |
| `api_key`  | `$ASTROPULSE_API_KEY`       |                                                                           |
| `base_url` | `https://api.astropulse.io` | Or `$ASTROPULSE_API_ENDPOINT`.                                            |
| `timeout`  | `(10, 60)`                  | Connect and read seconds; `None` for no deadline.                         |
| `retries`  | `3`                         | Retries `429` and `5xx` and honours `Retry-After`. `POST` is never retried. |

A `Client` is thread-safe and meant to be reused for the life of the process.

The host defaults to `https://api.astropulse.io`. To point at another one — a local stack, say —
pass `base_url=...`, or set `ASTROPULSE_API_ENDPOINT`, the same variable
[astroctl](https://astropulse.io/docs/latest/cli/astroctl), the platform's CLI, reads. `base_url` wins when both are set.

## Service accounts

For CI and long-running integrations, use an organization-owned service-account key: set
`ASTROPULSE_API_KEY` to it and use `Client()` as usual. The key belongs to the organization, so it
keeps working when the person who created it leaves.

An organization admin or owner manages accounts with `ap.service_accounts`: create the account,
issue a key, and store the returned secret in your secret manager (it is returned only once).
Viewer accounts can read, editor accounts can deploy applications, and admin accounts can also
administer clusters; no service account can manage credentials or ownership. Rotate by issuing a
replacement key, switching your integration over, then revoking the old key. Archiving an account
disables all its keys. See the
[service-account guide](https://astropulse.io/docs/latest/platform/organization/service-accounts) and the
[API reference](https://github.com/astropulseinc/astropulse-python/blob/main/docs/ServiceAccountsApi.md).

## The rest of the platform

Clusters, application profiles, domains, add-ons, cloud accounts, access policies, integrations,
API keys, service accounts and audit are all on the same client:

```python
for cluster in ap.clusters.list_clusters().data or []:
    print(cluster.cluster_name, cluster.state.value if cluster.state else "")
```

Every method and type is generated from the platform's OpenAPI document, so the
[API reference](https://astropulse.io/docs/api/) and the Python call match. Each one has a page under
[docs/](https://github.com/astropulseinc/astropulse-python/tree/main/docs). If you type-check your
code, enable pydantic's mypy plugin (`plugins = ["pydantic.mypy"]`).

The [examples](https://github.com/astropulseinc/astropulse-python/tree/main/examples) are complete
programs. Install what they need with `python3 -m pip install "astropulse[examples]"`.

## Versions

The package version is the API version it was generated from: 1.0.7 is API v1.0.7. See the
[changelog](https://github.com/astropulseinc/astropulse-python/blob/main/CHANGELOG.md).

## Enum values

Every enum member carries the display name and meaning the API document publishes for it, so a
client shows the platform's words instead of mapping codes itself:

```python
from astropulse.models import ApplicationStatus

ApplicationStatus.Running.label                # "Running"
ApplicationStatus.Running.description          # what the state means
ApplicationStatus.label_for("DeleteFailed")    # the same lookup, from a raw value
```

The API can add enum values at any time. A value this version does not list still parses, keeping
the string it was sent, and its `label` and `description` are `None`.

## Support

- Documentation: [astropulse.io/docs](https://astropulse.io/docs)
- Bugs and feature requests: [GitHub issues](https://github.com/astropulseinc/astropulse-python/issues)
- Security: see [SECURITY.md](https://github.com/astropulseinc/astropulse-python/blob/main/SECURITY.md)

## Contributing

This SDK is generated from the platform's API document. See [CONTRIBUTING.md](https://github.com/astropulseinc/astropulse-python/blob/main/CONTRIBUTING.md)
for how to regenerate it and what is safe to edit by hand.

## License

[Apache-2.0](https://github.com/astropulseinc/astropulse-python/blob/main/LICENSE) © AstroPulse
