# Home server service template

A starter for Docker Hub, GitHub Actions and Git-backed Portainer stacks.
The sample Python service listens on port 8080 and provides `/api/health`.

## Start a service

1. Use **Use this template** in GitHub. Choose a lowercase repository name
   suitable for a Docker image, such as `example`.
2. Replace the sample code and add the service’s tests. Keep a simple health
   endpoint and update the smoke check if you change the runtime or port.
3. Replace `your-service` with the repository name in both Compose files and
   `scripts/build.sh`. CI uses the GitHub repository name as the image name.
4. Set `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` in the new repository’s
   GitHub Actions secrets. The image namespace defaults to `jonesdavidj`.
   Choose the Docker Hub repository’s visibility for the intended audience.
5. Open a PR and check that CI builds the image and passes its health check.
   After merging, verify the image was published before deploying it.
6. Follow the [deployment guide](docs/deployment.md) for Portainer, the
   shared Caddy proxy and Cloudflare Access.

## Development commands

| Command | Purpose |
| --- | --- |
| `make check` | Lint the Dockerfile, scan for secrets and validate Compose |
| `make test` | Run the service’s tests when present |
| `make build` | Build the local image |
| `make ci` | Run the local checks, tests and build |

See [architecture](docs/architecture.md) and [operations](docs/operations.md).
