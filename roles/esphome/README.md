# esphome

Deploys ESPHome — the Device Builder dashboard — with Docker Compose. The
role renders a Compose project under `esphome_base_dir`, bind-mounts
`esphome_config_dir` at `/config`, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

The container uses host networking: the dashboard uses mDNS to find devices,
and OTA uploads need direct reachability to their addresses. See
[docs/esphome.md](../../docs/esphome.md) for the command line, the basic
auth model and the port note.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy ESPHome
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.esphome
```

## Dashboard basic auth

The dashboard's basic auth is optional. Set `esphome_username` and
`esphome_password` together to gate it; the role renders them as the
`ESPHOME_USERNAME` and `ESPHOME_PASSWORD` environment values upstream
documents. Setting only one of them fails the dashboard's credential check
at startup, which the role asserts before deploying. Both have no defaults,
and the Compose file that carries them stays root-only (mode `0600`,
rendered under `no_log`).

## Configuration directory

The config directory holds your device YAML files and `secrets.yaml` with
Wi-Fi credentials. The role creates it root-only (mode `0700`; the image runs
as root) and never deletes or overwrites its contents — the dashboard
bootstraps `secrets.yaml` itself on first start.

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `esphome_image` | ESPHome image repository. | `ghcr.io/esphome/esphome` |
| `esphome_version` | Image tag to deploy; pinned exactly, Renovate proposes updates. | `2026.11.3` |
| `esphome_base_dir` | Directory holding the Docker Compose project. | `/opt/esphome` |
| `esphome_config_dir` | Config directory bind-mounted at `/config`; holds `secrets.yaml`. | `<base_dir>/config` |
| `esphome_container_name` | Name of the container. | `esphome` |
| `esphome_restart_policy` | Docker restart policy, one of `no`, `on-failure`, `always`, `unless-stopped`. | `unless-stopped` |
| `esphome_port` | Port the dashboard listens on, passed to the container as `--port`. | `6052` |
| `esphome_timezone` | Optional IANA time zone handed to the container as `TZ`; empty leaves the container default. | `""` |
| `esphome_username` | Basic-auth username; set together with `esphome_password`. | none |
| `esphome_password` | Basic-auth password; set together with `esphome_username`. | none |

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
