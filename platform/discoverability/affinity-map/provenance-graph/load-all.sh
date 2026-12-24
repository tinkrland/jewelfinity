#!/usr/bin/env sh
# apply the affinity graph to a falkordb instance, in order.
# usage: ./load-all.sh [host] [port] [graph]
# requires redis-cli (falkordb speaks the redis protocol).
# the why-layer loads first; the evidence families are separate
# relationship types and the why-layer never depends on them.
set -eu
HOST="${1:-localhost}"; PORT="${2:-6379}"; GRAPH="${3:-affinity}"
dir="$(cd "$(dirname "$0")" && pwd)"
apply() {
  f="$1"
  grep -v '^[[:space:]]*//' "$f" | grep -v '^[[:space:]]*$' | while IFS= read -r stmt; do
    redis-cli -h "$HOST" -p "$PORT" GRAPH.QUERY "$GRAPH" "$stmt" >/dev/null
  done
  echo "applied $(basename "$f")"
}
apply "$dir/load.cypher"
apply "$dir/../corpus-co-occurrence/load-cooccurrence.cypher"
apply "$dir/../corpus-co-occurrence/load-cocuration.cypher"
apply "$dir/../corpus-co-occurrence/load-comerchandised.cypher"
apply "$dir/../corpus-co-occurrence/load-cosimilar.cypher"
echo "graph '$GRAPH' loaded on $HOST:$PORT"
