#!/bin/sh
# Somali Agent Team — setup wrapper.
# The real installer is setup.py (one Python file, standard library only,
# identical on Windows, macOS, Linux and Termux). This wrapper only
# finds Python and hands over to it.
#   ./setup/setup.sh [same flags as setup.py]
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "$DIR/setup.py" "$@"
elif command -v python >/dev/null 2>&1; then
  exec python "$DIR/setup.py" "$@"
else
  echo "Python 3 is needed. Install it from https://www.python.org and run this again."
  echo "Python 3 waa loo baahan yahay. Ka soo dejiso https://www.python.org kadibna mar kale socodsii."
  exit 1
fi
