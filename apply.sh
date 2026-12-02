#!/bin/sh
# Apply only named XFCE properties; retain original values across variant switches.
set -eu
usage() { echo 'Usage: ./apply.sh light|dark [--desktop] | --restore'; }
[ "$#" -ge 1 ] || { usage; exit 2; }
variant=$1; shift; desktop=no
case "$#:${1-}" in 0:) ;; 1:--desktop) desktop=yes;; *) usage; exit 2;; esac
[ "$(id -u)" != 0 ] || { echo 'Run as your XFCE desktop user' >&2; exit 2; }
command -v xfconf-query >/dev/null || { echo 'XFCE xfconf-query unavailable' >&2; exit 1; }
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/xfce-fluent-lite
prev=$state/previous-v2
umask 077
q() { xfconf-query -c "$1" -p "$2"; }
put() { if q "$1" "$2" >/dev/null 2>&1; then xfconf-query -c "$1" -p "$2" -s "$4"; else xfconf-query -c "$1" -p "$2" -n -t "$3" -s "$4"; fi; }
change() {
  # Save before writing. A separate file preserves spaces in wallpaper paths.
  channel=$1; prop=$2; typ=$3; new=$4
  key=$(printf '%s\n' "$channel:$prop" | sha256sum | cut -d ' ' -f 1)
  rec=$prev/$key
  if [ ! -d "$rec" ]; then
    tmp=$(mktemp -d "$prev/.record.XXXXXX") || return 1
    printf '%s\n%s\n%s\n' "$channel" "$prop" "$typ" > "$tmp/meta" || return 1
    if q "$channel" "$prop" > "$tmp/value" 2>/dev/null; then
      [ "$(wc -l < "$tmp/value")" -eq 1 ] || { rm -r "$tmp"; echo "Non-scalar: $prop" >&2; return 1; }
      touch "$tmp/present" || return 1
    else
      listed=$(xfconf-query -c "$channel" -l) || return 1
      if printf '%s\n' "$listed" | grep -Fxq -- "$prop"; then echo "Cannot read existing $prop" >&2; return 1; fi
    fi
    mv -- "$tmp" "$rec" || return 1
  fi
  put "$channel" "$prop" "$typ" "$new" || return 1
}
restore() {
  [ -d "$prev" ] || { echo 'No saved v0.4 appearance settings' >&2; return 1; }
  failed=no
  for rec in "$prev"/*; do
    [ -d "$rec" ] || continue
    { IFS= read -r ch; IFS= read -r prop; IFS= read -r typ; } < "$rec/meta"
    if [ -f "$rec/present" ]; then
      val=$(cat "$rec/value")
      put "$ch" "$prop" "$typ" "$val" || failed=yes
    else
      if listed=$(xfconf-query -c "$ch" -l); then
        if printf '%s\n' "$listed" | grep -Fxq -- "$prop"; then xfconf-query -c "$ch" -p "$prop" -r || failed=yes; fi
      else failed=yes; fi
    fi
  done
  [ "$failed" = no ] || { echo 'Restore incomplete; backup retained' >&2; return 1; }
  rm -r -- "$prev"
  echo 'Restored saved appearance settings.'
}
[ ! -e "$state/previous" ] || { echo 'v0.1 backup exists; use v0.1 apply.sh --restore before upgrading.' >&2; exit 1; }
# Test connectivity before interpreting missing properties as unset.
xfconf-query -c xsettings -l >/dev/null
xfconf-query -c xfwm4 -l >/dev/null
case "$variant" in light) name=Fluent-Lite-Light;; dark) name=Fluent-Lite-Dark;; --restore) [ "$desktop" = no ] || exit 2; restore; exit;; *) usage; exit 2;; esac
base=${XDG_DATA_HOME:-"$HOME/.local/share"}
[ -f "$base/themes/$name/gtk-3.0/gtk.css" ] || base=/usr/share
[ -f "$base/themes/$name/gtk-3.0/gtk.css" ] && [ -f "$base/icons/Fluent-Lite/index.theme" ] || { echo 'Install assets first' >&2; exit 1; }
[ "$desktop" = no ] || { [ -f "$base/icons/Fluent-Lite-Cursors/cursors/left_ptr" ] && [ -f "$base/wallpapers/fluent-lite-$variant.png" ]; } || { echo 'Install v0.4 assets first' >&2; exit 1; }
mkdir -p -- "$prev"
apply() {
  change xsettings /Net/ThemeName string "$name" || return 1
  change xfwm4 /general/theme string "$name" || return 1
  change xsettings /Net/IconThemeName string Fluent-Lite || return 1
  [ "$desktop" = yes ] || return 0
  change xsettings /Gtk/CursorThemeName string Fluent-Lite-Cursors || return 1
  change xsettings /Gdk/WindowScalingFactor int 1 || return 1
  change xfwm4 /general/button_layout string 'O|HMC' || return 1
  change xfwm4 /general/title_alignment string left || return 1
  # Set current XFDesktop monitor/workspace properties, never guess connector names.
  props=$(xfconf-query -c xfce4-desktop -l 2>/dev/null) || props=
  props=$(printf '%s\n' "$props" | grep -E '^/backdrop/screen[0-9]+/monitor[^/]+/workspace[0-9]+/last-image$' || :)
  if [ -z "$props" ]; then echo 'No initialized wallpaper keys; select supplied wallpaper in Desktop Settings after login.' >&2; return 0; fi
  while IFS= read -r prop; do
    stem=${prop%/last-image}
    change xfce4-desktop "$prop" string "$base/wallpapers/fluent-lite-$variant.png" || return 1
    change xfce4-desktop "$stem/image-style" int 5 || return 1
    if q xfce4-desktop "$stem/backdrop-cycle-enable" >/dev/null 2>&1; then change xfce4-desktop "$stem/backdrop-cycle-enable" bool false || return 1; fi
  done <<EOF
$props
EOF
}
if ! apply; then echo 'Apply failed; attempting to restore original settings' >&2; restore || :; exit 1; fi
printf 'Applied %s. Restore with ./apply.sh --restore\n' "$name"
