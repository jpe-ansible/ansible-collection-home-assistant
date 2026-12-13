# Wyoming voice services

The `wyoming` role deploys the Wyoming Whisper speech-to-text and Wyoming
Piper text-to-speech services in one Docker Compose project. Either service
can be disabled, but at least one must remain enabled. The role assumes a
running Docker daemon on the target and does not install Docker.

Each enabled service has a persistent host data directory mounted at `/data`.
Whisper downloads its selected model there; Piper downloads its selected
voice there. The role creates these directories with mode `0755` and does not
delete their contents.

## Network access from Home Assistant

By default, Whisper publishes TCP port `10300` and Piper publishes TCP port
`10200` on `wyoming_bind_address`, which defaults to `127.0.0.1`. Home Assistant
must be able to reach the configured bind address and port for the selected
service. The loopback default works for clients in the host's network
namespace. If Home Assistant runs in a separate container network namespace,
configure a host address and Docker networking arrangement that Home
Assistant can reach, and set `wyoming_bind_address` accordingly.

## Model and voice arguments

The role passes only the documented container arguments for the pinned
images. Whisper receives `--model <name>` and `--language <code>`; its default
model is `tiny-int8` and its default language is `en`. Piper receives
`--voice <name>`; its default voice is `en_US-lessac-medium`. The images supply
their own Wyoming TCP URI and `/data` directory arguments.

## Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `wyoming_base_dir` | `/opt/wyoming` | Directory holding the Compose project. |
| `wyoming_whisper_data_dir` | `{{ wyoming_base_dir }}/whisper` | Persistent Whisper model directory mounted at `/data`. |
| `wyoming_piper_data_dir` | `{{ wyoming_base_dir }}/piper` | Persistent Piper model directory mounted at `/data`. |
| `wyoming_bind_address` | `127.0.0.1` | Host address on which enabled services publish their ports; Home Assistant must reach it. |
| `wyoming_whisper_port` | `10300` | Published host TCP port for Whisper. |
| `wyoming_piper_port` | `10200` | Published host TCP port for Piper. |
| `wyoming_whisper_enabled` | `true` | Deploy the Whisper service. |
| `wyoming_whisper_image` | `rhasspy/wyoming-whisper` | Whisper container image repository. |
| `wyoming_whisper_version` | `3.12.0` | Whisper image tag. |
| `wyoming_whisper_model` | `tiny-int8` | Value passed to Whisper's `--model` argument. |
| `wyoming_whisper_language` | `en` | Value passed to Whisper's `--language` argument. |
| `wyoming_piper_enabled` | `true` | Deploy the Piper service. |
| `wyoming_piper_image` | `rhasspy/wyoming-piper` | Piper container image repository. |
| `wyoming_piper_version` | `2.5.6` | Piper image tag. |
| `wyoming_piper_voice` | `en_US-lessac-medium` | Value passed to Piper's `--voice` argument. |

Every role variable is documented in
[roles/wyoming/README.md](../roles/wyoming/README.md) and
[roles/wyoming/meta/argument_specs.yml](../roles/wyoming/meta/argument_specs.yml).

## Example

```yaml
- name: Deploy Wyoming speech services
  hosts: all
  roles:
    - role: jacobpevans.home_assistant.wyoming
      vars:
        wyoming_bind_address: 192.0.2.10
        wyoming_whisper_model: tiny-int8
        wyoming_piper_voice: en_US-lessac-medium
```
