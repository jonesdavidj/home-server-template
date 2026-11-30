# Architecture

This template targets small self-hosted services:

- FastAPI APIs
- Node frontends
- worker/background containers
- simple compose-only services

## Layout

- `app/`: minimal example service entrypoint.
- `compose/`: local and Portainer-focused compose files.
- `scripts/`: CI/local utility scripts for checks, tests, builds.
- `.github/workflows/ci.yml`: validation, testing, audit, and image build/push flow.

## CI Design

1. Validate: Hadolint, Gitleaks, Compose config, tests, dependency audit.
2. Build and smoke-test the container on PRs and pushes to `main`.
3. Publish the tested image to Docker Hub from `main` in service repositories.

The local Compose file builds a development image with a host port. The
Portainer Compose file pulls the published image and joins the bridge owned
by the shared Caddy proxy.
