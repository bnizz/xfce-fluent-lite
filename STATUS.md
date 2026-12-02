# Status — 0.4.0 preview

- Light/dark native themes retained; additional native panel/menu CSS, neutral blue palettes.
- Expanded to 40 original SVG icons (including aliases) and 46 Xcursor names (12 original designs, remaining aliases), four sizes each. Uncovered icons/cursors inherit native fallback.
- Offline install, optional live appearance settings (wallpaper, cursor, 1x scaling, XFWM controls), optional offline bottom panel layout and fresh-user live-build defaults implemented. No new required packages above standard XFCE.
- Public original repository and XFCE official panel defaults reviewed. Git download still fails DNS in this environment; no upstream files bundled or literal fork created. No upstream installers executed.

## Verified here

- Four GTK3 stylesheets parsed using GTK3 under Xvfb.
- 184 Xcursor name/size combinations loaded by libXcursor; SVG XML parsed, XPM and wallpaper PNG files decoded with Pillow.
- Shell syntax checked for each script.
- Staging asset install, repeat install, XML generation and plugin-ID consistency, skeleton conflict refusal, staging uninstall exercised.
- Isolated simulated settings regression script provided; attempted execution timed out in this environment, not a pass. Live xfconf activation and layout restore require target testing.

## Not verified

No real Debian XFCE session, XFWM rendering, actual panel startup/placement, live wallpaper selection or VM/ISO boot; no GTK4 rendering test. Profile uses native XFCE configuration conventions; verify on target 4.18/4.20 before deployment. Exact centering is not guaranteed. New-monitor wallpaper keys and live-build live-user creation require target configuration/testing. No auto-update/upgrade migration; use old release to restore/remove 0.1 before installing 0.4.
