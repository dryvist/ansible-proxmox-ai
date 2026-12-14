"""Shared inventory expression resolver for offline Pepper identity tests."""
import ast
import importlib.util
import os
import re
from pathlib import Path

import yaml
from ansible.plugins.filter.core import FilterModule
from jinja2 import Environment, StrictUndefined

from _role_files import role_defaults

ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / 'roles/hermes_agent'


def _secret_path_filter():
    """The dryvist.homelab.secret_path filter from the installed collection (requirements.yml)."""
    roots = os.environ.get('ANSIBLE_COLLECTIONS_PATH', '').split(os.pathsep)
    for root in [*filter(None, roots), str(Path.home() / '.ansible/collections')]:
        source = Path(root) / 'ansible_collections/dryvist/homelab/plugins/filter/secret_path.py'
        if source.exists():
            spec = importlib.util.spec_from_file_location('dryvist_homelab_secret_path', source)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module.secret_path
    raise LookupError('dryvist.homelab is not installed: run ansible-galaxy install -r requirements.yml')


def resolve(name, context):
    values = role_defaults(ROLE)
    for path in sorted((ROOT / 'inventory/group_vars/hermes_agent_group').glob('*.yml')):
        values.update(yaml.safe_load(path.read_text()))
    roster = yaml.safe_load((ROOT / 'inventory/group_vars/all/openbao_secrets/11-roster-domains.yml').read_text())
    values['openbao_secrets_youtrack_url_path'] = roster['openbao_secrets_youtrack_url_path']
    values.update(context)
    env = Environment(undefined=StrictUndefined)
    env.filters['dryvist.homelab.secret_path'] = _secret_path_filter()
    env.filters['combine'] = lambda left, right: {**left, **right}
    env.filters['mandatory'] = lambda value, message='': value
    # Ansible's core filters, for role defaults that compose other defaults'
    # expressions (owned roster slugs -> bundle output).
    _core_filters = FilterModule().filters()
    env.filters.update(dict2items=_core_filters['dict2items'],
                       extract=_core_filters['extract'])
    # Ansible's bool filter: rendered group vars arrive as the strings 'True' or 'False'.
    env.filters.update(bool=lambda x: x if isinstance(x, bool) else str(x).strip().lower() in ('true', 'yes', 'on', '1'),
                       trim=lambda x: str(x).strip(),
                       regex_replace=lambda x, pattern, replacement='': re.sub(pattern, replacement, str(x)))
    env.globals['lookup'] = lambda kind, key: context.get('environment', {}).get(key, '')

    def render(value, key, stack):
        if isinstance(value, dict):
            return {k: render(v, key, stack) for k, v in value.items()}
        if isinstance(value, list):
            return [render(v, key, stack) for v in value]
        if not isinstance(value, str) or '{{' not in value:
            return value
        deps = set(re.findall(r'\b(?:hermes_agent_|openbao_secrets_youtrack_)\w+', value)) - {key}
        deps.update(set(re.findall(r'\b(?:bao_local_llm_secrets|bao_apps_secrets|openbao_secrets_by_domain)\b', value)))
        ctx = dict(context)
        for dep in deps:
            if dep not in stack and dep in values:
                ctx[dep] = as_object(evaluate(dep, (*stack, key)))
        return env.from_string(value).render(ctx)

    # Ansible turns a rendered dict or list literal back into the object it names.
    def as_object(rendered):
        if isinstance(rendered, str) and rendered.strip()[:1] in ('{', '['):
            try:
                return ast.literal_eval(rendered.strip())
            except (ValueError, SyntaxError):
                pass
        return rendered

    # Resolve dependencies explicitly without evaluating unrelated defaults
    # that require live infrastructure.
    def evaluate(key, stack=()):
        if key in context:
            return context[key]
        return render(values[key], key, stack)

    return evaluate(name)
