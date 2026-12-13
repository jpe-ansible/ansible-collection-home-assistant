# Reverse proxy

Running Home Assistant behind a reverse proxy is optional. By default the role
deploys a plain container that serves its web interface directly on port 8123.
When you front it with a proxy, Home Assistant must be told to trust the
proxy, so it records the real client address instead of the proxy's.

## What the role renders

Setting `home_assistant_trusted_proxies` to a non-empty list makes the role
render `<home_assistant_config_dir>/packages/http.yaml`:

```yaml
http:
  use_x_forwarded_for: false
  trusted_proxies:
    - 192.0.2.0/24
```

The file is a Home Assistant
[package](https://www.home-assistant.io/docs/configuration/packages/), so the
role never needs to own your whole `configuration.yaml`. Clearing
`home_assistant_trusted_proxies` removes the file again.

The role restarts the container whenever the rendered package changes, so the
new settings apply on the next converge.

## Required configuration.yaml change

Home Assistant only loads the packages directory when `configuration.yaml`
includes it. Add the following under the `homeassistant` key:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

Without this include the rendered package is ignored.

## Variables

| Variable | Purpose |
| --- | --- |
| `home_assistant_trusted_proxies` | CIDR ranges of the proxies to trust, for example `192.0.2.0/24`. |
| `home_assistant_use_x_forwarded_for` | Read the client IP from `X-Forwarded-For`; enable when the proxy sets that header. |

## Example

```yaml
- name: Deploy Home Assistant behind a reverse proxy
  hosts: home_assistant
  roles:
    - role: jacobpevans.home_assistant.home_assistant
      vars:
        home_assistant_trusted_proxies:
          - 192.0.2.0/24
        home_assistant_use_x_forwarded_for: true
```
