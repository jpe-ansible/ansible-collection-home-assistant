# ring-mqtt

[ring-mqtt](https://github.com/tsightler/ring-mqtt) bridges Ring security
devices (alarm panels, cameras, doorbells, smart lighting) to an MQTT broker,
using the same Ring cloud API the official apps use. It also serves camera
livestreams over an embedded RTSP gateway. The `ring_mqtt` role deploys it
with Docker Compose: a Compose project under `ring_mqtt_base_dir`, a rendered
`config.json`, and a `data/` directory bind-mounted at `/data`. The container
assumes host networking by default, because the RTSP and go2rtc camera streams
are easiest to reach when the container shares the host's network namespace;
the RTSP port (8554) and the web UI authenticator port (55123) are then
reachable on the host directly.

The role does not install Docker; it assumes a running Docker daemon on the
target.

## What the role renders

`<ring_mqtt_base_dir>/docker-compose.yml` runs the pinned
`tsightler/ring-mqtt` image with `ring_mqtt_data_dir` mounted at `/data`.

`<ring_mqtt_data_dir>/config.json` is rendered from the role variables and
carries the upstream global configuration keys:

| Key | Role variable | Default |
| --- | --- | --- |
| `mqtt_url` | built from `ring_mqtt_mqtt_host`, `ring_mqtt_mqtt_port`, `ring_mqtt_mqtt_user`, `ring_mqtt_mqtt_password` | `mqtt://localhost:1883` |
| `livestream_user` | `ring_mqtt_livestream_user` | `""` |
| `livestream_pass` | `ring_mqtt_livestream_pass` | `""` |
| `disarm_code` | `ring_mqtt_disarm_code` | `""` |
| `enable_cameras` | `ring_mqtt_enable_cameras` | `true` |
| `enable_modes` | `ring_mqtt_enable_modes` | `false` |
| `enable_panic` | `ring_mqtt_enable_panic` | `false` |
| `hass_topic` | `ring_mqtt_hass_topic` | `homeassistant/status` |
| `ring_topic` | `ring_mqtt_ring_topic` | `ring` |
| `location_ids` | `ring_mqtt_location_ids` | `[]` |

The role percent-encodes `ring_mqtt_mqtt_user` and `ring_mqtt_mqtt_password`
into `mqtt_url`, so the variables carry the raw values. The password is only
included when a username is set. `config.json` carries the MQTT password and
the disarm code, so it is rendered root-only (0600) under `no_log`.

ring-mqtt reads `config.json` only at startup. The role therefore restarts the
container whenever the rendered file changes; Compose itself recreates the
container when the Compose file changes.

## Ring authentication and ring-state.json

ring-mqtt keeps its Ring refresh token — and per-device state — in
`<ring_mqtt_data_dir>/ring-state.json`, which **the container writes and
rotates itself**. The role never templates or removes that file.

Seed the token once, in either of these ways:

1. Copy a `ring-state.json` from a previous installation into
   `<ring_mqtt_data_dir>/`.
2. Start the container without a token and authenticate through its built-in
   web UI: with host networking (or port 55123 published), open
   `http://<docker_host>:55123`, enter the Ring account credentials and the
   2FA code, and the token is saved to `/data/ring-state.json`. Subsequent
   renewals happen automatically.

Until a token exists the container stays up and logs that it has no Ring
token; that is expected, not a failure.

The refresh token grants full access to the Ring account, so protect
`<ring_mqtt_data_dir>/` accordingly.

## Variables

| Variable | Purpose |
| --- | --- |
| `ring_mqtt_image` | Image repository (default `tsightler/ring-mqtt`). |
| `ring_mqtt_version` | Image tag to deploy, pinned by Renovate. |
| `ring_mqtt_base_dir` | Directory holding the Compose project (default `/opt/ring-mqtt`). |
| `ring_mqtt_data_dir` | Persistent data directory mounted at `/data`. |
| `ring_mqtt_container_name` | Container name (default `ring-mqtt`). |
| `ring_mqtt_network_mode` | `host` by default; any other value publishes `ring_mqtt_ports`. |
| `ring_mqtt_ports` | Published port mappings when not using host networking (default `8554:8554` and `55123:55123`). |
| `ring_mqtt_restart_policy` | Docker restart policy (default `unless-stopped`). |
| `ring_mqtt_mqtt_host` | MQTT broker hostname or address. |
| `ring_mqtt_mqtt_port` | MQTT broker TCP port. |
| `ring_mqtt_mqtt_user` | MQTT username, optional for unauthenticated brokers. |
| `ring_mqtt_mqtt_password` | MQTT password. **Required**, no default. |
| `ring_mqtt_livestream_user` / `ring_mqtt_livestream_pass` | Optional RTSP credentials; both must be set or both are ignored. |
| `ring_mqtt_disarm_code` | Optional Home Assistant alarm disarm code. |
| `ring_mqtt_enable_cameras` / `ring_mqtt_enable_modes` / `ring_mqtt_enable_panic` | Feature switches. |
| `ring_mqtt_hass_topic` / `ring_mqtt_ring_topic` | MQTT topics. |
| `ring_mqtt_location_ids` | Limit monitoring to specific Ring locations. |

## Example

```yaml
- name: Deploy ring-mqtt
  hosts: ring_mqtt
  roles:
    - role: jacobpevans.home_assistant.ring_mqtt
      vars:
        ring_mqtt_mqtt_host: 192.0.2.10
        ring_mqtt_mqtt_user: ring-mqtt
        ring_mqtt_mqtt_password: "{{ vault_ring_mqtt_mqtt_password }}"
        ring_mqtt_livestream_user: cameras
        ring_mqtt_livestream_pass: "{{ vault_ring_mqtt_livestream_pass }}"
```
