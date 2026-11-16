"""One display name per MCP client, shared by every surface that shows one.

Clients describe themselves with a self-reported ``clientInfo.name``. The same
app reaches AKB under several spellings, and the ``akb-mcp`` stdio proxy
reports its own name when it cannot see the agent behind it. Settings ›
Connected apps (``ai_connections``) and the administrator call reports
(``mcp_monitoring``) must agree on what an app is called, so both normalise
through :func:`normalize_client_name`.
"""

from __future__ import annotations

NAME_MAX = 128

# A proxy fallback identifies no originating agent.
PROXY_CLIENT_NAMES = frozenset({"akb-mcp-client", "akb-mcp"})

_ALIASES = {
    "codex": "Codex",
    "codex-mcp-client": "Codex",
    "codex_cli_rs": "Codex",
    "opencode": "OpenCode",
}


def normalize_client_name(name: object) -> str | None:
    """The name AKB shows for a client's self-reported name, or None.

    None for anything that is not a short printable string, and for the
    proxy's own fallback names. Known spellings of the same app collapse to one
    display name. The length check runs first, so an oversized value costs
    nothing to reject.
    """
    if not isinstance(name, str) or not 0 < len(name) <= NAME_MAX or not name.isprintable() or not name.strip():
        return None
    if name in PROXY_CLIENT_NAMES:
        return None
    return _ALIASES.get(name, name)
