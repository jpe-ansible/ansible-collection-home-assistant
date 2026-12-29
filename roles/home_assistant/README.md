# home_assistant

Deploys Home Assistant Container with Docker Compose. The role renders a
Compose project under `home_assistant_base_dir`, bind-mounts
`home_assistant_config_dir` at `/config`, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy Home Assistant
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.home_assistant
```

Behind a reverse proxy, set `home_assistant_trusted_proxies` together with a
long-lived admin access token in `home_assistant_api_token`. The role then
manages the `use_x_forwarded_for` and `trusted_proxies` settings through Home
Assistant's HTTP configuration WebSocket API: it stages the config as a
pending trial, waits for Home Assistant to come back (and optionally for
`home_assistant_http_check_url` to answer HTTP 200 through the proxy), and
promotes it. Home Assistant 2026.12 ignores `http:` YAML once migrated to
storage, so the role removes a previously role-rendered `packages/http.yaml`
instead of writing one; an empty token means the settings are not managed. See
[docs/reverse-proxy.md](../../docs/reverse-proxy.md).

After deploying, the role probes
`http://127.0.0.1:<home_assistant_port>/` on the target and waits for an HTTP
200 or 302 response. The port must be reachable on the host's loopback. Set
`home_assistant_port` to change the port used by the readiness probe (default
`8123`), and `home_assistant_readiness_timeout` to control how long to keep
retrying the readiness probe, in 5-second steps; an attempt that hangs can add
up to 5 seconds more each (default `300` seconds).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
