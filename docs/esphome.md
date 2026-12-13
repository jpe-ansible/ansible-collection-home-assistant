# ESPHome

Notes on the ESPHome deployment this collection's `esphome` role performs,
and on the choices the upstream documentation drives.

## Host networking

The dashboard uses mDNS to find devices and resolves their `.local` names;
OTA uploads additionally need direct reachability to the addresses devices
report. Upstream documents `--net=host` for the container for exactly this
reason (the host networking driver only works on Linux hosts). The role
therefore always renders `network_mode: "host"`, and the dashboard then
listens on the host's port `esphome_port` (6052 by default) directly.

## Command line

The image's default command runs the Device Builder dashboard against
`/config` (`CMD ["dashboard", "/config"]`; the entrypoint routes the
`dashboard` subcommand to `esphome-device-builder`). Docker replaces that
command entirely as soon as a Compose file sets `command`, so the role
repeats the documented defaults and appends only the configured flags:

| Argument | Source |
| --- | --- |
| `dashboard /config` | Fixed; the image's documented default command, repeated because setting `command` replaces it. |
| `--port` | `esphome_port`, default 6052. The Device Builder's documented flag for the HTTP port to listen on. |

## Dashboard basic auth

The dashboard's basic auth is optional and off by default; without it the
dashboard logs a startup banner warning that there is no auth gate. Setting
`esphome_username` and `esphome_password` together renders the
`ESPHOME_USERNAME` and `ESPHOME_PASSWORD` environment values upstream
documents — the upstream Docker page's Compose example uses exactly these
names, and upstream deprecates the equivalent `--username` / `--password`
command-line flags because arguments are visible in process listings.

Upstream requires both values together: setting only one fails the
dashboard's credential check at startup and the container exits. The role
asserts the pair before rendering anything, so a half-configured deployment
fails the play instead of the container.

The credentials are rendered into the Compose file, which is why that file
stays root-only (mode `0600`) and is templated under `no_log`.

## Configuration directory

The config directory (`esphome_config_dir`, default `/opt/esphome/config`)
is bind-mounted at `/config` and holds your device YAML files plus
`secrets.yaml` with Wi-Fi credentials. The dashboard bootstraps a
`secrets.yaml` stub on first start and writes Wi-Fi secrets into it when you
create devices through its wizard, so the role creates the directory
root-only (mode `0700`; the image runs as root — its Dockerfile sets no
`USER`) and never deletes or overwrites its contents. The role never
templates `secrets.yaml` either: seed it by hand or through the dashboard.

## Device discovery, and why there is no ping option

The dashboard discovers devices over mDNS and supplements that with a
periodic ICMP ping sweep; both run automatically, and the ping sweep is what
keeps device state fresh when multicast is limited. The legacy ESPHome
dashboard's `ESPHOME_DASHBOARD_USE_PING` environment variable does not
control any of this in the pinned release: the built-in dashboard was
removed from ESPHome in favour of the Device Builder, and neither the pinned
ESPHome release nor the Device Builder it ships reads that variable. The
role therefore renders no ping-related environment value — there is nothing
for it to control, and setting one would be dead configuration.

## The port and the image health check

The image's built-in health check probes
`http://localhost:6052/version` no matter what the container is told to
listen on. If you set `esphome_port` to another value, the dashboard serves
that port and the health check keeps probing 6052, so Docker reports the
container unhealthy even though the dashboard is up. The restart policy does
not react to unhealthy state, so nothing restarts; the report is cosmetic,
but `docker ps` will show it.

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `esphome_image` | Image repository (default `ghcr.io/esphome/esphome`). | `ghcr.io/esphome/esphome` |
| `esphome_version` | Image tag to deploy, pinned by Renovate. | `2026.11.3` |
| `esphome_base_dir` | Directory holding the Compose project. | `/opt/esphome` |
| `esphome_config_dir` | Config directory bind-mounted at `/config`; holds `secrets.yaml`. | `<base_dir>/config` |
| `esphome_container_name` | Name of the container. | `esphome` |
| `esphome_restart_policy` | Docker restart policy, one of `no`, `on-failure`, `always`, `unless-stopped`. | `unless-stopped` |
| `esphome_port` | Port the dashboard listens on, passed as `--port`. | `6052` |
| `esphome_timezone` | Optional IANA time zone handed to the container as `TZ`; empty leaves the container default. | `""` |
| `esphome_username` | Basic-auth username; set together with `esphome_password`. | none |
| `esphome_password` | Basic-auth password; set together with `esphome_username`. | none |

Every variable is documented in
[meta/argument_specs.yml](../roles/esphome/meta/argument_specs.yml).

## Example

```yaml
- name: Deploy ESPHome with dashboard basic auth
  hosts: esphome
  roles:
    - role: jacobpevans.home_assistant.esphome
      vars:
        esphome_username: admin
        esphome_password: "{{ vault_esphome_password }}"
        esphome_timezone: Europe/London
```
