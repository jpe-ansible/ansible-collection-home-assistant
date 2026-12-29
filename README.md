# Home Assistant

Ansible collection that deploys Home Assistant Container with Docker Compose.

## Supported systems

| Role | Purpose | Systems |
| --- | --- | --- |
| [airconnect](roles/airconnect/README.md) | Deploys the AirConnect AirPlay bridge with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [bambuddy](roles/bambuddy/README.md) | Deploys Bambuddy, a local Bambu Lab printer manager, with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [esphome](roles/esphome/README.md) | Deploys ESPHome with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [home_assistant](roles/home_assistant/README.md) | Deploys Home Assistant Container with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [matter_server](roles/matter_server/README.md) | Deploys the Matter Server with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [mosquitto](roles/mosquitto/README.md) | Deploys Eclipse Mosquitto with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [music_assistant](roles/music_assistant/README.md) | Deploys Music Assistant with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [ring_mqtt](roles/ring_mqtt/README.md) | Deploys ring-mqtt, the Ring-to-MQTT bridge, with Docker Compose. | Debian 12, 13; Ubuntu 22.04, 24.04 |
| [wyoming](roles/wyoming/README.md) | Deploys Wyoming Whisper speech-to-text and Piper text-to-speech. | Debian 12, 13; Ubuntu 22.04, 24.04 |

Systems are those that the role metadata declares or a Molecule scenario runs.

## Tested with

- `ansible-core` 2.21 and 2.22

## Install

Add this collection to `requirements.yml`:

```yaml
collections:
  - name: https://github.com/jpe-ansible/ansible-collection-home-assistant.git
    type: git
    version: v0
```

To build and install locally:

```sh
ansible-galaxy collection build
ansible-galaxy collection install ./jacobpevans-home_assistant-*.tar.gz
```

The role deploys containers, so it also needs the collection in this
repository's [requirements.yml](requirements.yml): `community.docker`.

## Usage

```yaml
- name: Deploy Home Assistant
  hosts: all
  roles:
    - jacobpevans.home_assistant.home_assistant
```

The role assumes a running Docker daemon on the target. By default the
container uses host networking and serves its web interface on port 8123.

Behind a reverse proxy, set `home_assistant_trusted_proxies` and a
long-lived admin access token in `home_assistant_api_token` — see
[docs/reverse-proxy.md](docs/reverse-proxy.md):

```yaml
- name: Deploy Home Assistant behind a reverse proxy
  hosts: home_assistant
  roles:
    - role: jacobpevans.home_assistant.home_assistant
      vars:
        home_assistant_trusted_proxies:
          - 192.0.2.0/24
        home_assistant_api_token: "{{ vault_home_assistant_api_token }}"
```

Every role variable is documented in the role's
[meta/argument_specs.yml](roles/home_assistant/meta/argument_specs.yml).

## Test

```sh
molecule test -s home_assistant
molecule test -s mosquitto
```

## Support and contributing

- Issues: [GitHub Issues](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues)
- Code of conduct: [Ansible Code of Conduct](https://docs.ansible.com/ansible/latest/community/code_of_conduct.html)
- Releases: semantic versioning; changelog in [CHANGELOG.md](CHANGELOG.md)
- Contributing: [Ansible collection guide](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html)

## License

Apache-2.0
