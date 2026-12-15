#!/bin/sh
set -eu

ollama serve &
server_pid=$!

cleanup() {
  kill "$server_pid" 2>/dev/null || true
  wait "$server_pid" 2>/dev/null || true
}
trap cleanup TERM INT

for attempt in $(seq 1 60); do
  if ollama list >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

if ! ollama list >/dev/null 2>&1; then
  echo "Ollama server did not become ready." >&2
  exit 1
fi

if ! ollama list | grep -q "^${OLLAMA_MODEL}[[:space:]]"; then
  ollama pull "$OLLAMA_MODEL"
fi

wait "$server_pid"
