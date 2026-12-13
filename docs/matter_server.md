# Matter Server

Notes on the Matter Server deployment this collection's `matter_server` role
performs, and on the choices the upstream documentation drives.

## Host networking

Matter devices are commissioned and reached over IPv6 link-local multicast.
A bridged Docker network does not carry link-local multicast, so the role
always runs the container with `network_mode: host`. This is not a
preference: with bridge networking, Matter devices would not be discoverable
and Thread-based commissioning would fail. The WebSocket server then listens
on the host's port `matter_server_port` (5580 by default) directly.

## security_opt

Upstream documents the container as running with
`--security-opt apparmor=unconfined`, which is what Bluetooth commissioning
over D-Bus needs. The role renders `security_opt: ["apparmor:unconfined"]`
to match.

## The data directory and fabric credentials

The server keeps its Matter fabric credentials and node data in
`matter_server_data_dir` (default `/opt/matter-server/data`), bind-mounted
at `/data` inside the container. The role creates the directory but never
deletes or overwrites its contents, so a converge never touches the fabric.

Losing the data directory means losing the fabric: every Matter device would
have to be re-commissioned. To move an installation to another host:

1. Stop the server on the old host (`docker compose --project-directory
   /opt/matter-server down`, or `docker stop matter-server`).
2. Copy the whole data directory to the new host.
3. Run the role there; it reuses the copied directory as-is.

## Command line

The image ships a default command line, and Docker replaces it entirely as
soon as a Compose file sets `command`. The role therefore repeats the
documented defaults and adds only the configured flags:

| Flag | Source |
| --- | --- |
| `--storage-path /data` | Fixed; the data directory is the only writable mount. |
| `--port` | `matter_server_port`, default 5580. |
| `--log-level` | `matter_server_log_level`, default `info`. |
| `--primary-interface` | `matter_server_primary_interface`; omitted while empty, which lets the server pick the interface automatically. |
| `--paa-root-cert-dir` | `matter_server_paa_root_cert_dir`, default `/data/credentials`, the location the image's own default command line uses. |

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `matter_server_image` | Matter Server image repository. | `ghcr.io/home-assistant-libs/python-matter-server` |
| `matter_server_version` | Image tag to deploy; pinned exactly, Renovate proposes updates. | `8.1.0` |
| `matter_server_base_dir` | Directory holding the Docker Compose project. | `/opt/matter-server` |
| `matter_server_data_dir` | Data directory bind-mounted at `/data`; holds the fabric credentials. | `<base_dir>/data` |
| `matter_server_container_name` | Name of the container. | `matter-server` |
| `matter_server_restart_policy` | Docker restart policy. | `unless-stopped` |
| `matter_server_port` | TCP port the WebSocket server listens on. | `5580` |
| `matter_server_primary_interface` | Interface for the IPv6 link-local addresses; empty means automatic. | `""` |
| `matter_server_log_level` | One of `critical`, `error`, `warning`, `info`, `debug`, `verbose`. | `info` |
| `matter_server_paa_root_cert_dir` | In-container PAA root certificate directory. | `/data/credentials` |

Every variable is documented in
[meta/argument_specs.yml](../roles/matter_server/meta/argument_specs.yml).

## Example

```yaml
- name: Deploy the Matter Server on a fixed interface
  hosts: matter_server
  roles:
    - role: jacobpevans.home_assistant.matter_server
      vars:
        matter_server_primary_interface: eth0
        matter_server_log_level: debug
```

## Upstream status

Upstream has declared python-matter-server feature-complete — the 8.1 line is
its last — and points new development at its successor, matterjs-server. The
role pins an exact image tag, so a deployment never moves underneath you;
whether to move to the successor is a migration decision, not an update.
