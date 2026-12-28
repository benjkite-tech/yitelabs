#!/bin/sh
# Rebuilds both Claude skills from the master brand files.
# Run from the repo root: sh brand/skill/build.sh
set -e

# 1. ben-kite-brand: visual brand, with the full references
SKILL=brand/skill/ben-kite-brand
rm -rf "$SKILL/references"
mkdir -p "$SKILL/references"
cp brand/BRAND.md brand/VOICE.md brand/SITE.md brand/tokens.css brand/assets/kite-mark.svg brand/assets/box-kite-mark.svg "$SKILL/references/"
mkdir -p "$SKILL/references/assets"
cp brand/assets/linkedin-banner.png brand/assets/github-header.png "$SKILL/references/assets/"

# 2. ben-writing-style: an exact copy of VOICE.md with skill frontmatter
W=brand/skill/ben-writing-style
mkdir -p "$W"
{
  printf -- '---\n'
  printf 'name: ben-writing-style\n'
  printf 'description: Write or edit any prose in Ben Kite'"'"'s voice, such as Substack essays, LinkedIn and X posts, emails, group messages, website copy and captions. Use it whenever the deliverable is written in Ben'"'"'s name, even if he does not name the style. Not for code, data analysis or quick factual answers.\n'
  printf -- '---\n\n'
  cat brand/VOICE.md
} > "$W/SKILL.md"

cd brand/skill
rm -f ben-kite-brand.skill ben-writing-style.skill
zip -qr ben-kite-brand.skill ben-kite-brand
zip -qr ben-writing-style.skill ben-writing-style
echo "Built ben-kite-brand.skill and ben-writing-style.skill"
