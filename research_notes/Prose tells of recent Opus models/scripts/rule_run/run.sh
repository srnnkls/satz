#!/bin/sh
# usage: run.sh <satz binary> <corpus dir> <out dir>   lints every group under both configurations, four at a time
here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$3"
for c in shipped values; do for g in $(ls "$2"); do echo "$c $g"; done; done |
  xargs -P4 -n2 sh -c '"$1" lint --config "$0/$4.toml" --format json --values "$2/$5" > "$3/$4.$5.json"' "$here" "$1" "$2" "$3"
