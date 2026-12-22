"""Read literal prompt bodies from the role's floating v1 catalog for tests."""

from functools import lru_cache
import fcntl
from io import BytesIO
from pathlib import Path
import re
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[2]
CATALOG_REPOSITORY = "https://github.com/jpe-ai-agents/ai-llm-prompts.git"
FRONTMATTER = r"(?s)^---\n.*?\n---\n"


@lru_cache
def catalog_files(catalog_ref, directory="auto-ai-agent"):
    """Archive the current v1 tree without building Nix or contacting a runtime."""
    ref = re.search(r"ai-llm-prompts\?ref=refs/tags/(v1)&", catalog_ref)[1]
    cache_dir = ROOT / ".pytest_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    checkout = cache_dir / f"{directory.replace('/', '-')}-catalog-{ref}.git"
    with (cache_dir / f"{directory.replace('/', '-')}-catalog-{ref}.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not checkout.exists():
            subprocess.run(["git", "init", "--bare", str(checkout)], check=True,
                           capture_output=True, timeout=30)
        subprocess.run(
            ["git", "-C", str(checkout), "-c", "credential.helper=", "fetch",
             "--force", "--depth=1",
             CATALOG_REPOSITORY, f"+refs/tags/{ref}:refs/tags/{ref}"],
            check=True, capture_output=True, timeout=120,
        )
        revision = subprocess.check_output(
            ["git", "-C", str(checkout), "rev-parse", f"refs/tags/{ref}^{{commit}}"],
            text=True, timeout=30,
        ).strip()
        cache = cache_dir / f"{directory.replace('/', '-')}-catalog-{revision}-nested.tar"
        if not cache.exists():
            cache.write_bytes(subprocess.check_output(
                ["git", "-C", str(checkout), "archive", revision, directory,
                 "agents/prompts/hermes/slack-nightly.md"],
                timeout=60,
            ))
    with tarfile.open(fileobj=BytesIO(cache.read_bytes())) as archive:
        return {
            (Path(member.name).name if member.name.startswith(f"{directory}/")
             else member.name): archive.extractfile(member).read().decode()
            for member in archive.getmembers()
            if member.isfile() and member.name.endswith(".md")
            and ((member.name.startswith(f"{directory}/")
                  and member.name.count("/") == directory.count("/") + 1)
                 or member.name == "agents/prompts/hermes/slack-nightly.md")
        }


def prompt_bodies(defaults):
    files = catalog_files(defaults["hermes_agent_prompts_flake_ref"])
    return {
        key: "".join(re.sub(FRONTMATTER, "", files[name]) for name in
                     source.get("prompt_files", [source.get("prompt_file")]))
        for key, source in defaults["hermes_agent_catalog_prompt_sources"].items()
    }
