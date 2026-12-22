# Hermes Webapp and mobile connector

The Hermes gateway Webapp and mobile connector share the per-agent
`hermes_agent_webapp_enabled` switch. The role defaults it to
`tofu_data.hermes_agents[hermes_agent_id].webapp_enabled` and treats an absent
inventory value as `false`.

When enabled, the role renders Hermes' native `webapp` section with the
published `hermes_webapp` service port and the agent's existing public URL. The
Webapp uses the existing self-hosted OAuth issuer and client ID, with
`openid profile email offline_access` scopes. The role sources
`dashboard.trusted_proxies` from `tofu_data.ingress_hosts`; each entry must be
an IP address or subnet because Hermes does not accept hostnames there. A
missing or invalid ingress address fails the enabled converge before the
connector is changed.

The connector is installed and enabled with Hermes' plugin CLI. It comes from the
official plugin repository at the commit in `hermes_agent_mobile_connector_ref`.
Changes notify the gateway restart handler. The post-converge check requests
`GET /api/status` over loopback and requires HTTP 200, `auth_required: true`,
and `self-hosted` in `auth_providers`.

With the switch absent or false, the existing `config.yaml` output is
preserved. This keeps the Webapp off until the OpenTofu contract enables it for
an agent.
