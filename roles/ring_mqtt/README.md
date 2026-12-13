# ring_mqtt

Deploys [ring-mqtt](https://github.com/tsightler/ring-mqtt), the Ring-to-MQTT
bridge, with Docker Compose. The role renders a Compose project under
`ring_mqtt_base_dir`, renders `<data>/config.json` from the MQTT broker
settings, bind-mounts `ring_mqtt_data_dir` at `/data`, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy ring-mqtt
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.ring_mqtt
  vars:
    ring_mqtt_mqtt_host: 192.0.2.10
    ring_mqtt_mqtt_password: "{{ vault_ring_mqtt_mqtt_password }}"
```

`ring_mqtt_mqtt_password` is required and has no default. The container uses
host networking by default, which the RTSP camera streams need; the RTSP port
(8554) and the web UI authenticator port (55123) are then reachable on the
host directly.

## Ring authentication

ring-mqtt stores its Ring refresh token in `/data/ring-state.json`, which it
writes and rotates itself. The role never templates or removes that file. Seed
it once, either by copying it from a previous installation or by letting the
container start without a token and authenticating through its web UI on port
55123, which saves the token to `/data/ring-state.json`. Until then the
container runs and logs that it has no Ring token. See
[docs/ring_mqtt.md](../../docs/ring_mqtt.md).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
