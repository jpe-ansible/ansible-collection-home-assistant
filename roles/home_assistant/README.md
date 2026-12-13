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

Behind a reverse proxy, set `home_assistant_trusted_proxies`. The role then
renders an `http` package into `<config>/packages/http.yaml`; Home Assistant
loads it once `configuration.yaml` includes the packages directory. See
[docs/reverse-proxy.md](../../docs/reverse-proxy.md).

After deploying, the role waits for Home Assistant to answer on its web port.
Set `home_assistant_port` to change the port used by the readiness check
(default `8123`), and `home_assistant_readiness_timeout` to change how long it
waits for the port and an HTTP 200 or 302 response (default `300` seconds).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
