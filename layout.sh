#!/bin/sh
# Offline XFCE panel profile; do not edit live xfconf XML.
set -eu
cd -- "$(dirname -- "$0")"
usage() { echo 'Usage: ./layout.sh --apply | --restore | --destdir /absolute/root [--menu native|whisker] [--extras auto|none]'; }
[ "$#" -ge 1 ] || { usage; exit 2; }
mode=$1; shift; stage=; menu=native; extras=auto
case "$mode" in --destdir) [ "$#" -ge 1 ] || exit 2; stage=$1; shift; case "$stage" in /*) ;; *) exit 2;; esac; [ "$stage" != / ] || exit 2;; --apply|--restore) ;; *) usage; exit 2;; esac
while [ "$#" -gt 0 ]; do
  case "$1" in --menu) [ "$#" -ge 2 ] || exit 2; menu=$2; shift 2;; --extras) [ "$#" -ge 2 ] || exit 2; extras=$2; shift 2;; *) usage; exit 2;; esac
done
case "$menu" in native|whisker) ;; *) exit 2;; esac
case "$extras" in auto|none) ;; *) exit 2;; esac
if [ "$mode" = --destdir ]; then
  cfg=${stage%/}/etc/skel/.config
else
  [ "$(id -u)" != 0 ] || { echo 'Run as desktop user, not root' >&2; exit 2; }
  # Also refuse an active xfconf daemon, even outside the graphical session.
  procs=$(ps -u "$(id -u)" -o comm=)
  if printf '%s\n' "$procs" | grep -Eq '^[[:space:]]*(xfconfd|xfce4-panel|xfce4-session)[[:space:]]*$'; then
    echo 'Log out of XFCE completely; run from a text console (TTY), not an XFCE terminal.' >&2; exit 1
  fi
  cfg=${XDG_CONFIG_HOME:-"$HOME/.config"}
fi
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/xfce-fluent-lite
backup=$state/panel-backup
xml=$cfg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml
[ ! -L "$xml" ] || { echo 'Refusing symlink panel file' >&2; exit 1; }
if [ "$mode" = --restore ]; then
  [ -d "$backup" ] || { echo 'No panel backup' >&2; exit 1; }
  if [ -f "$backup/original.xml" ]; then
    mkdir -p -- "$(dirname -- "$xml")"; cp -- "$backup/original.xml" "$xml"
  else rm -f -- "$xml"; fi
  # Preserve new launcher files rather than delete them; original IDs were unused.
  retired=$(mktemp -d "$state/retired-panel.XXXXXX")
  for id in 403 404 405 406; do
    item=$cfg/xfce4/panel/launcher-$id
    if [ -e "$item" ] || [ -L "$item" ]; then mv -- "$item" "$retired/"; fi
  done
  item=$cfg/xfce4/panel/whiskermenu-402.rc
  if [ -e "$item" ] || [ -L "$item" ]; then mv -- "$item" "$retired/"; fi
  rm -r -- "$backup"; echo 'Restored original panel. Log in again.'; exit 0
fi
# On a live-build overlay the target packages may not be present yet. In that case
# ship only native core panel plugins; optional plugins are detected in a populated root.
plugin() { [ -f "${stage%/}/usr/share/xfce4/panel/plugins/$1.desktop" ]; }
if [ "$menu" = whisker ]; then plugin whiskermenu || { echo 'Whisker plugin not found in target root; use native menu.' >&2; exit 1; }; fi
# Allocate high IDs unlikely to overlap the existing launcher directory. No existing
# launcher files are removed or overwritten. Panel resolves standard desktop IDs.
ids='401 402 403 404 405 406 407 408 409 410'
# Omit missing launcher applications on a populated desktop; an overlay may not
# contain the target packages yet, so use the standard Debian XFCE IDs there.
if [ "$mode" = --apply ] || [ -d "${stage%/}/usr/share/applications" ]; then
  for pair in 403:xfce4-appfinder 404:xfce4-file-manager 405:xfce4-web-browser 406:xfce4-terminal-emulator; do
    id=${pair%:*}; app=${pair#*:}
    if [ ! -f "${stage%/}/usr/share/applications/$app.desktop" ]; then
      ids=$(printf '%s\n' "$ids" | sed "s/ $id / /")
      echo "Skipping unavailable desktop entry: $app" >&2
    fi
  done
fi
if [ "$extras" = auto ]; then
  plugin pulseaudio && ids="$ids 411" || :
  plugin power-manager-plugin && ids="$ids 412" || :
  plugin notification-plugin && ids="$ids 413" || :
fi
ids="$ids 414 415 416"
if [ "$mode" = --apply ]; then
  if [ -f "$xml" ] && grep -Eq 'name="plugin-40[1-9]"|name="plugin-41[0-6]"' "$xml"; then
    echo 'Existing panel uses reserved plugin IDs; not replacing.' >&2; exit 1
  fi
  [ ! -e "$cfg/xfce4/panel/whiskermenu-402.rc" ] || { echo 'Existing Whisker configuration conflicts' >&2; exit 1; }
  for id in $ids; do
    [ ! -e "$cfg/xfce4/panel/launcher-$id" ] || { echo "Existing launcher-$id; restore/remove conflict manually" >&2; exit 1; }
  done
  [ ! -e "$backup" ] || { echo 'Panel already has a saved layout; restore before reapplying.' >&2; exit 1; }
else
  [ ! -e "$xml" ] || { echo "Existing skeleton panel: $xml; left unchanged" >&2; exit 1; }
fi
if [ "$mode" = --destdir ]; then umask 022; else umask 077; fi
mkdir -p -- "$(dirname -- "$xml")"
tmp=$(mktemp "$(dirname -- "$xml")/.fluent-panel.XXXXXX")
trap 'rm -f -- "$tmp"' EXIT HUP INT TERM
{
cat <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<channel name="xfce4-panel" version="1.0">
  <property name="configver" type="int" value="2"/>
  <property name="panels" type="array">
    <value type="int" value="1"/>
    <property name="panel-1" type="empty">
      <property name="position" type="string" value="p=10;x=0;y=0"/>
      <property name="position-locked" type="bool" value="true"/>
      <property name="length" type="uint" value="100"/>
      <property name="length-adjust" type="bool" value="false"/>
      <property name="size" type="uint" value="48"/>
      <property name="icon-size" type="uint" value="24"/>
      <property name="nrows" type="uint" value="1"/>
      <property name="autohide-behavior" type="uint" value="0"/>
      <property name="background-style" type="uint" value="0"/>
      <property name="plugin-ids" type="array">
EOF
for id in $ids; do printf '        <value type="int" value="%s"/>\n' "$id"; done
cat <<'EOF'
      </property>
    </property>
  </property>
  <property name="plugins" type="empty">
    <property name="plugin-401" type="string" value="separator">
      <property name="expand" type="bool" value="true"/>
      <property name="style" type="uint" value="0"/>
    </property>
EOF
if [ "$menu" = native ]; then
cat <<'EOF'
    <property name="plugin-402" type="string" value="applicationsmenu">
      <property name="button-icon" type="string" value="fluent-lite-start"/>
      <property name="show-button-title" type="bool" value="false"/>
      <property name="show-menu-icons" type="bool" value="true"/>
    </property>
EOF
else printf '    <property name="plugin-402" type="string" value="whiskermenu"/>\n'; fi
launcher() { case " $ids " in *" $1 "*) ;; *) return 0;; esac; printf '    <property name="plugin-%s" type="string" value="launcher"><property name="items" type="array"><value type="string" value="%s"/></property></property>\n' "$1" "$2"; }
launcher 403 xfce4-appfinder.desktop
launcher 404 xfce4-file-manager.desktop
launcher 405 xfce4-web-browser.desktop
launcher 406 xfce4-terminal-emulator.desktop
cat <<'EOF'
    <property name="plugin-407" type="string" value="tasklist">
      <property name="grouping" type="uint" value="1"/>
      <property name="show-labels" type="bool" value="false"/>
      <property name="show-handle" type="bool" value="false"/>
      <property name="flat-buttons" type="bool" value="true"/>
    </property>
    <property name="plugin-408" type="string" value="separator">
      <property name="expand" type="bool" value="true"/>
      <property name="style" type="uint" value="0"/>
    </property>
    <property name="plugin-409" type="string" value="systray">
      <property name="square-icons" type="bool" value="true"/>
    </property>
    <property name="plugin-410" type="string" value="separator"><property name="style" type="uint" value="0"/></property>
EOF
for pair in 411:pulseaudio 412:power-manager-plugin 413:notification-plugin; do
  id=${pair%:*}; kind=${pair#*:}
  case " $ids " in *" $id "*) printf '    <property name="plugin-%s" type="string" value="%s"/>\n' "$id" "$kind";; esac
done
cat <<'EOF'
    <property name="plugin-414" type="string" value="clock"/>
    <property name="plugin-415" type="string" value="actions"/>
    <property name="plugin-416" type="string" value="showdesktop"/>
  </property>
</channel>
EOF
} > "$tmp"
if [ "$mode" = --apply ]; then
  mkdir -p -- "$state"; mkdir -- "$backup"
  if [ -f "$xml" ]; then cp -- "$xml" "$backup/original.xml"; fi
else chmod 644 "$tmp"; fi
mv -- "$tmp" "$xml"
echo "Installed optional native panel profile: $xml"
[ "$menu" != whisker ] || echo 'Whisker uses its native defaults; choose fluent-lite-start icon in plugin properties if desired.'
[ "$mode" != --apply ] || echo 'Log in again. To undo, log out and run ./layout.sh --restore.'
