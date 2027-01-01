# Calendar Glance CLI

Read-only Microsoft 365 calendar glance for the Midtown toy chest.

Project site: <https://midtown-technology-group.github.io/calendar-glance/>

## Required Scope

- `Calendars.Read`

This toy uses the shared `MTG Shared Microsoft Auth` app registration unchanged.

## Environment

```powershell
$env:CALENDAR_GLANCE_CLIENT_ID='e02be6f7-063a-46a6-b2cc-109d5f51055c'
$env:CALENDAR_GLANCE_TENANT_ID='a3599b15-c39c-4b41-a219-7e24dd5b5190'
$env:CALENDAR_GLANCE_SCOPES='Calendars.Read'
$env:CALENDAR_GLANCE_AUTH_MODE='wam'
$env:CALENDAR_GLANCE_ALLOW_BROKER='true'
```

This toy now shares the Midtown Graph token cache with the other local toys by default, so a successful WAM sign-in in one toy should usually carry across the others. Set `MTG_AUTH_CACHE_NAMESPACE` only when you want a separate cache for testing. If your broker has multiple signed-in Microsoft accounts, set `MTG_AUTH_ACCOUNT_HINT` to the preferred UPN so silent reuse picks the right account before prompting.

## Usage

Run `calendar-glance --help` to see output choices without opening a calendar.
Place `--output` before `agenda`. The default is `interactive` (a table). Use
`--output json` for scripts. An unsupported format exits with status 2 and
lists the choices on stderr before any calendar access.

```powershell
.\invoke.ps1 agenda --days 1
.\invoke.ps1 agenda --calendar "Calendar" --days 7
.\invoke.ps1 --output json agenda --days 3
.\invoke.ps1 agenda --timezone "America/New_York"
```

Agenda output defaults to this machine's local timezone. Set
`CALENDAR_GLANCE_TIMEZONE` or pass `--timezone` to force another IANA timezone.

## Commands

- `agenda`: Show upcoming events from the signed-in user's calendar.

## Windows MSI

GitHub releases can publish a Windows MSI for `calendar-glance`. The MSI installs per-machine under `Program Files` and adds the install folder to the system `PATH`, so installation requires administrator rights. If Windows blocks installation or PATH updates, rerun the installer from an elevated shell or contact IT.

## Project Site

This repo includes a lightweight GitHub Pages site in `docs/`.

## License

GPL-3.0-or-later.
