# xfce-fluent-lite — 0.1.0 prototype

A minimal, Windows 11-inspired native XFCE appearance for Debian. Neutral light/dark colours, blue accents, static assets, no custom desktop shell or runtime services. This is an independently authored prototype, not a fork or redistribution of either upstream theme. It is ready for a first VM trial, not production validated.

## Quick start

Extract the release archive and run as the desktop user:

```sh
./install.sh
```

Open **Settings → Appearance → Style**, select `Fluent-Lite-Light` or `Fluent-Lite-Dark`, and select `Fluent-Lite` under Icons. In **Settings → Window Manager → Style**, select the matching variant. In Desktop settings, select the matching PNG from `~/.local/share/wallpapers/` (or the equivalent `$XDG_DATA_HOME`). Use the installed default cursor theme. Set display scaling to 1x in Appearance → Settings if necessary (the installer deliberately preserves your existing scale).

Alternatively, from a running XFCE session:

```sh
./install.sh --apply light
./apply.sh dark
./apply.sh --restore
./uninstall.sh
```

The apply helper changes only three existing scalar XFCE settings (GTK theme, window manager theme, icon theme) and saves their initial values under `$XDG_STATE_HOME/xfce-fluent-lite/previous` (default `~/.local/state/…`). If properties are not initialized, use the GUI. It does not change wallpaper, cursor, scaling or panel. Restore will return those three values to the saved snapshot, even if you changed them subsequently. If you applied manually, deselect the theme before uninstalling. Keep the same release directory to uninstall; modified assets are deliberately left alone. An interrupted install can leave partial assets which require manual cleanup; no existing asset is intentionally overwritten.

## System or live-build install

```sh
sudo ./install.sh --system
# No sudo required for staging into a writable directory:
./install.sh --destdir "$PWD/config/includes.chroot"
```

The latter places assets under `config/includes.chroot/usr/share/{themes,icons,wallpapers}`. Installation does not select them for users. See `docs/DEBIAN-LIVE.md` for clean-image defaults and `docs/PANEL.md` for optional native panel layout. No network, apt, compilation, Python or Node needed for installation. Scripts use POSIX sh and standard Debian coreutils/diffutils; apply additionally uses XFCE's existing xfconf-query. No new packages are requested. A functioning XFCE session with its usual GTK runtime and inherited icons is assumed.

## Scope and limitations

- GTK3: original overrides on the embedded Adwaita base; native fallback for widgets not customized. GTK3 CSS parsing tested with a real GTK3 shared library.
- GTK4: experimental static CSS; GTK4 rendering and parser not tested. Some controls may use default styling. libadwaita, GTK2, Qt and independently themed applications are not targeted.
- XFWM4: generated 32px flat title bars, original XPM controls including hover and pressed states; loading/rendering not yet tested in XFWM4.
- Icon overlay: seven original folder/place icons and a custom four-tile Start icon, inherited Adwaita/hicolor for everything else. Not a full Windows icon pack. Existing cursors and fonts intentionally retained. Wallpaper is original abstract blue, not Microsoft's wallpaper.
- Panel and menu: GTK styling included; native layout and wallpaper are optional manual settings. No new panel plugins required. Whisker Menu is optional only if already installed. Native notification, Wi-Fi, Bluetooth and Appfinder retained.
- No automatic scaling or system settings changes. No upstream asset imports, proprietary fonts, or Microsoft logos.

## Developer workflow

`python3 tools/generate.py` regenerates static assets without third-party Python libraries (development only). Edit palette and CSS there, regenerate and run tests. `xvfb-run -a python3 tests/check-gtk3.py` parses all GTK3 stylesheets where GTK3/Xvfb are already present. See `STATUS.md`, `docs/UPSTREAM.md`, and `docs/TEST-PLAN.md` for next steps. The original public repositories were inspected on the web but could not be cloned in the build environment, so no claims about their individual asset licences or byte contents are made.
