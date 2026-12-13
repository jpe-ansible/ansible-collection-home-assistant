# ring-mqtt

[ring-mqtt](https://github.com/tsightler/ring-mqtt) bridges Ring alarm and
camera devices to an MQTT broker and serves RTSP livestreams through the
go2rtc gateway embedded in the image. The role deploys it with Docker Compose.
This document covers the pieces that are not obvious from the role variables:
the state file, the web UI, the ports and host networking.

## The state file is owned by ring-mqtt

`ring-mqtt` writes and rotates `ring-state.json` in the data directory itself.
It holds the Ring refresh token, the system id and the per-device state, and
the container rewrites it whenever the token changes.

The role never templates, overwrites or removes that file. Its tasks only
create the base and data directories with `state: directory` and render
`config.json`; the contents of the data directory are left alone. That keeps a
running deployment's session intact across converges.

You seed the refresh token once, by one of:

- copying a `ring-state.json` from a previous install into the data directory, or
- generating it through the web UI the container serves on port 55123 (below).

After seeding, `ring-mqtt` takes over and the role continues to leave the file
untouched on every later run.

## Seeding through the web UI

Without a valid token, `ring-mqtt` starts but cannot reach the Ring service. It
logs that it has no token and serves a web UI on port **55123** where you can
sign in to Ring and let the container generate the refresh token for you. This
is the easiest way to seed a fresh install.

```text
http://<host>:55123
```

Once a token exists the web UI is no longer needed; the container talks to Ring
directly over MQTT and RTSP.

## Ports and host networking

`ring_mqtt_network_mode` defaults to `host`. ring-mqtt serves RTSP camera
streams on port **8554** and the seeding web UI on port **55123**; with host
networking both are reachable on the host without publishing individual ports,
which is what the upstream project documents for the camera streams.

When you set `ring_mqtt_network_mode` to anything other than `host`, the role
publishes `ring_mqtt_ports` instead (defaulting to `8554:8554` and
`55123:55123`).

## Required variables

`ring_mqtt_mqtt_host`, `ring_mqtt_mqtt_user` and `ring_mqtt_mqtt_password` have
no defaults: they build the `mqtt_url` in the rendered `config.json`. The
password is a credential, so set it from your secret store and never commit it.
Special characters in the broker username or password are percent-encoded in
the rendered URL, as the upstream configuration requires.

The optional `ring_mqtt_livestream_user`, `ring_mqtt_livestream_pass` and
`ring_mqtt_disarm_code` are also credentials when set; each is rendered by a
`no_log` task and omitted from `config.json` when left empty.

## Example

```yaml
- name: Deploy ring-mqtt
  hosts: ring_mqtt
  roles:
    - role: jacobpevans.home_assistant.ring_mqtt
      vars:
        ring_mqtt_mqtt_host: 192.0.2.10
        ring_mqtt_mqtt_port: 1883
        ring_mqtt_mqtt_user: ring-mqtt
        ring_mqtt_mqtt_password: "{{ vault_ring_mqtt_mqtt_password }}"
```

The broker address above is a documentation range (RFC 5737); replace it with
your broker. Every role variable is documented in
[`meta/argument_specs.yml`](../roles/ring_mqtt/meta/argument_specs.yml).
