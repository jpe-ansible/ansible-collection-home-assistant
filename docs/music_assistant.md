# Music Assistant

Notes on the Music Assistant deployment this collection's `music_assistant`
role performs, and on the choices the upstream documentation drives.

## Host networking

Music Assistant discovers players such as AirPlay, Chromecast and Sonos over
mDNS/SSDP and streams audio to them directly. A bridged Docker network does
not carry the multicast and broadcast traffic that discovery relies on, and
streaming to a player's address works best without NAT in between. The role
therefore always renders `network_mode: "host"`. The web UI and API then
listen on the host's port `music_assistant_port` (8095 by default) directly;
the role does not change the listen port.

## Command line

The image's entrypoint already passes `--data-dir /data` and
`--cache-dir /data/.cache` to the server: the Dockerfile's ENTRYPOINT runs
`entrypoint.sh` with those flags, and the script execs the `mass` server. A
Compose `command` is appended to the entrypoint's arguments rather than
replacing them, so the role adds only the configured flag:

| Argument | Source |
| --- | --- |
| `--data-dir /data`, `--cache-dir /data/.cache` | Fixed; already passed by the image's entrypoint. |
| `--log-level` | `music_assistant_log_level`, default `info`. One of `critical`, `error`, `warning`, `info`, `debug`, `verbose`. |

## The data directory and provider credentials

The server keeps its streaming-provider credentials and library data in
`music_assistant_data_dir` (default `/opt/music-assistant/data`),
bind-mounted at `/data` inside the container. The image runs as root (its
Dockerfile sets no `USER`), so the role creates the directory root-only
(mode `0700`) and never deletes or overwrites its contents, so a converge
never touches the provider logins.

Losing the data directory means losing the provider logins: every streaming
service would have to be signed in to again. To move an installation to
another host:

1. Stop the server on the old host (`docker compose --project-directory
   /opt/music-assistant down`, or `docker stop music-assistant`).
2. Copy the whole data directory to the new host.
3. Run the role there; it reuses the copied directory as-is.

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `music_assistant_image` | Image repository (default `ghcr.io/music-assistant/server`). | `ghcr.io/music-assistant/server` |
| `music_assistant_version` | Image tag to deploy, pinned by Renovate. | `2.10.16` |
| `music_assistant_base_dir` | Directory holding the Compose project. | `/opt/music-assistant` |
| `music_assistant_data_dir` | Data directory bind-mounted at `/data`; holds the provider credentials. | `<base_dir>/data` |
| `music_assistant_container_name` | Name of the container. | `music-assistant` |
| `music_assistant_restart_policy` | Docker restart policy, one of `no`, `on-failure`, `always`, `unless-stopped`. | `unless-stopped` |
| `music_assistant_port` | Port the web UI and API listen on; host networking publishes it directly, and the role does not change the listen port. | `8095` |
| `music_assistant_log_level` | One of `critical`, `error`, `warning`, `info`, `debug`, `verbose`. | `info` |

Every variable is documented in
[meta/argument_specs.yml](../roles/music_assistant/meta/argument_specs.yml).

## Example

```yaml
- name: Deploy Music Assistant with debug logging
  hosts: music_assistant
  roles:
    - role: jacobpevans.home_assistant.music_assistant
      vars:
        music_assistant_log_level: debug
```
