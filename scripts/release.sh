#!/bin/bash
# Publie une version : compile, notarise (Developer ID) puis crée la release GitHub avec mPIE.zip et son .sha256,
# que la mise à jour automatique de l'appli va chercher. Notes : DEV/_TOOLS/changelogs/mPIE_<version>.txt (4 langues).
# Usage : scripts/release.sh <version>   (ex. 1.2 ; le tag devient v1.2)
set -euo pipefail
cd "$(dirname "$0")/.."
VERSION="${1:?Usage : scripts/release.sh <version>}"
NOTARIZE="/Volumes/OWC 6To/TAF/DEV/_TOOLS/notarize_app.sh"
DIST="$(mktemp -d)"

swift test
VERSION="$VERSION" NO_INSTALL=1 ./build_app.sh
DIST="$DIST" "$NOTARIZE" mPIE.app
(cd "$DIST" && shasum -a 256 mPIE.zip > mPIE.zip.sha256)
python3 "/Volumes/OWC 6To/TAF/DEV/_TOOLS/release_notes.py" mPIE "$VERSION" --sha "$DIST/mPIE.zip.sha256" -o "$DIST/notes.md"
gh release create "v$VERSION" "$DIST/mPIE.zip" "$DIST/mPIE.zip.sha256" --title "mPIE $VERSION" --notes-file "$DIST/notes.md"
rm -rf "$DIST"
git fetch -q --tags origin || true          # l'étiquette de la publication numérote ensuite les builds locaux (build_app.sh)
