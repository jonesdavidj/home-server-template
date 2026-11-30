# Deployment

## 1. Publish the image

The first-party registry is Docker Hub. For a repository named `example`,
the workflow publishes `docker.io/jonesdavidj/example:latest` and the full
Git commit SHA as a separate tag on successful pushes to `main`. PR builds
exercise the image before publishing. The template repository itself only
builds and checks its sample image.

- Create or confirm the `example` repository in the intended Docker Hub
  namespace. Choose whether people should be able to pull anonymously.
- Set `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` as GitHub Actions repository
  secrets. Use an account and token that can write to that image repository.
  For another namespace, set the Actions variable `DOCKERHUB_NAMESPACE`
  and use the same value in Compose, local builds and installation examples.
- Verify the initial main-branch publish in Actions and confirm the SHA
  tag exists. If you expect anonymous pulls, test the image from a client
  without registry credentials. A release on GitHub and a Docker Hub image
  tag are separate artifacts. Use the published SHA to tie a release to a
  specific image.

## 2. Provision ingress through Portainer

For a service behind the shared Caddy proxy, add its virtual host and
dedicated bridge to the [Proxy repository](https://github.com/jonesdavidj/proxy).
Use a free subnet and gateway recorded in the
[Docker network inventory](https://github.com/jonesdavidj/docker/blob/main/networking/allocation.json).
For a service following the Bus or Finance pattern, record Proxy's Compose
file as the bridge owner. In Proxy Compose, define the named bridge and
its IPAM, and attach Caddy. In app Compose, join the same named bridge as
external, with an alias such as `example-origin`. Caddy routes the hostname
to `example-origin:8080`. The application stack has no host port in this setup.

1. Merge the network inventory and Proxy updates. In Portainer, **Pull and
   redeploy** the Git-backed Proxy stack. Proxy Compose creates the bridge.
2. Deploy the application as a Git-backed stack using
   `compose/docker-compose.portainer.yml`. Set `SERVICE_NAME` to the repo
   name if you kept the template placeholder. It controls the image name,
   network name and origin alias. Set `IMAGE_NAME` to a published SHA tag
   when you want a reproducible deployment. Configure pull credentials in
   Portainer for private images.
3. Put runtime credentials in the stack environment. For optional upstream
   credentials, document what the service can do with an empty value and
   the limits that apply. Record the previous image SHA before changing
   the stack. Roll back by restoring that SHA and redeploying.

For a standalone installation, document `docker pull` and a `docker run`
or Compose example with the published image and its port mapping. The
shared proxy and service-specific network are for the home-server setup.

## 3. Configure Cloudflare

For a household-only web app, create a self-hosted **Access application**
covering the complete hostname before publishing the route. Attach the
existing reusable policy for the intended users. For an owner-only app on
Balaclava Road, that policy is **Allow — David**.

In the existing Cloudflare Tunnel, add a **Published application** route
for the hostname. In the Minisforum setup, the service URL is
`https://edge-caddy`. Use the hostname as the origin server name so the
TLS handshake reaches the right Caddy site. Follow the existing TLS trust
configuration for that origin and keep certificate verification enabled
when the connector trusts Caddy's CA. Verify the proxied CNAME points to
the tunnel. Dashboard-created routes can create the DNS record
automatically. Preserve other ingress routes and the final catch-all.
See [Bus's Caddy site](https://github.com/jonesdavidj/proxy/blob/main/caddy/Caddyfile)
for an example of the shared proxy origin.

Check the site signed out first. It should require Access sign-in. Then
sign in and check the page and `/api/health` over HTTPS. Browser features
such as device location require HTTPS when accessed from another device.

- [Cloudflare Tunnel setup](https://developers.cloudflare.com/tunnel/get-started/)
- [Cloudflare Access policies](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/)
