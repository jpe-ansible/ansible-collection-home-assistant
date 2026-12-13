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

## Image

| Variable | Purpose | Default |
| --- | --- | --- |
| `matter_server_image` | Matter Server image repository. | `ghcr.io/home-assistant-libs/python-matter-server` |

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
