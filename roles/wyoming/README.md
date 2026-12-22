# wyoming

Deploys Wyoming Whisper speech-to-text and Wyoming Piper text-to-speech as an
optional pair of services in one Docker Compose project. Each enabled service
has a persistent host data directory bind-mounted at `/data` for downloaded
models. The role assumes a running Docker daemon on the target and does not
install Docker itself.

## Usage

Use the collection role from a playbook:

```yaml
- name: Deploy Wyoming voice services
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.wyoming
```

At least one of `wyoming_whisper_enabled` and `wyoming_piper_enabled` must be
true. Both default to true. The services publish TCP ports 10300 and 10200 by
default on `wyoming_bind_address` (`127.0.0.1`). Home Assistant must be able to
reach the configured bind address and port for each enabled service. With the
default loopback binding, clients must share the host's network namespace; for
separate container network namespaces, configure a reachable host address and
bind the service accordingly.

The default Whisper model is `tiny-int8`, with language `en`. The default
Piper voice is `en_US-lessac-medium`. Both services download their models into
their own data directory and retain those files across role runs.

Piper sees only the cores that are online on the target, so it starts a
matching number of threads when the target is itself a container guest.

## Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `wyoming_base_dir` | `/opt/wyoming` | Directory holding the Compose project. |
| `wyoming_whisper_data_dir` | `{{ wyoming_base_dir }}/whisper` | Persistent Whisper model directory mounted at `/data`. |
| `wyoming_piper_data_dir` | `{{ wyoming_base_dir }}/piper` | Persistent Piper model directory mounted at `/data`. |
| `wyoming_bind_address` | `127.0.0.1` | Host address on which enabled services publish their ports. |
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

Every role variable is also documented in
[meta/argument_specs.yml](meta/argument_specs.yml).
