#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELEASES_DIR="$PROJECT_DIR/releases"
VERSION="${1:?Usage: ./deploy/deploy.sh VERSION}"
SOURCE_DIR="$PROJECT_DIR/app"
TARGET_DIR="$RELEASES_DIR/$VERSION"

if [[ -d "$TARGET_DIR" ]]; then
    echo "Release already exists: $TARGET_DIR"
    exit 1
fi

mkdir -p "$TARGET_DIR"
cp -r "$SOURCE_DIR/." "$TARGET_DIR/"

python3 -m py_compile "$TARGET_DIR/app.py"

echo "Deployment package created: $TARGET_DIR"
echo "Run it with:"
echo "python3 $TARGET_DIR/app.py"
