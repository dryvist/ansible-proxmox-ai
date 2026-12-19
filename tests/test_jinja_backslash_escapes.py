# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""A Jinja string in YAML holds one backslash for each regex escape or backreference.

Only a double-quoted YAML scalar turns a doubled backslash into one. In a plain,
folded or literal scalar the doubled backslash reaches Jinja as written, and
under ansible-core 2.21 `regex_replace(..., '\\1')` returns the text `\\1`,
`regex_search(..., '\\1')` fails, and `'\\.'` matches a literal backslash.
"""

import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOUBLED = "\\\\"


class TolerantLoader(yaml.SafeLoader):
    """Read any YAML file, including ones that use custom tags such as !vault."""


def keep_value(loader, _suffix, node):
    if isinstance(node, yaml.ScalarNode):
        return loader.construct_scalar(node)
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node, deep=True)
    return loader.construct_mapping(node, deep=True)


TolerantLoader.add_multi_constructor("!", keep_value)


def strings(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value)
    elif isinstance(node, str):
        yield node


def yaml_files():
    listed = subprocess.run(
        ["git", "ls-files", "*.yml", "*.yaml"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    return [ROOT / name for name in listed.stdout.splitlines()]


class JinjaBackslashEscapes(unittest.TestCase):
    def test_no_expression_doubles_a_backslash(self):
        offenders = []
        for path in yaml_files():
            try:
                documents = list(yaml.load_all(path.read_text(encoding="utf-8"), Loader=TolerantLoader))
            except yaml.YAMLError:
                continue
            for document in documents:
                for text in strings(document):
                    if ("{{" in text or "{%" in text) and DOUBLED in text:
                        at = text.index(DOUBLED)
                        offenders.append(f"{path.relative_to(ROOT)}: {text[max(0, at - 30):at + 20]!r}")
        self.assertEqual(sorted(set(offenders)), [])


if __name__ == "__main__":
    unittest.main()
