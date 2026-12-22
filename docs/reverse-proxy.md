# Reverse proxy

Running Home Assistant behind a reverse proxy is optional. By default the role
deploys a plain container that serves its web interface directly on port 8123.
When you front it with a proxy, Home Assistant must be told to trust the
proxy, so it records the real client address instead of the proxy's.

## Why not a rendered http package

Home Assistant 2026.12 migrates `http:` YAML into its internal storage once
and ignores the YAML from then on: a stored config plus a leftover `http:`
package raises the `yaml_still_present_after_migration` repair issue, and
YAML support for the `http:` component breaks in 2027.2.0. An instance whose
storage was created without any YAML is marked migrated immediately, so a
rendered package never takes effect on it.

The role therefore no longer renders the `http.yaml` package. It removes
`<home_assistant_config_dir>/packages/http.yaml` on every run, so existing
installs stop raising the repair issue, and manages the settings through Home
Assistant's own HTTP configuration WebSocket API instead. No
`configuration.yaml` change is required.

## How the settings are applied

With `home_assistant_trusted_proxies` and `home_assistant_api_token` set, the
role installs [`homeassistant-cli`][hass-cli] into a dedicated virtualenv on
the target and, once Home Assistant answers its readiness probe:

1. reads `http/config`, which returns the stable config, the pending config
   and the built-in default;
2. stages the desired config with `http/config/configure` when the stable
   config does not already set `use_x_forwarded_for: true` with exactly your
   trusted proxies. The role first waits until Home Assistant reports the
   state `RUNNING`, because the command is refused during startup. Home
   Assistant stores the config as *pending* and restarts to trial it;
3. waits for Home Assistant to answer locally again and, when
   `home_assistant_http_check_url` is set, for that URL to answer HTTP 200
   through the reverse proxy;
4. confirms the trial with `http/config/promote`, which makes the pending
   config stable.

An unpromoted pending config is only a trial: if the promotion never happens
(for example because the check URL never answers, or the run is interrupted),
Home Assistant reverts to the last stable config and restarts on its own, so
a bad configuration cannot lock you out. Re-running the role promotes the
config once the check passes.

Converges are idempotent: when the stable config already carries the desired
settings and no config is pending, nothing is sent.

The WebSocket calls need a long-lived **admin** access token, because the
HTTP configuration commands are admin-only. Create one under your user menu
in Home Assistant (Profile → Security → Long-lived access tokens) and pass it
to the role from a vault; the role hides it with `no_log` and only puts it in
the environment of the `hass-cli` tasks. An empty
`home_assistant_api_token` means the http settings are not managed: the role
then only reports that and changes nothing, even when trusted proxies are
set.

## Variables

| Variable | Purpose |
| --- | --- |
| `home_assistant_trusted_proxies` | CIDR ranges of the proxies to trust, for example `192.0.2.0/24`. Entries without a prefix length get `/32` or `/128`. |
| `home_assistant_api_token` | Long-lived admin access token for the WebSocket calls. Empty (the default) means the http settings are not managed. |
| `home_assistant_http_check_url` | Optional URL that must answer HTTP 200 through the proxy before promotion. Empty means only the local probe. |
| `home_assistant_cli_version` | Version of `homeassistant-cli` installed for the WebSocket calls. |
| `home_assistant_cli_venv` | Virtualenv `homeassistant-cli` is installed into; defaults to `<home_assistant_base_dir>/.hass-cli`. |

## Example

```yaml
- name: Deploy Home Assistant behind a reverse proxy
  hosts: home_assistant
  roles:
    - role: jacobpevans.home_assistant.home_assistant
      vars:
        home_assistant_trusted_proxies:
          - 192.0.2.0/24
        home_assistant_api_token: "{{ vault_home_assistant_api_token }}"
        home_assistant_http_check_url: "https://home-assistant.example.org/"
```

[hass-cli]: https://github.com/home-assistant-ecosystem/home-assistant-cli
