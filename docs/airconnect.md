# AirConnect

AirConnect is an AirPlay bridge: it runs the Chromecast (`aircast`) and
UPnP/Sonos (`airupnp`) players and exposes them as AirPlay targets, so AirPlay
audio can reach devices that only speak Chromecast or UPnP/Sonos. The role
replaces the Home Assistant OS "AirSonos" add-on with the same bridge,
deployed with Docker Compose.

The container runs with host networking and needs it: AirPlay and the mDNS/SSDP
discovery behind it do not cross Docker's bridge network.

## What the role renders

The role renders a Compose project under `airconnect_base_dir` (default
`/opt/airconnect`) and applies it with `community.docker.docker_compose_v2`.
With the defaults, the project is:

```yaml
services:
  airconnect:
    image: "1activegeek/airconnect:1.12.5"
    container_name: "airconnect"
    restart: "unless-stopped"
    network_mode: "host"
    volumes:
      - "/opt/airconnect/config:/config"
    environment:
      AIRUPNP_VAR: "-l 1000:2000"
```

The Compose file can carry user-provided runtime arguments, so the role renders
it mode `0600`, owned by root. The image is s6-based and runs as root, so the
config directory is root-owned at mode `0755`.

## Players and their environment

The image runs two players: aircast for Chromecast and airupnp for UPnP/Sonos.
Each takes extra runtime arguments through the `AIRCAST_VAR` and `AIRUPNP_VAR`
environment variables:

- Setting `airconnect_aircast_enabled` or `airconnect_airupnp_enabled` to
  `false` renders the matching variable as the literal `kill`, which tells the
  image to leave that service off. Setting both to `false` fails the run,
  because the container would have no player to expose.
- `airconnect_aircast_args` defaults to the empty string, which omits
  `AIRCAST_VAR` entirely so aircast runs with its upstream defaults.
- Once `AIRUPNP_VAR` is set to anything other than its default, upstream
  requires including `-l 1000:2000` for Sonos and Heos players, so
  `airconnect_airupnp_args` defaults to `-l 1000:2000`. Keep that flag when
  changing the value.
- Pass `-x /config/config.xml` in either arguments variable to make the binary
  read a configuration file from the bind mount. The role never deletes or
  overwrites a `config.xml` you place in `airconnect_config_dir`.

## Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `airconnect_image` | `1activegeek/airconnect` | AirConnect image repository. |
| `airconnect_version` | `1.12.5` | AirConnect image tag to deploy. |
| `airconnect_base_dir` | `/opt/airconnect` | Directory holding the Docker Compose project. |
| `airconnect_config_dir` | `<airconnect_base_dir>/config` | Configuration directory, bind-mounted at `/config`. |
| `airconnect_container_name` | `airconnect` | Name of the AirConnect container. |
| `airconnect_network_mode` | `host` | Docker network mode; host is required for AirPlay discovery. |
| `airconnect_restart_policy` | `unless-stopped` | Docker restart policy for the container. |
| `airconnect_aircast_enabled` | `true` | Run the Chromecast player; `false` renders `AIRCAST_VAR=kill`. |
| `airconnect_airupnp_enabled` | `true` | Run the UPnP/Sonos player; `false` renders `AIRUPNP_VAR=kill`. |
| `airconnect_aircast_args` | `""` | Extra `aircast` arguments via `AIRCAST_VAR`; empty omits the variable. |
| `airconnect_airupnp_args` | `-l 1000:2000` | Extra `airupnp` arguments via `AIRUPNP_VAR`; keep `-l 1000:2000` when changing it. |

## Example

```yaml
- name: Deploy AirConnect with only the UPnP/Sonos player
  hosts: airconnect
  roles:
    - role: jacobpevans.home_assistant.airconnect
      vars:
        airconnect_aircast_enabled: false
```
