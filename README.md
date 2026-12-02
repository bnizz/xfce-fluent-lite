# xfce-fluent-lite 0.4.0 (preview)

A minimal native XFCE appearance inspired by Windows 11 for Debian XFCE 4.18/4.20 (target, not yet VM-certified). Blue accents, neutral light/dark palettes, 100% scaling, original static assets. No extra runtime packages, daemons, custom compositor, shell replacements, global GTK overrides, or network access. Install from the archive, not an upstream installer.

## Install

As your normal user in the XFCE session:

```sh
./install.sh --apply light --desktop
```

Use `dark` instead of `light` for dark mode. `--desktop` additionally sets the supplied cursor theme, GTK window scaling to 1, window button layout and left-aligned title, and the supplied wallpaper on existing XFDesktop monitor/workspace keys (zoomed; existing wallpaper cycling disabled). If no wallpaper key exists yet, select the supplied image in Desktop Settings. X11 cursor changes may need logout/login. The script does not change DPI, resolution, font, fractional display scaling, keyboard shortcuts, or panel layout.

For theme assets only, run `./install.sh`; for theme/icon activation only use `./install.sh --apply light`. Theme switching: `./apply.sh dark --desktop` or `./apply.sh light --desktop`. Restore original changed properties with `./apply.sh --restore`. The backup retains the values before the first application across subsequent switches; restoring also undoes later manual edits to those same properties. Do not run concurrent apply/restore commands.

## Optional single bottom panel

Save your work and log out of XFCE completely. Switch to a text console (e.g. Ctrl+Alt+F3), sign in as the same user, change to the extracted repository directory, then run:

```sh
./layout.sh --apply
```

Log in to XFCE again. This replaces the user's panel layout with a 48 px bottom taskbar, approximate centered app group, native Applications Menu, Appfinder and other available standard launchers, icon-only running window list, native system tray, clock, session actions and show desktop. It detects already-installed native volume, power and notification panel plugins; no packages are installed. `--menu whisker` selects Whisker only if already available (native Whisker defaults; select the `fluent-lite-start` icon in its preferences). `--extras none` omits optional plugins. Existing panel XML is backed up; existing launcher directories are not overwritten. Restore with `./layout.sh --restore` from a TTY after logout; newly generated launcher files are archived rather than deleted. Restoring overwrites subsequent changes to the panel layout. The script refuses an active XFCE panel/session/xfconfd to avoid cached XML conflicts; if lingering services prevent use, use a fresh VM/profile or the staging option instead. Do not forcibly kill the daemon. Exact centering is not guaranteed because task buttons and tray widths vary.

## Uninstall and upgrade from 0.1

Restore the panel while logged out if applied, log in and restore appearance using `./apply.sh --restore`, then `./uninstall.sh`. If applied through the GUI, manually deselect the themes first. If assets have been edited, uninstall/install refuses conflicting files. System-wide installs (`sudo ./install.sh --system`) install assets only; restore settings for affected users before removing system assets (`sudo ./uninstall.sh --system`).

For an existing v0.1 installation, use the **old archive's** `apply.sh --restore` (if applied) and `uninstall.sh` first, then install this release. For an old system/staging install use its original `uninstall.sh --system` / `--destdir`. No force-overwrite upgrade is included; this intentionally protects local changes.

## Debian live-build

```sh
root=/absolute/path/to/project/config/includes.chroot
./install.sh --destdir "$root"
./defaults.sh --destdir "$root" light
./layout.sh --destdir "$root"
```

The latter two commands are optional and seed a fresh `/etc/skel/.config/xfce4` profile. They refuse existing channel files; merge into your project's defaults manually when necessary. No guessing monitor names: wallpaper selection remains a first-session/configuration task. Live-build user creation must actually copy `/etc/skel`; validate in the target image. Optional panel plugin discovery only works if their desktop definitions exist in the target root at configuration generation time; an empty overlay uses core panel plugins. See `docs/DEBIAN-LIVE.md`.

## Runtime assumptions and limits

Debian standard XFCE session (GTK3, XFWM4, XFConf, XFDesktop, XFCE panel, common shell/coreutils/diffutils/procps/grep/sed). Standard desktop entries for Appfinder and preferred applications, native tray and applets as already present. Adwaita and hicolor are icon fallback themes, normally installed by GTK/XFCE; without them missing icons depend on the remaining system fallback. This theme adds **zero mandatory packages above a normal Debian XFCE desktop**; it does not turn a minimal bare X session into a desktop. Optional extras are never installed automatically. The cursor theme includes common pointer shapes at four sizes and falls back to Adwaita for others. X11 target; Wayland compositor/window decoration behavior is outside this preview. GTK4 CSS remains experimental; libadwaita and GTK2 apps may not follow the theme. Native XFCE components remain responsible for Wi-Fi, Bluetooth, volume, search and notifications. The launcher and tasklist stay separate, unlike Windows 11. No Microsoft artwork or fonts are shipped.

## Develop/test

`python3 tools/generate.py && python3 tools/expand_assets.py` regenerates assets (Pillow is a **developer-only** requirement for the latter). Generated static assets are included. `xvfb-run -a python3 tests/check-gtk3.py` validates GTK3 using the actual library; `python3 tests/test-scripts.py` runs isolated script regressions as a normal user. See STATUS.md for validation results and caveats. The public Kali repository remains design inspiration, not a literal fork: direct Git download was unavailable in this environment, so all bundled assets are independently authored. See docs/UPSTREAM.md.
