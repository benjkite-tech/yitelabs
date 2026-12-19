#!/bin/sh
# Rebuilds the Claude skill from the master brand files, then zips it for upload to Claude.
# Run from the repo root: sh brand/skill/build.sh
set -e
SKILL=brand/skill/ben-kite-brand
mkdir -p "$SKILL/references"
cp brand/BRAND.md brand/VOICE.md brand/tokens.css brand/assets/kite-mark.svg "$SKILL/references/"
(cd brand/skill && rm -f ben-kite-brand.skill && zip -qr ben-kite-brand.skill ben-kite-brand)
echo "Built brand/skill/ben-kite-brand.skill"
