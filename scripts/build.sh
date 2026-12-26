#!/usr/bin/env bash
# Build the downloadable packages into dist/.
#   dist/mentor-skill.zip           Claude.ai: Settings > Capabilities > Skills > Upload
#   dist/mentor-framing-skill.zip   framing an idea before the phase 1 plan
#   dist/mentor-testing-skill.zip   the five gates
#   dist/mentor-coldread-skill.zip  the cold-read companion, uploaded the same way
#   dist/mentor-writing-skill.zip   the writing companion (writing rules)
#   dist/mentor-voice-skill.zip     the voice companion (build, calibrate and check a voice profile)
#   dist/paper-brew-skill.zip       the pack and its decoding
#   dist/mentor-apaquarto-skill.zip the Quarto project and Word output
#   dist/mentor-knowledge.zip  ChatGPT GPT / Gemini Gem / Claude Project: instructions + knowledge files
set -euo pipefail
cd "$(dirname "$0")/.."
SKILL=skills/mentor
VERSION=$(sed -n 's/^  version: "\(.*\)"/\1/p' "$SKILL/SKILL.md")
PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python3 -m unittest discover -s tests || { echo "script tests failed"; exit 1; }
rm -rf dist && mkdir -p dist/mentor-knowledge

# 1. Claude skill zips: the skill folder at the zip root
(cd skills && zip -qr -X ../dist/mentor-skill.zip mentor -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-framing-skill.zip mentor-framing -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-testing-skill.zip mentor-testing -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-coldread-skill.zip mentor-coldread -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-writing-skill.zip mentor-writing -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-voice-skill.zip mentor-voice -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/paper-brew-skill.zip paper-brew -x '*.DS_Store' '*__pycache__*')
(cd skills && zip -qr -X ../dist/mentor-apaquarto-skill.zip mentor-apaquarto -x '*.DS_Store' '*__pycache__*')

# 2. Flat knowledge files for chat apps
K=dist/mentor-knowledge
cp prompts/instructions.md            "$K/instructions.md"
cp "$SKILL/SKILL.md"                  "$K/SKILL.md"
cp "$SKILL"/references/*.md           "$K/"
cp skills/mentor-testing/references/tests.md "$K/tests.md"
# the file layout follows SKILL.md in the chat-app pack (the Gem limit is 10 files)
rm -f "$K/files.md"
{ echo; sed '1s/^# Files/## File layout (references\/files.md)/' "$SKILL/references/files.md"; } >> "$K/SKILL.md"
# revision mode follows the tests (its review mapping) in the chat-app pack
rm -f "$K/revision.md"
{ echo; sed '1s/^# Revision/## Revision mode (審稿回來了)/' "$SKILL/references/revision.md"; } >> "$K/tests.md"
# framings follow the field pack in the chat-app pack
{ echo; sed '1s/^# Framings/## Framings (mentor-framing)/' skills/mentor-framing/references/framings.md; } >> "$K/psychometrics.md"
cp skills/mentor-writing/references/writing.md "$K/writing.md"
# the adversarial pass follows the writing rules in the chat-app pack
{ echo; sed '1s/^# Adversarial drafting/## Adversarial drafting (phase 2)/' skills/mentor-writing/references/adversarial.md; } >> "$K/writing.md"
cp "$SKILL/templates/plan.md"         "$K/plan.md"
# the pack template follows the plan template in the chat-app pack
{ echo; echo '## The pack (templates/pack.md)'; echo; cat "$SKILL/templates/pack.md"; } >> "$K/plan.md"
cp "$SKILL/templates/log.md"          "$K/log.md"
cp "$SKILL/templates/tests-template.md" "$K/tests-template.md"
cp "$SKILL/templates/reviewer-notes.md" "$K/reviewer-notes.md"
(cd dist && zip -qr -X mentor-knowledge.zip mentor-knowledge)

# Checks
chars=$(python3 -c "import sys;print(len(open('prompts/instructions.md',encoding='utf-8').read()))")
[ "$chars" -le 8000 ] || { echo "instructions.md is $chars chars (> 8000, the GPT limit)"; exit 1; }
n=$(ls "$K" | grep -vc instructions.md)
[ "$n" -le 10 ] || { echo "$n knowledge files (> 10, the Gem limit)"; exit 1; }
head -2 "$SKILL/SKILL.md" | grep -q '^name: mentor$' || { echo "SKILL.md name must be 'mentor'"; exit 1; }
head -2 skills/mentor-writing/SKILL.md | grep -q '^name: mentor-writing$' || { echo "mentor-writing SKILL.md name must be 'mentor-writing'"; exit 1; }
head -2 skills/mentor-framing/SKILL.md | grep -q '^name: mentor-framing$' || { echo "mentor-framing SKILL.md name must be 'mentor-framing'"; exit 1; }
head -2 skills/mentor-testing/SKILL.md | grep -q '^name: mentor-testing$' || { echo "mentor-testing SKILL.md name must be 'mentor-testing'"; exit 1; }
head -2 skills/mentor-voice/SKILL.md | grep -q '^name: mentor-voice$' || { echo "mentor-voice SKILL.md name must be 'mentor-voice'"; exit 1; }
head -2 skills/mentor-coldread/SKILL.md | grep -q '^name: mentor-coldread$' || { echo "mentor-coldread SKILL.md name must be 'mentor-coldread'"; exit 1; }
for k in paper-brew mentor-apaquarto; do
  head -2 "skills/$k/SKILL.md" | grep -q "^name: $k\$" || { echo "$k SKILL.md name must be '$k'"; exit 1; }
done
# paper-brew carries copies of two mentor files so it works alone
for f in templates/pack.md scripts/check_pack.py; do
  cmp -s "$SKILL/$f" "skills/paper-brew/$f" || { echo "skills/paper-brew/$f differs from mentor's"; exit 1; }
done

echo "mentor $VERSION"
echo "  dist/mentor-skill.zip      $(wc -c < dist/mentor-skill.zip) bytes"
echo "  dist/mentor-framing-skill.zip    $(wc -c < dist/mentor-framing-skill.zip) bytes"
echo "  dist/mentor-testing-skill.zip    $(wc -c < dist/mentor-testing-skill.zip) bytes"
echo "  dist/mentor-coldread-skill.zip  $(wc -c < dist/mentor-coldread-skill.zip) bytes"
echo "  dist/mentor-writing-skill.zip   $(wc -c < dist/mentor-writing-skill.zip) bytes"
echo "  dist/mentor-voice-skill.zip     $(wc -c < dist/mentor-voice-skill.zip) bytes"
echo "  dist/paper-brew-skill.zip       $(wc -c < dist/paper-brew-skill.zip) bytes"
echo "  dist/mentor-apaquarto-skill.zip $(wc -c < dist/mentor-apaquarto-skill.zip) bytes"
echo "  dist/mentor-knowledge.zip  $(wc -c < dist/mentor-knowledge.zip) bytes ($n knowledge files, instructions $chars chars)"
