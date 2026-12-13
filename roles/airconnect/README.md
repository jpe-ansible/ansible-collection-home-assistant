# airconnect

Deploys AirConnect with Docker Compose: an AirPlay bridge that exposes the
Chromecast (`aircast`) and UPnP/Sonos (`airupnp`) players as AirPlay targets,
replacing the Home Assistant OS "AirSonos" add-on. The role renders a Compose
project under `airconnect_base_dir`, bind-mounts `airconnect_config_dir` at
`/config`, and applies it with `community.docker.docker_compose_v2`. It
assumes a running Docker daemon on the target and does not install Docker
itself.

The container runs with host networking: AirPlay and the mDNS/SSDP discovery
behind it do not cross Docker's bridge network, so upstream requires
`network_mode: host`.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy AirConnect
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.airconnect
```

Both players are enabled by default. Set `airconnect_aircast_enabled` or
`airconnect_airupnp_enabled` to `false` to run only one of them; the disabled
player is told to leave off through the `AIRCAST_VAR`/`AIRUPNP_VAR`
environment variables the image understands, where the literal value `kill`
disables the service. Setting both to `false` fails, because the container
would have no player to expose as an AirPlay target.

`airconnect_aircast_args` and `airconnect_airupnp_args` pass extra runtime
arguments to the `aircast` and `airupnp` binaries. An empty string (the
default for `airconnect_aircast_args`) omits the environment variable, so the
binary runs with its upstream defaults. Once `AIRUPNP_VAR` is set to anything
other than its default, upstream requires including `-l 1000:2000` for Sonos
and Heos players, so the default for `airconnect_airupnp_args` carries it.

Pass `-x /config/config.xml` in the arguments variables to make a binary read
a configuration file from the bind mount. The role never deletes or overwrites
a `config.xml` you place in `airconnect_config_dir`. See
[docs/airconnect.md](../../docs/airconnect.md).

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

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
