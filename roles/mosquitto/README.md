# mosquitto

Deploys Eclipse Mosquitto with Docker Compose. The role renders a Compose
project under `mosquitto_base_dir`, bind-mounts the config, data and log
directories, and applies it with `community.docker.docker_compose_v2`. It
assumes a running Docker daemon on the target and does not install Docker
itself.

## Usage

`mosquitto_users` is required. Supply a non-empty list of `{ name, password }`
entries; the role renders them into a password file and hashes it inside the
container with `mosquitto_passwd -U`, so no plaintext survives the run:

```yaml
- name: Deploy Mosquitto
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.mosquitto
  vars:
    mosquitto_users:
      - name: example
        password: "{{ vault_example_password }}"
```

To detect user changes, the role stores the SHA-512 crypt hash of the SHA-256
digest of the serialized `{ name, password }` list in
`{{ mosquitto_base_dir }}/.mosquitto-users.fingerprint`. Ansible's
`password_hash` filter uses 100,000 rounds and a random 16-character
lowercase-hex salt, stored separately in
`{{ mosquitto_base_dir }}/.mosquitto-users.fingerprint.salt`. Both files are
owned by root with mode `0600`; the salt is reused on later runs. The hash is
password-derived data that can still be tested against guesses offline, so
protect both files and their backups as credential-sensitive data and remove
both when removing the role's state.
Ansible needs a `password_hash` backend on the control node. This repository
pins `passlib` in [requirements-ci.txt](../../requirements-ci.txt) for Python
environments without a built-in `crypt` implementation.

The MQTT listener binds to `127.0.0.1:1883` by default, so only local clients
on the same host can connect. Set `mosquitto_bind_address`, `mosquitto_port`
or `mosquitto_network_mode` with `mosquitto_ports` to serve other clients.
Each listener allows up to `mosquitto_max_connections` clients (default
`1000`) and accepts messages up to `mosquitto_message_size_limit` bytes
(default `1048576`, or 1 MiB). The Compose service rotates its JSON stdout logs
at 10 MiB and keeps three files.

An optional TLS listener is off by default and binds to the same
`mosquitto_bind_address` as the plain listener. See
[docs/mosquitto.md](../../docs/mosquitto.md) for the TLS variables and the
authentication model.

## Broker identity

- `mosquitto_uid` (default `1883`): UID the broker runs as inside the
  `eclipse-mosquitto` image; owns the password file and log directory.
- `mosquitto_gid` (default `1883`): GID the broker runs as inside the
  `eclipse-mosquitto` image; owns the password file and log directory.

Every role variable is documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
