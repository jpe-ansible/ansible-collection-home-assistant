# AirConnect

AirConnect is an AirPlay bridge: it exposes Chromecast players (aircast) and
UPnP/DLNA and Sonos players (airupnp) as AirPlay targets, so devices that only
speak AirPlay can play through them. It replaces the Home Assistant OS
"AirSonos" add-on for Home Assistant Container deployments.

## What the role deploys

The role renders a Docker Compose project under `airconnect_base_dir`
(default `/opt/airconnect`) and applies it with
`community.docker.docker_compose_v2`:

- the pinned `1activegeek/airconnect` image, named by
  `airconnect_container_name`;
- `network_mode: "host"`, which AirPlay and its mDNS/SSDP discovery require;
- `airconnect_config_dir` bind-mounted at `/config`, owned by the container's
  `abc` user (uid/gid 911, which the LinuxServer.io-based image's init sets on
  every start) but never overwritten — a `config.xml` you place there is
  preserved;
- `restart: "unless-stopped"` so the bridge survives reboots.

The image runs both players under s6. `AIRCAST_VAR` and `AIRUPNP_VAR` pass
extra runtime arguments to the aircast and airupnp binaries; the literal
`kill` disables the service. The role renders `kill` for a service whose
enabled flag is `false`, omits the variable when the args string is empty
(upstream defaults), and otherwise renders the args string. Failing both
enabled flags fails the run: a bridge with no players serves nothing.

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

## Example

```yaml
- name: Deploy AirConnect with only the UPnP/Sonos player
  hosts: airconnect
  roles:
    - role: jacobpevans.home_assistant.airconnect
      vars:
        airconnect_aircast_enabled: false
```

Every role variable is documented in the role's
[meta/argument_specs.yml](../roles/airconnect/meta/argument_specs.yml).
