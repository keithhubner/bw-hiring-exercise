# SHOT take-home exercise

The take-home exercise for **Senior Software Engineer, Self-Host Orchestration** on Bitwarden's
Self-Host Orchestration & Tooling (SHOT) team.

## Overview

The exercises are in [`exercises/README.md`](exercises/README.md):

1. Write a Dockerfile for a small Python API.
2. Run it behind nginx with Docker Compose.
3. Create a reproducible Kubernetes cluster.
4. Write a Helm chart for the API.
5. Write a short note on the decisions you made.

Plan on about 4 hours. Use any documentation or tools you like, AI included. This is not a
knowledge test.

## Getting started

**Please don't fork this repository.** Forks of a public repository are public, so other
candidates could see your work. Instead:

1. Create a new **private** repository on GitHub.
2. Clone this repository and push it to your private one:

   ```bash
   git clone https://github.com/keithhubner/bw-hiring-exercise.git
   cd bw-hiring-exercise
   git remote set-url origin https://github.com/<you>/<your-private-repo>.git
   git push -u origin main
   ```

3. Work through the exercises, committing as you go. We read the commit history too.
4. When you're done, invite the reviewers your recruiter gives you as collaborators on the
   private repository, and let your recruiter know.

---

## Requirements

- Docker (with Docker Compose)
- `kubectl` and Helm
- A way to create a Kubernetes cluster (for example KIND, Minikube, or a cloud account)
- Python 3.12 and pipenv, to run the app and its tests locally

## Development

### Setup

```bash
cd roles/SHOT
pipenv install --dev
```

### Testing

```bash
pipenv run pytest
```

### Running the API

```bash
pipenv run uvicorn src.app:app --port 8080
```

### Endpoints

| Path       | Returns                                                         |
|------------|-----------------------------------------------------------------|
| `/`        | `{"message": "Hi from Bitwarden!"}`                             |
| `/custom`  | The value of the `BW_MESSAGE` environment variable as `message` |
| `/version` | The version from `version.json`                                 |
