# Debian live-build integration

```sh
root=/absolute/path/to/project/config/includes.chroot
./install.sh --destdir "$root"
./defaults.sh --destdir "$root" light
./layout.sh --destdir "$root"
```

Asset installation and profile seeding are separate. The latter commands write fresh `/etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml` files only if absent. Existing defaults require manual merge; do not overwrite unrelated settings. `defaults.sh` sets GTK, icon, XFWM and cursor names, 1x scaling, left title and O|HMC title buttons. `layout.sh` writes a single native panel profile. Standard XFCE runtime and desktop entries must already be in your ISO package list. Optional extra panel plugins are detected only when their desktop definitions exist in the supplied target root (an overlay typically does not contain those). Use the native core profile or merge optional native plugins into your own config when the packages are present. No extra APT requirements from theme. Wallpaper is monitor/workspace specific: set via `./apply.sh light --desktop` in the running user's session, or capture correct `/backdrop/.../last-image` and `image-style=5` defaults from a reference boot. Use `/usr/share/wallpapers/fluent-lite-light.png` or dark. No session startup script is added. Ensure actual live user creation consumes `/etc/skel`. Test first boot in a clean VM with native network, Bluetooth, audio, search and notifications. Staging uninstall removes only assets; remove generated profile files manually after inspecting them if discarding an overlay.
