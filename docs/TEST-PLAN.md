# Acceptance tests (clean Debian XFCE VM)

Test Debian 13 XFCE and optionally Debian 12; record distro, XFCE/GTK versions and screenshots. Use a snapshot. No new runtime packages should be installed by the theme.

- T01: Offline user install, system install and live-build staging. Verify no APT changes, network access, services or login startup entries; verify only asset directories are added by default.
- T02: Select both variants and reboot/login; verify panel, Thunar, settings, applications menu, context menus, tooltips, text, selection, focus and disabled controls; check 100% display scaling.
- T03: XFWM decorations: active/inactive, minimize, maximize/restore, close hover, shaded and tiled windows; verify no missing textures or clipped buttons. Test common resolutions and small windows.
- T04: GTK4 application if already available; inspect parse logs and visual contrast. Document libadwaita limitations, do not force global overrides.
- T05: Check icon inheritance, file/folder and tray icons; choose both wallpapers. Preserve existing cursor and font.
- T06: Test native panel layout manually, existing Applications Menu and optional installed Whisker; check tray, network, Bluetooth, notification and search functionality where installed. Verify no extra services.
- T07: Apply/switch/restore settings and uninstall. Try collision with existing modified asset. Verify old theme values and unrelated settings preserved.
- T08: Boot a clean live-build ISO and verify defaults for live user, then test persistent installation if applicable.

Do not label as production-ready until core tests T01–T03 and T05–T08 pass on real XFCE. GTK4 remains optional experimental coverage until T04 passes.
