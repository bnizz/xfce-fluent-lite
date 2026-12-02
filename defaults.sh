#!/bin/sh
# Fresh live-build skeleton only: no merging/replacing arbitrary XML.
set -eu
cd -- "$(dirname -- "$0")"
[ "$#" = 3 ] && [ "$1" = --destdir ] || { echo 'Usage: ./defaults.sh --destdir /absolute/root light|dark' >&2; exit 2; }
root=$2; case "$root" in /*) ;; *) exit 2;; esac
[ "$root" != / ] || exit 2
case "$3" in light) name=Fluent-Lite-Light;; dark) name=Fluent-Lite-Dark;; *) exit 2;; esac
root=${root%/}; cfg=$root/etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml
[ -f "$root/usr/share/themes/$name/gtk-3.0/gtk.css" ] || { echo 'Stage assets with install.sh --destdir first' >&2; exit 1; }
for f in xsettings xfwm4; do
  [ ! -e "$cfg/$f.xml" ] && [ ! -L "$cfg/$f.xml" ] || { echo "Existing $cfg/$f.xml: merge manually" >&2; exit 1; }
done
umask 022; mkdir -p -- "$cfg"
(set -C; cat > "$cfg/xsettings.xml" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<channel name="xsettings" version="1.0">
 <property name="Net" type="empty">
  <property name="ThemeName" type="string" value="$name"/>
  <property name="IconThemeName" type="string" value="Fluent-Lite"/>
 </property>
 <property name="Gtk" type="empty"><property name="CursorThemeName" type="string" value="Fluent-Lite-Cursors"/></property>
 <property name="Gdk" type="empty"><property name="WindowScalingFactor" type="int" value="1"/></property>
</channel>
EOF
cat > "$cfg/xfwm4.xml" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<channel name="xfwm4" version="1.0">
 <property name="general" type="empty">
  <property name="theme" type="string" value="$name"/>
  <property name="button_layout" type="string" value="O|HMC"/>
  <property name="title_alignment" type="string" value="left"/>
 </property>
</channel>
EOF
)
echo 'Staged fresh-user appearance defaults. Wallpaper is monitor-specific; set after login or merge a captured profile.'
