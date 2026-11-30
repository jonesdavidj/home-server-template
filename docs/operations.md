# Operations

## Before deploying

Run `make ci`. Confirm the test helper actually ran the service’s tests.
The GitHub workflow also starts the built image and checks `/api/health`.
For a different runtime or internal port, update the checks in CI and
Portainer Compose. Keep workflows under `.github/workflows` runnable with
explicit triggers. An empty workflow there produces a trigger error.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Docker Hub push reports `insufficient_scope` | Compare the full image namespace with the Docker Hub repository, then check the Actions token has write access. A successful login alone does not prove push access. |
| Portainer cannot find the external network | Confirm the owning Proxy stack was redeployed first and that both Compose files agree on the network name. |
| The API returns HTML or redirects | Open `/api/health` in the same signed-in browser. Check the failed request's status, Content-Type and Cloudflare Ray ID. Compare with the app logs to see whether the request reached it. |
| The app returns a JSON gateway error | Check the app’s upstream status and whether it used optional authentication. Use a descriptive client User-Agent for upstream APIs. |

Return JSON errors from JSON API routes. In browser clients, handle redirects
and unexpected content types before parsing JSON. Log stable endpoint labels
and response statuses, and include a validated Cloudflare Ray ID when useful.
Keep keys, tokens, raw URLs, private query values and upstream bodies out of logs.
