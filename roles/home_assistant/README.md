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

Behind a reverse proxy, set `home_assistant_trusted_proxies` (and usually
`home_assistant_use_x_forwarded_for`). The role then renders an `http`
package into `<config>/packages/http.yaml`, which Home Assistant loads once
`configuration.yaml` includes the packages directory. See
[docs/reverse-proxy.md](../../docs/reverse-proxy.md).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
