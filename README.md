# xfce-fluent-lite 0.4.0 (preview)

A minimal native XFCE appearance inspired by Windows 11 for Debian XFCE 4.18/4.20 (target, not yet VM-certified). Blue accents, neutral light/dark palettes, 100% scaling, original static assets. No extra runtime packages, daemons, custom compositor, shell replacements, global GTK overrides, or network access. Install from the archive, not an upstream installer.

I've progressed **xfce-fluent-lite to v0.4.0**, incorporating the planned improvements to the taskbar, Start menu, icon coverage, cursors, installer and Debian integration.

I've prioritised a more complete implementation over incremental releases, while maintaining the requirement for zero mandatory additional packages on a standard Debian XFCE desktop.

**xfce-fluent-lite-0.4.0.tar.gz**

511 KB · 265 archive entriesComplete source, generated assets, installation scripts and documentation.

Development preview

Download xfce-fluent-lite v0.4.0

## **1. What's changed since v0.1.0**

| Feature                       | v0.1.0       | v0.4.0                    |
| ----------------------------- | ------------ | ------------------------- |
| Light and dark themes         | Yes          | Refined                   |
| GTK3 styling                  | Basic        | Expanded                  |
| GTK4 styling                  | Experimental | Experimental              |
| XFWM4 decorations             | Yes          | Yes                       |
| Thunar styling                | Basic        | Expanded icons            |
| Centred taskbar               | Manual       | Automated profile         |
| Start menu                    | Manual       | Automated profile         |
| Whisker Menu                  | Manual       | Optional detection        |
| Application launchers         | Manual       | Automated                 |
| Application and file icons    | 8            | 40                        |
| Mouse cursor assets           | None         | 46                        |
| Wallpaper activation          | Manual       | Automated where supported |
| 100% GTK scaling              | Manual       | Automated                 |
| Configuration backup          | Basic        | Expanded                  |
| Configuration restoration     | Basic        | Expanded                  |
| Debian live-build defaults    | Manual       | Automated profile         |
| Mandatory additional packages | **0**        | **0**                     |

## **2. Intended desktop appearance**

The following are illustrative mockups of the intended layout and colour schemes, not screenshots from an installed XFCE session.

**Fluent-Lite Light**

![light](screenshotExamples/light.svg)

**Fluent-Lite Dark**

![light](screenshotExamples/dark.svg)

The taskbar is now designed around a single 48-pixel bottom XFCE panel. It uses expanding separators to approximate centring rather than introducing a custom taskbar process.

## **3. Expanded icons and cursors**

![light](screenshotExamples/icon example look.svg)

Representative icon and cursor designs included in the expanded theme.

The cursor theme includes four native sizes: 24, 32, 48 and 64 pixels. Missing icons and cursor shapes fall back to existing system themes, avoiding the need to ship thousands of additional assets.

## **4. Installation**

Extract the archive:

```
tar -xzf xfce-fluent-lite-0.4.0.tar.gz
cd xfce-fluent-lite
```

### **Install and apply the complete appearance**

For light mode:

```
./install.sh --apply light --desktop
```

Or dark mode:

```
./install.sh --apply dark --desktop
```

The `--desktop` option now takes care of the GTK theme, window decorations, icons, cursors, GTK scaling, window button arrangement and wallpaper for existing monitor/workspace configurations.

### **Apply the Windows-style taskbar**

Log out of XFCE and switch to a text console, such as Ctrl+Alt+F3. Log in as your normal user and navigate to the extracted directory.

```
./layout.sh --apply
```

Then log back into XFCE.

I've deliberately kept this step separate because replacing the XFCE panel configuration while it is running can cause configuration conflicts.

If Whisker Menu is already installed, you can alternatively use:

```
./layout.sh --apply --menu whisker
```

Otherwise, the native Applications Menu is used.

### **Switch themes afterwards**

```
./apply.sh dark --desktop
```

```
./apply.sh light --desktop
```

## **5. Additional dependencies**

**No additional packages should be necessary on a standard Debian XFCE installation.**

| Component                          | Requirement             |
| ---------------------------------- | ----------------------- |
| XFCE desktop                       | Existing                |
| XFCE Panel                         | Existing                |
| XFWM4                              | Existing                |
| XFConf                             | Existing                |
| XFDesktop                          | Existing                |
| GTK3                               | Existing                |
| Adwaita and hicolor icon fallbacks | Normally existing       |
| Whisker Menu                       | Optional                |
| Python                             | Not required at runtime |
| Node.js                            | Not required            |
| Additional GTK engines             | Not required            |
| Custom background services         | Not required            |
| Internet access                    | Not required            |
| Compilation                        | Not required            |

Python and Pillow are only required if you want to regenerate the theme assets during development.

The panel script also detects already-installed native volume, power and notification plugins. It does not install missing ones or attempt to replace them with custom implementations.

## **6. Debian ISO integration**

I've also progressed this aspect beyond the original v0.4.0 scope.

For a Debian live-build project, you can stage the complete theme and fresh-user configuration using three commands:

```
root=/path/to/project/config/includes.chroot

./install.sh --destdir "$root"
./defaults.sh --destdir "$root" light
./layout.sh --destdir "$root"
```

This prepares:

```
includes.chroot/
├── usr/share/
│   ├── themes/
│   ├── icons/
│   └── wallpapers/
└── etc/skel/.config/xfce4/
    └── xfconf/xfce-perchannel-xml/
        ├── xfce4-panel.xml
        ├── xsettings.xml
        └── xfwm4.xml
```

There are no additional startup services or build-time downloads.

The remaining complication is that XFDesktop associates wallpaper configuration with monitor identifiers. I've avoided hardcoding these identifiers, so wallpaper defaults may still need to be captured from a reference VM for your ISO. The scripts also refuse to overwrite existing skeleton configuration files.

## **7. Testing completed**

GTK3 stylesheet parsing — all four files

Xcursor loading — all 184 name/size combinations

SVG icon validation

XPM window decoration image decoding

Wallpaper PNG decoding

Shell script syntax validation

Offline installation and repeat installation

Panel configuration XML validation

Existing skeleton conflict protection

Staged asset uninstallation

Full Debian XFCE desktop testing

Actual panel placement and rendering

Live XFConf activation and restoration

GTK4 rendering

Bootable ISO testing

The simulated live-settings regression test timed out in my environment, so I have included the test in the repository but have not marked it as passing.

There is also one continuing limitation concerning the [original Kali Windows 11 repository](https://github.com/Muheebbinnadeem/kali-windows-11-dark-green-theme?utm_source=chatgpt.com): I can inspect its public repository pages, but direct Git downloads are blocked in my development environment. As a result, this remains an independently authored implementation based on its design and functionality rather than a literal fork.

## **8. Project progress**

0.1.0

Standalone theme foundation

0.2.0

Theme refinements

0.3.0

Native taskbar and Start menu

0.4.0

Expanded icons, cursors and installer

0.5.0

Validated Debian ISO integration

1.0.0

Stable, tested release

Implementation milestones, not certification that all functionality has been tested.

I would now consider this sufficiently developed for experimental installation on a disposable Debian XFCE VM or inclusion in a development ISO.

One important note: if you've already installed v0.1.0, restore and uninstall it using its original scripts before installing v0.4.0. I have retained protection against silently overwriting existing or modified theme assets.
