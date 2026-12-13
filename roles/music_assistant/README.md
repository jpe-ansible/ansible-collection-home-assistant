# music_assistant

Deploys Music Assistant with Docker Compose. The role renders a Compose
project under `music_assistant_base_dir`, bind-mounts
`music_assistant_data_dir` at `/data`, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

The container uses host networking: Music Assistant discovers players such
as AirPlay, Chromecast and Sonos over mDNS/SSDP and streams to them
directly. See [docs/music_assistant.md](../../docs/music_assistant.md) for
the host-networking and command-line rationale.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy Music Assistant
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.music_assistant
```

## Data directory

The server keeps its streaming-provider credentials and library data in
`music_assistant_data_dir` (bind-mounted at `/data`). The image runs as
root, so the role creates the directory root-only (mode `0700`) and never
deletes or overwrites its contents. To move an installation, stop the
server first and copy the data directory across — see
[docs/music_assistant.md](../../docs/music_assistant.md).

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `music_assistant_image` | Music Assistant image repository. | `ghcr.io/music-assistant/server` |
| `music_assistant_version` | Image tag to deploy; pinned exactly, Renovate proposes updates. | `2.10.16` |
| `music_assistant_base_dir` | Directory holding the Docker Compose project. | `/opt/music-assistant` |
| `music_assistant_data_dir` | Data directory bind-mounted at `/data`; holds the provider credentials. | `<base_dir>/data` |
| `music_assistant_container_name` | Name of the container. | `music-assistant` |
| `music_assistant_restart_policy` | Docker restart policy, one of `no`, `on-failure`, `always`, `unless-stopped`. | `unless-stopped` |
| `music_assistant_port` | Port the web UI and API listen on; host networking publishes it directly, and the role does not change the listen port. | `8095` |
| `music_assistant_log_level` | One of `critical`, `error`, `warning`, `info`, `debug`, `verbose`. | `info` |

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
