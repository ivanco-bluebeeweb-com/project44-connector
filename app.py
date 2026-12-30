"""Extension declaration, capabilities, health check for project44 Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "project44-connector",
    version="0.1.0",
    display_name="project44",
    icon="icon.svg",
    capabilities=["project44:manage"],
    description="Official Imperal connector for project44 (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

# Declared secrets (migrated from imperal.json for SDK 6.21.0 build parity)
ext.secret(name='project44_connector_connections', description='Stored encrypted connections and credentials for project44-connector', required=False)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("project44_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} project44 connection(s) configured." if count else "Not connected yet."
    }
