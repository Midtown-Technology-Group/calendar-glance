from __future__ import annotations

import os
from enum import Enum
from typing import Annotated
from zoneinfo import ZoneInfoNotFoundError

import typer
from mtg_microsoft_auth import GraphAuthSession, GraphClient
from tzlocal import get_localzone_name

from calendar_glance_cli.config import (
    REQUIRED_SCOPE,
    has_required_scope,
    load_auth_config,
)
from calendar_glance_cli.output import OutputRenderer
from calendar_glance_cli.repository import CalendarRepository
from calendar_glance_cli.service import CalendarGlanceService

app = typer.Typer(help="Read-only Microsoft 365 calendar glance.")
FALLBACK_TIMEZONE = "UTC"


def default_timezone() -> str:
    return os.environ.get("CALENDAR_GLANCE_TIMEZONE") or get_localzone_name() or FALLBACK_TIMEZONE


def build_service() -> CalendarGlanceService:
    session = GraphAuthSession(load_auth_config())
    client = GraphClient(session)
    repo = CalendarRepository(client)
    return CalendarGlanceService(repo)


def _renderer(output: str, timezone_name: str | None) -> OutputRenderer:
    try:
        return OutputRenderer(mode=output, timezone_name=timezone_name or default_timezone())
    except (ZoneInfoNotFoundError, ValueError, OSError):
        typer.echo("Cannot load the agenda timezone. Try --timezone UTC.", err=True)
        raise typer.Exit(code=1) from None


def _require_scope() -> None:
    if has_required_scope():
        return
    typer.echo(
        f"This command needs {REQUIRED_SCOPE}. Set CALENDAR_GLANCE_SCOPES={REQUIRED_SCOPE} "
        "before running the calendar glance toy."
    )
    raise typer.Exit(code=2)


class OutputMode(str, Enum):
    INTERACTIVE = "interactive"
    JSON = "json"


@app.callback()
def root(
    ctx: typer.Context,
    output: Annotated[OutputMode, typer.Option("--output", "-o")] = OutputMode.INTERACTIVE,
) -> None:
    ctx.obj = {"output": output.value}


@app.command("agenda")
def agenda(
    ctx: typer.Context,
    days: int = typer.Option(1, "--days", min=1, max=30),
    limit: int = typer.Option(20, "--limit", "-n", min=1, max=100),
    calendar_name: str | None = typer.Option(None, "--calendar"),
    timezone_name: str | None = typer.Option(
        None,
        "--timezone",
        "-z",
        help="IANA timezone for rendered event times. Defaults to this machine's timezone.",
    ),
) -> None:
    _require_scope()
    renderer = _renderer(ctx.obj["output"], timezone_name)
    rows = build_service().agenda(days=days, limit=limit, calendar_name=calendar_name)
    renderer.render_events(rows)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
