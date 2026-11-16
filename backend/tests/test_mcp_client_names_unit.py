"""The one display-name rule shared by Connected apps and the call reports."""

from __future__ import annotations

import pytest

from app.services.mcp_client_names import NAME_MAX, normalize_client_name


@pytest.mark.parametrize(
    ("reported", "shown"),
    [
        ("codex", "Codex"),
        ("codex-mcp-client", "Codex"),
        ("codex_cli_rs", "Codex"),
        ("opencode", "OpenCode"),
        ("claude-code", "claude-code"),
        ("Claude Code", "Claude Code"),
        ("x" * NAME_MAX, "x" * NAME_MAX),
    ],
)
def test_known_spellings_collapse_and_other_names_pass_through(reported, shown):
    assert normalize_client_name(reported) == shown


@pytest.mark.parametrize(
    "reported",
    [None, 7, "", "   ", "x" * (NAME_MAX + 1), "bad\x00name", "\u202ename", "akb-mcp-client", "akb-mcp"],
)
def test_proxies_and_unusable_values_report_no_app(reported):
    assert normalize_client_name(reported) is None
