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

The role keeps an unsalted SHA-256 fingerprint of the user list (root-only,
mode 0600) to detect changes, so passwords should be long random values from a
secret store, not memorable ones.

The MQTT listener binds to `127.0.0.1:1883` by default, so only local clients
on the same host can connect. Set `mosquitto_bind_address`, `mosquitto_port`
or `mosquitto_network_mode` with `mosquitto_ports` to serve other clients.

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
