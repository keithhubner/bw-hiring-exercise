# Exercises

These exercises cover the work the Self-Host Orchestration & Tooling (SHOT) team does every week:
building container images, running them with Docker Compose, standing up Kubernetes, and
maintaining Helm charts.

**This is not a knowledge test.** Use documentation, articles, videos and AI tools, just as you
would at work. If you use AI tools, tell us where in `DECISIONS.md` (exercise 5) and what you
checked yourself.

**Time:** aim for about **4 hours**. You don't have to finish everything. A partial submission
with clear notes on what you'd do next is better than a rushed complete one. The stretch goals are
optional, and you don't need them for a strong submission.

**What happens next:** in the team interview we'll walk through your submission together and talk
about the choices you made.

All paths below are relative to `roles/SHOT/`.

## 1. Dockerfile

Container images are the building blocks of our self-host stack. Write a Dockerfile for the
provided application.

### Exercise 1: Acceptance criteria

- `Dockerfile` in `roles/SHOT/`.
- It uses a `python:3.12-slim` base image.
- The container listens on port `8080`.
- The container does not run as root.
- `/version` returns the version from `version.json`.

### Exercise 1: Validation

```bash
docker build -t bw-shot-exercise roles/SHOT
docker run --rm -e BW_MESSAGE='hey' -p 8080:8080 bw-shot-exercise

curl http://localhost:8080/          # {"message":"Hi from Bitwarden!"}
curl http://localhost:8080/custom    # {"message":"hey"}
curl http://localhost:8080/version   # {"version":"0.1.0"}
```

## 2. Docker Compose

Our self-host stack uses Docker Compose to run the Bitwarden containers on customers' VMs. Write a
compose file that runs the image from exercise 1 behind an nginx reverse proxy.

### Exercise 2: Acceptance criteria

- A compose file (`compose.yaml` or `docker-compose.yml`) in `roles/SHOT/`.
- A service named `app` that builds the image `bw-shot-exercise` from the exercise 1 Dockerfile.
- An nginx service in front of `app`, published on host port `8081`.
- `app` is reachable **only** through nginx. It publishes no ports on the host.
- The custom message is set in the compose configuration.

### Exercise 2: Validation

```bash
docker compose -f roles/SHOT/compose.yaml up -d --build

curl http://localhost:8081/          # {"message":"Hi from Bitwarden!"}
curl http://localhost:8081/custom    # {"message":"<your configured message>"}
curl http://localhost:8080/          # fails: app is not published on the host
```

## 3. Kubernetes cluster

Create a Kubernetes cluster for exercise 4. Use any tool you like, for example:

- [KIND](https://kind.sigs.k8s.io/) or [Minikube](https://minikube.sigs.k8s.io/) for a local
  cluster.
- [Terraform](https://developer.hashicorp.com/terraform) or [Pulumi](https://www.pulumi.com/) for
  a managed cluster (we run on Azure, so AKS is welcome but not required).

If you use a cloud provider, don't leave the cluster running for us. We won't need access to it,
and we don't expect you to spend money on this exercise.

### Exercise 3: Acceptance criteria

- The cluster is **reproducible**: someone else can create the same cluster from the files in
  `roles/SHOT/kubernetes/` by following `roles/SHOT/kubernetes/README.md`.
- The cluster has an ingress controller (or Gateway API implementation) that exercise 4 can use,
  installed as part of the documented steps.
- Scripts and IaC files are in `roles/SHOT/kubernetes/`.

## 4. Helm chart

SHOT maintains the official Bitwarden Helm charts. Write a chart that deploys the image from
exercise 1.

Your cluster needs to be able to pull the image. Load it into a local cluster (for example
`kind load docker-image bw-shot-exercise` or `minikube image load bw-shot-exercise`) or push it to
a registry. Say which you did in the chart's README.

### Exercise 4: Acceptance criteria

The chart is in `roles/SHOT/kubernetes/helm-chart/` and has:

- A Deployment of the app, with a configurable image repository and tag.
- A Service, and an Ingress (or HTTPRoute) to it, with a configurable hostname and TLS.
- A values file that configures the chart, including the custom message the app returns.
- Liveness and readiness probes, resource requests and limits, and a securityContext that runs the
  app as non-root.
- Tests for the chart. A `helm test` hook or [helm-unittest](https://github.com/helm-unittest/helm-unittest)
  are both fine. Say in the chart's README how to run them.
- A short README covering the values and how to install the chart.
- `helm lint` passes.

### Exercise 4: Validation

```bash
helm lint roles/SHOT/kubernetes/helm-chart
helm install bw-shot-exercise roles/SHOT/kubernetes/helm-chart --set <your message value>='hey'
# Run your chart tests (helm test bw-shot-exercise, or helm unittest)

curl http://<your hostname>/custom   # {"message":"hey"}
```

## 5. Decisions

Add `DECISIONS.md` to `roles/SHOT/`. Keep it to about one page:

- The main choices you made and why: base image, cluster tool, ingress, how the chart is
  configured.
- What you would change before running this in production.
- What you'd do with more time, and anything you didn't finish.
- Where you used AI tools, if you did.

## Stretch goals (optional)

Pick any or none:

- **CI:** a GitHub Actions workflow that runs the unit tests, builds the image, and lints and tests
  the chart.
- **GitOps:** deploy the chart with Argo CD or Flux. Put the manifests in
  `roles/SHOT/kubernetes/gitops/`.
- **App change:** add a `/healthz` endpoint with a unit test, and use it in the chart's probes.
