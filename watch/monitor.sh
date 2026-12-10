#!/usr/bin/env bash
# Cron monitor entry point for open-weights-watch.
# Prints new news items since the last tick; silent when nothing changed.
set -uo pipefail
exec /usr/bin/python3 "$(dirname "$0")/fetch_news.py"
