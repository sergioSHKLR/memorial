"""Single source of truth for the app version (semantic versioning).
build.py injects it into the builder (header, print/PDF title) and make_sw.py puts it in the service-worker cache name.
Bump the PATCH number for fixes, the MINOR number for new features, and the MAJOR number for layout changes that alter existing plates.
Also add an entry to CHANGELOG.md in the same commit and tag the release (git tag vX.Y.Z)."""
APP_VERSION = "3.3.12"
