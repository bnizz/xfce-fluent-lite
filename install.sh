#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
mode=user; stage=; variant=; desktop=no
while [ "$#" -gt 0 ]; do
  case "$1" in
    --system) mode=system; shift;;
    --destdir) [ "$#" -ge 2 ] || exit 2; stage=$2; [ -n "$stage" ] || exit 2; mode=system; shift 2;;
    --apply) [ "$#" -ge 2 ] || exit 2; variant=$2; case "$variant" in light|dark) ;; *) exit 2;; esac; shift 2;;
    --desktop) desktop=yes; shift;;
    --help) echo 'Usage: ./install.sh [--system | --destdir /absolute/staging/path] [--apply light|dark [--desktop] (user only)]'; exit 0;;
    *) echo "Unknown option: $1" >&2; exit 2;;
  esac
done
[ "$desktop" = no ] || [ -n "$variant" ] || { echo "--desktop requires --apply" >&2; exit 2; }
case "$stage" in ''|/*) ;; *) echo 'DESTDIR must be absolute' >&2; exit 2;; esac
if [ "$mode" = system ]; then
  [ -z "$variant" ] || { echo 'System install cannot apply user settings' >&2; exit 2; }
  base=${stage%/}/usr/share
else
  [ "$(id -u)" != 0 ] || { echo 'Use --system for root installations' >&2; exit 2; }
  base=${XDG_DATA_HOME:-"$HOME/.local/share"}
fi
case "$base" in /*) ;; *) echo 'Data directory must be absolute' >&2; exit 2;; esac
# Check every destination before copying; never merge or overwrite unknown files.
for item in themes/Fluent-Lite-Light themes/Fluent-Lite-Dark icons/Fluent-Lite icons/Fluent-Lite-Cursors wallpapers/fluent-lite-light.png wallpapers/fluent-lite-dark.png; do
  dest=$base/$item
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    [ ! -L "$dest" ] && diff -qr "$item" "$dest" >/dev/null || { echo "Conflict: $dest (left unchanged)" >&2; exit 1; }
  fi
done
for item in themes/Fluent-Lite-Light themes/Fluent-Lite-Dark icons/Fluent-Lite icons/Fluent-Lite-Cursors wallpapers/fluent-lite-light.png wallpapers/fluent-lite-dark.png; do
  dest=$base/$item
  if [ ! -e "$dest" ]; then
    mkdir -p -- "$(dirname -- "$dest")"
    cp -R -- "$item" "$dest"
  fi
done
printf 'Installed Fluent-Lite assets in %s\n' "$base"
if [ -n "$variant" ]; then
  if [ "$desktop" = yes ]; then ./apply.sh "$variant" --desktop; else ./apply.sh "$variant"; fi
fi
