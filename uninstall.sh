#!/bin/sh
set -eu
bin="$HOME/.local/bin/menu"
dest="$HOME/.local/share/pastel-menu"
if [ -L "$bin" ] || [ ! -f "$bin" ] || ! grep -Fxq 'exec python3 "$HOME/.local/share/pastel-menu/menu.py" "$@"' "$bin"; then
    echo 'Expected launcher not found. Nothing removed.' >&2
    exit 1
fi
rm -- "$bin"
echo 'Launcher removed. Your template and configuration are preserved in ~/.local/share/pastel-menu.'
echo 'You may remove that folder manually after backing up your changes.'
