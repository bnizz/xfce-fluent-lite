# Debian live-build integration

From the extracted source tree:

```sh
./install.sh --destdir /absolute/path/to/live-build/config/includes.chroot
```

This copies static assets only. Do not run the upstream installers in the chroot. No new package list entries are needed for this theme. The target image must already include XFCE and its normal runtime; if a minimal XFCE selection lacks native network/notification/search functionality, the theme neither installs nor replaces that functionality.

For a new image, use the existing project's default-XFCE-settings mechanism. The following are the settings to merge into the clean default profile, not whole replacement XML files:

| xfconf channel | property | value |
|---|---|---|
| xsettings | /Net/ThemeName | Fluent-Lite-Light (or Fluent-Lite-Dark) |
| xsettings | /Net/IconThemeName | Fluent-Lite |
| xfwm4 | /general/theme | Fluent-Lite-Light (or Fluent-Lite-Dark) |

For XFCE builds exposing /Gdk/WindowScalingFactor, use integer 1 for clean-profile defaults; otherwise select 1x through the Appearance GUI. Avoid forcing DPI or changing monitor configuration. Wallpaper defaults depend on XFDesktop monitor/workspace keys; choose and capture the corresponding settings from the clean reference VM, using `/usr/share/wallpapers/fluent-lite-light.png` or dark equivalent, not a home path. Do not add a session-start service. Depending on your build, default configuration may be seeded via `/etc/skel` or XFCE system defaults; do not overwrite Debian's existing channel files wholesale. Test the actual live user creation flow. See PANEL.md for optional configuration.
