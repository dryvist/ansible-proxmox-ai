"""Homebox home-inventory MCP server: read-only GET tools over Homebox's own
v1 REST API (entities, tags, group statistics).

Read-only by construction HERE, not in the credential: a Homebox API key
always carries its creating user's full access (Homebox has no read-only key
or role), so _read refuses every method but GET before the socket is touched,
and no tool exists for any write endpoint. The same shape as
mcp_nautobot_server.py: a thin passthrough, no local state.

Configuration (env): HOMEBOX_URL, HOMEBOX_READ_TOKEN, FASTMCP_SERVER_HOST,
FASTMCP_SERVER_PORT.
"""

import os
import uuid
from urllib.parse import quote

import httpx
from fastmcp import FastMCP

mcp = FastMCP("homebox")


def _validated_id(kind: str, value: str) -> str:
    """Homebox ids are UUIDs, so anything else is refused before it can shape
    the URL path — an id with "/", "?", or whitespace would otherwise route
    the call to a different authenticated GET endpoint. The round-trip also
    rejects non-canonical spellings (braces, uppercase, missing hyphens); the
    surviving id is percent-encoded so it stays exactly the one path segment."""
    try:
        canonical = str(uuid.UUID(value))
    except (TypeError, ValueError):
        raise ValueError(f"{kind} must be a UUID, got {value!r}") from None
    if canonical != value:
        raise ValueError(f"{kind} must be a canonical UUID string, got {value!r}")
    return quote(value, safe="")


async def _read(method: str, path: str, params: dict | None = None) -> dict:
    """Call the Homebox v1 API and return its JSON. GET is the only method
    that passes this guard — an agent asking for a write gets a refused call
    here, never a forwarded request Homebox would happily execute."""
    if method != "GET":
        raise ValueError(f"read-only server: refused {method} {path}")
    async with httpx.AsyncClient(timeout=30) as http:
        resp = await http.get(
            f"{os.environ['HOMEBOX_URL']}{path}",
            headers={"Authorization": f"Bearer {os.environ['HOMEBOX_READ_TOKEN']}"},
            params=params,
        )
        resp.raise_for_status()
        return resp.json()


@mcp.tool
async def search_items(query: str = "", page: int = 1, page_size: int = 20) -> dict:
    """Search the home inventory (name, description, notes, fields). Empty
    query lists everything. Results include locations as well as items; each
    entity's `entityType.isLocation` tells them apart. Paginated: `page`
    (1-based) of `page_size` entities."""
    return await _read("GET", "/api/v1/entities", params={"q": query, "page": page, "pageSize": page_size})


@mcp.tool
async def get_item(item_id: str) -> dict:
    """Fetch one inventory item with all its fields (quantity, price,
    location, tags, warranty details) by its id."""
    return await _read("GET", f"/api/v1/entities/{_validated_id('item_id', item_id)}")


@mcp.tool
async def list_locations() -> dict:
    """List the inventory locations (rooms, shelves, boxes) with their
    item counts."""
    return await _read("GET", "/api/v1/entities/tree")


@mcp.tool
async def get_location(location_id: str) -> dict:
    """Fetch one location by its id, including the items stored there and
    any child locations."""
    return await _read("GET", f"/api/v1/entities/{_validated_id('location_id', location_id)}")


@mcp.tool
async def list_tags() -> dict:
    """List the inventory tags (labels shared across items and locations)."""
    return await _read("GET", "/api/v1/tags")


@mcp.tool
async def group_statistics() -> dict:
    """Inventory totals for the group: item/location/tag counts, total
    purchase value, and breakdowns by category and location."""
    return await _read("GET", "/api/v1/groups/statistics")


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.environ.get("FASTMCP_SERVER_HOST", "0.0.0.0"),
        port=int(os.environ.get("FASTMCP_SERVER_PORT", "8006")),
        # Serve exactly at /mcp/ — the gateway route dials this path, and
        # FastMCP 3's default (/mcp) would 307 it out of the route (same
        # trailing-slash rule as the nautobot/docs/qdrant sidecars).
        path="/mcp/",
    )
