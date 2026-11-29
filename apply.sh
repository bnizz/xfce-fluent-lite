#!/bin/sh
set -eu
[ "$#" = 1 ] || { echo 'Usage: ./apply.sh light|dark|--restore' >&2; exit 2; }
[ "$(id -u)" != 0 ] || { echo 'Run as your XFCE desktop user' >&2; exit 2; }
command -v xfconf-query >/dev/null || { echo 'XFCE xfconf-query unavailable' >&2; exit 1; }
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/xfce-fluent-lite
prev=$state/previous
get() { xfconf-query -c "$1" -p "$2"; }
setval() { xfconf-query -c "$1" -p "$2" -s "$3"; }
restore() {
  [ -f "$prev" ] || { echo 'No saved settings' >&2; return 1; }
  { IFS= read -r gtk; IFS= read -r wm; IFS= read -r icons; } < "$prev"
  setval xsettings /Net/ThemeName "$gtk" && setval xfwm4 /general/theme "$wm" && setval xsettings /Net/IconThemeName "$icons" || { echo 'Restore incomplete; backup retained' >&2; return 1; }
  rm -- "$prev"
  echo 'Restored saved theme settings.'
}
case "$1" in light) name=Fluent-Lite-Light;; dark) name=Fluent-Lite-Dark;; --restore) restore; exit;; *) exit 2;; esac
base=${XDG_DATA_HOME:-"$HOME/.local/share"}
[ -f "$base/themes/$name/gtk-3.0/gtk.css" ] || [ -f "/usr/share/themes/$name/gtk-3.0/gtk.css" ] || { echo 'Install the theme first' >&2; exit 1; }
# Require initialized scalar properties; no creating properties or replacing config XML.
gtk=$(get xsettings /Net/ThemeName); wm=$(get xfwm4 /general/theme); icons=$(get xsettings /Net/IconThemeName)
for value in "$gtk" "$wm" "$icons"; do case "$value" in ''|*'
'*) echo 'Unexpected XFCE setting; use GUI instead' >&2; exit 1;; esac; done
if [ ! -e "$prev" ]; then
  umask 077; mkdir -p -- "$state"
  (set -C; printf '%s\n' "$gtk" "$wm" "$icons" > "$prev")
fi
if ! { setval xsettings /Net/ThemeName "$name" && setval xfwm4 /general/theme "$name" && setval xsettings /Net/IconThemeName Fluent-Lite; }; then
  echo 'Apply failed; attempting to restore previous settings' >&2
  restore || :
  exit 1
fi
printf 'Applied %s. Restore with ./apply.sh --restore\n' "$name"
