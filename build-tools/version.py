"""Single source of truth for the app version mark.

Scheme matches the awards chart page mark: one-digit major, optional lowercase
minor letter, then month/year (MM/YY). Displayed as v{APP_VERSION}.

Example: 3b 12/26 → header “v3b 12/26 · 300 DPI”.

Bump the mark when shipping a user-facing change. Note it in CHANGELOG.md.
Do not commit or tag unless asked.
"""
APP_VERSION = "3c 12/26"
