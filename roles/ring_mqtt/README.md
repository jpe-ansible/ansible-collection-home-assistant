# ring_mqtt

Deploys [ring-mqtt](https://github.com/tsightler/ring-mqtt) with Docker
Compose. The role renders a Compose project under `ring_mqtt_base_dir`,
bind-mounts `ring_mqtt_data_dir` at `/data`, renders the `config.json` the
container reads at startup, and applies the project with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy ring-mqtt
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.ring_mqtt
```

`ring_mqtt_mqtt_host`, `ring_mqtt_mqtt_user` and `ring_mqtt_mqtt_password`
are required and build the `mqtt_url` in the rendered config; the password is
a credential, so set it from your secret store and never commit it.

ring-mqtt writes and rotates `ring-state.json` in the data directory itself.
The role never templates or removes it: seed the Ring refresh token once, by
copying it from a previous install or generating it through the web UI the
container serves on port 55123. See
[docs/ring_mqtt.md](../../docs/ring_mqtt.md).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
