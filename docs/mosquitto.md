# Mosquitto

Eclipse Mosquitto is deployed as a Docker Compose project under
`mosquitto_base_dir`. The role renders `mosquitto.conf` and a hashed password
file into the config directory, bind-mounts the config, data and log
directories, and applies the project with `community.docker.docker_compose_v2`.
The container uses host networking by default.

## Listener

By default the broker listens on `127.0.0.1:1883`, so only local clients on
the same host can connect. `mosquitto_port` and `mosquitto_bind_address` move
the listener; any other `mosquitto_network_mode` value publishes
`mosquitto_ports` instead of host networking.

Each listener allows at most `mosquitto_max_connections` clients (1000 by
default) and accepts messages up to `mosquitto_message_size_limit` bytes
(1 MiB by default). The Compose service rotates its JSON stdout logs at 10 MiB
and retains three files.

## Authentication

`mosquitto_users` is required: a non-empty list of `{ name, password }`
entries. The role renders them into `mosquitto.passwd` in the config directory
and hashes the file inside the container with `mosquitto_passwd -U`, which
rewrites every entry with a `sha512-pbkdf2` hash and removes its own backup.
No plaintext password survives the run, and the tasks that handle the
passwords are `no_log`.

The user names and passwords must not contain `":"`; `mosquitto_passwd` splits
on that character, so a colon would silently truncate the credential. Leading
and trailing whitespace is trimmed by `mosquitto_passwd`, so do not pad
passwords with it.

Re-running the role with the same users changes nothing: the role records a
SHA-512 crypt hash of a SHA-256 digest of the serialized user list, using
100,000 rounds and a random 16-character lowercase-hex salt. The root-owned
mode-0600 fingerprint and salt files are stored under `mosquitto_base_dir`.
The hash remains testable against offline guesses, so protect both files and
their backups as credential-sensitive data, and remove both when removing the
role's state. The role regenerates the password file only when the fingerprint
or the file itself changes. Changing a password updates the entry and
restarts the broker so the new credential applies immediately.

## TLS listener

The TLS listener is off by default. Setting `mosquitto_tls_enabled: true`
renders a second listener on `mosquitto_tls_port` (8883 by default) with
`tls_version tlsv1.3`. It binds to `mosquitto_bind_address`, the same address
as the plain listener. `mosquitto_tls_ca`, `mosquitto_tls_cert` and
`mosquitto_tls_key` name files on the target; the role requires them to exist
and mounts them read-only into the container at `/mosquitto/tls/`. TLS key
exchange groups follow the image's OpenSSL defaults.

## Variables

| Variable | Purpose |
| --- | --- |
| `mosquitto_users` | Required. Non-empty list of `{ name, password }` broker users. |
| `mosquitto_port` | TCP port the MQTT listener binds. Defaults to 1883. |
| `mosquitto_bind_address` | Address the listener binds. Defaults to 127.0.0.1. |
| `mosquitto_tls_enabled` | Whether to render the TLS listener. Defaults to false. |
| `mosquitto_tls_port` | TCP port the TLS listener binds. Defaults to 8883. |
| `mosquitto_tls_ca` | CA certificate file, required when TLS is enabled. |
| `mosquitto_tls_cert` | Certificate file, required when TLS is enabled. |
| `mosquitto_tls_key` | Private key file, required when TLS is enabled. |

The remaining variables are documented in
[roles/mosquitto/meta/argument_specs.yml](../roles/mosquitto/meta/argument_specs.yml).

## Example

```yaml
- name: Deploy Mosquitto
  hosts: mosquitto
  roles:
    - role: jacobpevans.home_assistant.mosquitto
      vars:
        mosquitto_users:
          - name: sensor
            password: "{{ vault_mosquitto_sensor_password }}"
          - name: dashboard
            password: "{{ vault_mosquitto_dashboard_password }}"
        # Documentation range (RFC 5737), not a deployment value.
        mosquitto_bind_address: 192.0.2.10
        mosquitto_tls_enabled: true
        mosquitto_tls_ca: /etc/mosquitto/tls/ca.pem
        mosquitto_tls_cert: /etc/mosquitto/tls/cert.pem
        mosquitto_tls_key: /etc/mosquitto/tls/key.pem
```
