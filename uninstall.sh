#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
case "$#:${1-}" in
  0:) [ "$(id -u)" != 0 ] || { echo 'Use --system for root' >&2; exit 2; }; base=${XDG_DATA_HOME:-"$HOME/.local/share"};
    if [ -e "${XDG_STATE_HOME:-$HOME/.local/state}/xfce-fluent-lite/previous" ] || [ -e "${XDG_STATE_HOME:-$HOME/.local/state}/xfce-fluent-lite/previous-v2" ] || [ -e "${XDG_STATE_HOME:-$HOME/.local/state}/xfce-fluent-lite/panel-backup" ]; then echo 'Restore appearance and panel layout first (apply.sh / layout.sh --restore)' >&2; exit 1; fi;;
  1:--system) base=/usr/share;;
  2:--destdir) case "$2" in /*) base=${2%/}/usr/share;; *) exit 2;; esac;;
  *) echo 'Usage: ./uninstall.sh [--system | --destdir /absolute/path]' >&2; exit 2;;
esac
case "$base" in /*) ;; *) exit 2;; esac
# Avoid deleting edited or foreign assets. Manually deselect if applied via GUI.
for item in themes/Fluent-Lite-Light themes/Fluent-Lite-Dark icons/Fluent-Lite icons/Fluent-Lite-Cursors wallpapers/fluent-lite-light.png wallpapers/fluent-lite-dark.png; do
  dest=$base/$item
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    [ ! -L "$dest" ] && diff -qr "$item" "$dest" >/dev/null || { echo "Modified/conflicting asset: $dest; nothing removed" >&2; exit 1; }
  fi
done
for item in themes/Fluent-Lite-Light themes/Fluent-Lite-Dark icons/Fluent-Lite icons/Fluent-Lite-Cursors wallpapers/fluent-lite-light.png wallpapers/fluent-lite-dark.png; do
  rm -rf -- "$base/$item"
done
echo 'Removed matching Fluent-Lite assets.'
