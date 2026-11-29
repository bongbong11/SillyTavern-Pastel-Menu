#!/bin/sh
set -eu
command -v python3 >/dev/null || { echo 'Python 3 is required.' >&2; exit 1; }
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
dest="$HOME/.local/share/pastel-menu"
bin="$HOME/.local/bin"
if command -v menu >/dev/null 2>&1 || [ -e "$bin/menu" ] || [ -L "$bin/menu" ] || [ -e "$dest" ] || [ -L "$dest" ]; then
    echo 'Existing menu command or installation found. Nothing changed.' >&2
    exit 1
fi
mkdir -p "$bin" "$HOME/.local/share"
mkdir "$dest"
cp "$src/menu.py" "$src/config.json" "$dest/"
cat > "$bin/menu" <<'EOF'
#!/bin/sh
exec python3 "$HOME/.local/share/pastel-menu/menu.py" "$@"
EOF
chmod 700 "$bin/menu"
echo 'Installed: ~/.local/bin/menu'
echo 'If menu is not found, add ~/.local/bin to your PATH.'
