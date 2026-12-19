# OpenBao secret domains

These files hold the repository-owned domain and path data for the
`dryvist.homelab.openbao_secrets` role. They live in `inventory/group_vars/all/openbao_secrets/`.

- `inventory/group_vars/all/openbao_secrets/10-domains.yml` lists the fleet domains and their paths.
- `_openbao_secrets_static_optional_domains` names the domains allowed to
  resolve empty instead of failing the play. The contract default is an empty
  list. Each entry is removed as soon as that domain's AppRole and policy are
  applied; it is not a permanent exemption.
- A single path is optional, independently of its domain, when its mapping form
  sets `optional: true`. A 404 on such a path is skipped with a warning that
  names the path. A 403 (the credential is wrong, not the secret absent) and
  every other error still fail. Only the mapping form supports the flag; a bare
  string path is always required.
- A mapping path with `enabled` is fetched only while that expression is true.
  Paths whose read grant is not applied yet stay disabled behind a flag in
  `inventory/group_vars/all/00-core.yml`.
- `mount` defaults to `openbao_secrets_kv_mount`.
