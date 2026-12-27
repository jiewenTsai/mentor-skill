#!/usr/bin/env bash
# Build the downloadable packages into dist/.
#   dist/mentor-skill.zip           from an idea to the pack       (Claude: Settings > Capabilities > Skills > Upload)
#   dist/mentor-writing-skill.zip   from the pack to the full text, Word, edits, translation, reviewers
#   dist/mentor-coldread-skill.zip  checks a finished text
#   dist/mentor-voice-skill.zip     builds, calibrates and checks a voice profile
#   dist/mentor-knowledge.zip       ChatGPT GPT / Gemini Gem / Claude Project: instructions + knowledge files
set -euo pipefail
cd "$(dirname "$0")/.."
SKILLS="mentor mentor-writing mentor-coldread mentor-voice"
VERSION=$(sed -n 's/^  version: "\(.*\)"/\1/p' skills/mentor/SKILL.md)
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
PY=$(command -v python3 || command -v python); "$PY" -c "" 2>/dev/null || PY=python
"$PY" -m unittest discover -s tests || { echo "script tests failed"; exit 1; }
rm -rf dist && mkdir -p dist/mentor-knowledge

# zip a folder with the folder itself at the root of the zip
pack() {
  "$PY" - "$1" "$2" <<'PYTHON'
import sys, zipfile
from pathlib import Path
folder, out = Path(sys.argv[1]), sys.argv[2]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(folder.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store":
            z.write(f, f.relative_to(folder.parent).as_posix())
PYTHON
}

# 1. Claude skill zips
for k in $SKILLS; do
  head -2 "skills/$k/SKILL.md" | grep -q "^name: $k\$" || { echo "$k SKILL.md name must be '$k'"; exit 1; }
  pack "skills/$k" "dist/$k-skill.zip"
done

# 2. Flat knowledge files for chat apps
K=dist/mentor-knowledge
W=skills/mentor-writing
cp prompts/instructions.md "$K/instructions.md"
cp skills/mentor/SKILL.md "$K/mentor.md"
cp skills/mentor/references/first-test.md skills/mentor/references/framings.md "$K/"
cp skills/mentor/templates/plan.md skills/mentor/templates/pack.md "$K/"
{ cat "$W/SKILL.md"; echo; cat "$W/references/sections.md"; } > "$K/writing.md"
cp "$W/references/revision.md" "$K/revision.md"
{ cat skills/mentor-coldread/SKILL.md; echo; cat skills/mentor-coldread/references/checklist.md; } > "$K/coldread.md"
{ cat skills/mentor-voice/references/voice.md; echo; cat skills/mentor-voice/templates/voice-profile.md; } > "$K/voice.md"
pack "$K" dist/mentor-knowledge.zip

# Checks
chars=$("$PY" -c "print(len(open('prompts/instructions.md',encoding='utf-8').read()))" | tr -d '\r')
[ "$chars" -le 8000 ] || { echo "instructions.md is $chars chars (> 8000, the GPT limit)"; exit 1; }
n=$(ls "$K" | grep -vc instructions.md)
[ "$n" -le 10 ] || { echo "$n knowledge files (> 10, the Gem limit)"; exit 1; }
grep -q "\"version\": \"$VERSION\"" .claude-plugin/plugin.json || { echo "plugin.json is not version $VERSION"; exit 1; }

echo "mentor $VERSION"
for f in dist/*.zip; do echo "  $f  $(wc -c < "$f") bytes"; done
echo "  ($n knowledge files, instructions $chars chars)"
