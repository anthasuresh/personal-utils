#!/usr/bin/env bash
set -euo pipefail

TASKS_DIR="Tasks"
mkdir -p "$TASKS_DIR"
TASKS_FILE="$TASKS_DIR/task_$(date +%Y_%m_%d).json"
tmpfile=$(mktemp)

if [ -f "$TASKS_FILE" ]; then
  jq -r 'to_entries[] | .key as $k | .value[] | ({key: $k, val: .} | @json)' "$TASKS_FILE" 2>/dev/null >> "$tmpfile" || true
fi

current_key="${1:-defaults}"
current_key="${current_key//\"/}"
while IFS= read -r line; do
  line="${line#"${line%%[![:space:]]*}"}"
  line="${line%"${line##*[![:space:]]}"}"
  [ -z "$line" ] && continue

  if [[ "$line" =~ ^@[[:space:]]*\"([^\"]+)\" ]]; then
    current_key="${BASH_REMATCH[1]}"
    continue
  fi

  jq -n --arg key "$current_key" --arg val "$line" '{key: $key, val: $val}' >> "$tmpfile"
done

if [ ! -s "$tmpfile" ]; then
  echo "No tasks provided." >&2
  rm -f "$tmpfile"
  exit 1
fi

jq -s 'group_by(.key) | map({key: .[0].key, value: [.[].val]}) | from_entries' "$tmpfile" > "$TASKS_FILE"

rm -f "$tmpfile"
clear
