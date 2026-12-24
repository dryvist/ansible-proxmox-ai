"""Shared fixtures for isolated egress tests."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
# Each isolated identity reads the shared YouTrack URL leaf through its own AppRole.
PRIMARY_SECRET_PATH = '/v1/config/data/youtrack/main'


def roster_domains():
    return yaml.safe_load((ROOT / 'inventory/group_vars/all/openbao_secrets/11-roster-domains.yml').read_text())


@pytest.fixture
def endpoint_store():
    """Exercise the shared AppRole reader against a loopback-only KV v2 fixture."""
    state = dict(data={}, status=200, requests=[], role_logins=[], read_tokens=[])

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            state['requests'].append(self.path)
            path = urlsplit(self.path).path
            if path == '/v1/sys/health':
                status, data = 200, {'initialized': True, 'sealed': False, 'standby': False}
            elif path == '/v1/auth/token/lookup-self':
                assert self.headers.get('X-Vault-Token') == 'fixture-approle-token'
                status, data = 200, {'data': {'policies': ['fixture-reader']}}
            elif path == PRIMARY_SECRET_PATH:
                state['read_tokens'].append(self.headers.get('X-Vault-Token'))
                assert self.headers.get('X-Vault-Token') == 'fixture-approle-token'
                values = {field: state['data'][field]
                          for field in ('YOUTRACK_MAIN_URL',) if field in state['data']}
                status, data = state['status'], {'data': {'data': values, 'metadata': {}}}
            else:
                status, data = 404, {'errors': ['Unexpected fixture path']}
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def do_POST(self):
            path = urlsplit(self.path).path
            content_length = int(self.headers.get('Content-Length', '0'))
            body = self.rfile.read(content_length)
            state['requests'].append(self.path)
            if path == '/v1/auth/approle/login':
                state['role_logins'].append(json.loads(body))
                status, data = 200, {'auth': {
                    'client_token': 'fixture-approle-token',
                    'accessor': 'fixture-accessor',
                    'policies': ['fixture-reader'],
                    'token_policies': ['fixture-reader'],
                    'lease_duration': 3600,
                    'renewable': True,
                }}
            else:
                status, data = 404, {'errors': ['Unexpected fixture path']}
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def log_message(self, *_):
            pass

    server = ThreadingHTTPServer(('localhost', 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f'http://localhost:{server.server_port}', state
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
