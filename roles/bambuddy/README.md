# bambuddy

Deploys [Bambuddy](https://github.com/maziggy/bambuddy), the self-hosted Bambu
Lab printer manager, with Docker Compose. Bambuddy controls the printer over
the local network, with no Bambu Cloud, and its web UI works from a phone.
With the OrcaSlicer API sidecar, which the role deploys by default, a model
uploaded from any browser is sliced on the server and printed.

The role renders a Compose project under `bambuddy_base_dir`, bind-mounts the
data and log directories, and applies it with
`community.docker.docker_compose_v2`. It assumes a running Docker daemon on
the target and does not install Docker itself.

## Usage

```yaml
- name: Deploy Bambuddy
  ansible.builtin.import_role:
    name: jacobpevans.home_assistant.bambuddy
  vars:
    bambuddy_timezone: America/New_York
    bambuddy_printers:
      - name: Workshop
        model: P1S
        serial_number: "{{ vault_printer_serial }}"
        ip_address: "{{ printer_address }}"
        access_code: "{{ vault_printer_access_code }}"
```

Each printer must be in **LAN Only Mode** with **Developer Mode** on, set on
the printer's own screen. Bambuddy tests the printer's MQTT connection before
it stores one, so a wrong access code or address fails the run instead of
adding a printer that never connects. Printers are matched by serial number
and only added; change or remove one in the Bambuddy UI.

## What the role owns

- The two containers. Bambuddy uses host networking, as upstream ships it, for
  printer discovery and its virtual printer.
- The slicer settings: `use_slicer_api`, `preferred_slicer` and
  `orcaslicer_api_url`.
- The external address, when `bambuddy_external_url` is set.
- The days Bambuddy keeps its sensor history, when
  `bambuddy_history_retention_days` is above 0. Every other setting stays as
  set in the UI.
- Deleted library retention follows `bambuddy_trash_retention_days` (0 leaves
  the UI value; other trash settings stay as set).
- The printers listed in `bambuddy_printers`, added once.

The slicer sidecar has no login, so the role publishes it on loopback
only.

## Authentication and OIDC

bambuddy_auth_enabled defaults to true. Set bambuddy_admin_password to a
vault-backed password of at least eight characters, with an uppercase letter,
a lowercase letter, a digit and a special character; bambuddy_admin_username
defaults to admin. To enable OIDC, set bambuddy_oidc_issuer_url to an HTTPS
issuer and provide bambuddy_oidc_client_secret; the default provider name is
SSO, client ID is bambuddy, autologin and automatic user creation are on, and
an empty bambuddy_oidc_default_group keeps Bambuddy's Viewers default. The role
keeps OIDC values in a root-only env file. Set bambuddy_external_url to the
address people open, `https://<bambuddy-host>`, and register this callback URI
at the provider: `https://<bambuddy-host>/api/v1/auth/oidc/callback`.

## Data

`bambuddy_data_dir` holds Bambuddy's database, including the printers' access
codes. The role creates it with mode `0700`, owned by `bambuddy_puid`, and
never deletes or overwrites its contents. Back it up with the rest of the
host.

## Variables

See [meta/argument_specs.yml](meta/argument_specs.yml).
