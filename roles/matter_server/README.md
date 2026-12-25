# matter_server

Deploys the Matter Server (python-matter-server) with Docker Compose. The
role renders a Compose project under `matter_server_base_dir`, bind-mounts
`matter_server_data_dir` at `/data`, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

The container uses host networking: Matter relies on IPv6 link-local
multicast, which a bridged Docker network does not carry. See
[docs/matter_server.md](../../docs/matter_server.md) for the host-networking
and `security_opt` rationale, and for moving an installation between hosts.

## Variables

| Variable | Purpose | Default |
| --- | --- | --- |
| `matter_server_image` | Matter Server image repository. | `ghcr.io/home-assistant-libs/python-matter-server` |
| `matter_server_version` | Image tag to deploy; pinned exactly, Renovate proposes updates. | `8.1.0` |
| `matter_server_base_dir` | Directory holding the Docker Compose project. | `/opt/matter-server` |
| `matter_server_data_dir` | Data directory bind-mounted at `/data`; holds the fabric credentials. | `{{ matter_server_base_dir }}/data` |
| `matter_server_container_name` | Name of the container. | `matter-server` |
| `matter_server_restart_policy` | Docker restart policy. | `unless-stopped` |
| `matter_server_port` | TCP port the WebSocket server listens on. | `5580` |
| `matter_server_primary_interface` | Interface for the IPv6 link-local addresses; empty means automatic. | `""` |
| `matter_server_log_level` | One of `critical`, `error`, `warning`, `info`, `debug`, `verbose`. | `info` |
| `matter_server_paa_root_cert_dir` | In-container PAA root certificate directory. | `/data/credentials` |

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy the Matter Server
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.matter_server
```

## Data directory

The server keeps its Matter fabric credentials and node data in
`matter_server_data_dir` (bind-mounted at `/data`). The role never deletes
or overwrites the contents. To move an installation, stop the server first
and copy the data directory across — see
[docs/matter_server.md](../../docs/matter_server.md).

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
