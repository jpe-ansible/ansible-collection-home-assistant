# airconnect

Deploys the AirConnect AirPlay bridge with Docker Compose, exposing Chromecast
players (aircast) and UPnP/Sonos players (airupnp) as AirPlay targets. The
role renders a Compose project under `airconnect_base_dir`, bind-mounts
`airconnect_config_dir` at `/config`, and applies it with
`community.docker.docker_compose_v2`. AirPlay and its mDNS/SSDP discovery
require host networking, so the container always uses `network_mode: "host"`.
It assumes a running Docker daemon on the target and does not install Docker
itself.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy AirConnect
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.airconnect
```

## Services

The image runs two services under s6:

- **aircast** exposes Chromecast players as AirPlay targets.
- **airupnp** exposes UPnP/DLNA and Sonos players as AirPlay targets.

`airconnect_aircast_args` and `airconnect_airupnp_args` pass extra runtime
arguments to the respective binaries through the `AIRCAST_VAR` and
`AIRUPNP_VAR` environment variables; an empty string keeps the upstream
defaults. Setting `airconnect_aircast_enabled` or `airconnect_airupnp_enabled`
to `false` renders the corresponding variable as `kill`, which disables that
service inside the image. At least one service must stay enabled; the role
fails otherwise.

When changing `airconnect_airupnp_args` from its default, upstream requires
including `-l 1000:2000` for Sonos and Heos players.

## Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `airconnect_image` | `1activegeek/airconnect` | AirConnect image repository. |
| `airconnect_version` | `1.12.5` | AirConnect image tag to deploy. |
| `airconnect_base_dir` | `/opt/airconnect` | Directory holding the Docker Compose project. |
| `airconnect_config_dir` | `{{ airconnect_base_dir }}/config` | Config directory bind-mounted at `/config`; a `config.xml` placed there is never overwritten. |
| `airconnect_container_name` | `airconnect` | Name of the AirConnect container. |
| `airconnect_aircast_enabled` | `true` | Run aircast (Chromecast players); `false` renders `AIRCAST_VAR=kill`. |
| `airconnect_airupnp_enabled` | `true` | Run airupnp (UPnP/Sonos players); `false` renders `AIRUPNP_VAR=kill`. |
| `airconnect_aircast_args` | `""` | Extra aircast runtime arguments; empty keeps the upstream defaults. |
| `airconnect_airupnp_args` | `-l 1000:2000` | Extra airupnp runtime arguments; keep `-l 1000:2000` for Sonos/Heos when changed. |

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
