# Status — 0.1.0

- M1 upstream review: partial; public repository pages accessible, git clone/ls-remote blocked by DNS in build environment. File-level licence audit and asset extraction not done.
- M2 GTK: original light/dark GTK3 styles built; all four GTK3 CSS files parsed with GTK3 in Xvfb. GTK4 draft built but not parsed/rendered.
- M3 native XFWM frames + icon overlay + wallpaper generated; no custom cursor; native cursor kept. XFWM4 not present in build environment, so not visually verified.
- M4 panel/menu CSS included; optional manual layout guide; no automatic profile.
- M5 offline scripts written; shell syntax, staging install, repeat install and modified-file uninstall protection tested. Live xfconf apply/restore not tested against a real session.
- M6 Debian XFCE VM tests: pending.
- M7 live-build staging path tested in temporary directory; bootable ISO and clean-user defaults not tested.

No packages installed, no external scripts executed, no upstream assets distributed. Runtime dependency policy: no mandatory additional APT packages above the existing target XFCE desktop. No GitHub repository created or published.
- Static image check: all generated XPM/PNG files decoded with Pillow; SVG XML parsed successfully.
