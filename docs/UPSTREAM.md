# Upstream review and provenance

References (public repository pages reviewed):

- https://github.com/Muheebbinnadeem/kali-windows-11-dark-green-theme — repository-level MIT; contains themes, icons, cursors, wallpapers, configuration and custom shell components. We do not need its shell, bin, configuration overrides, dependency installation or green palette. The root licence alone does not establish provenance of all bundled assets.
- https://github.com/yeyushengfan258/Win11-gtk-theme — repository-level GPL-3.0; src and build scripts. Candidate for reusable GTK/XFWM elements after checking source and any generated output. Do not assume source assets are already compiled.
- https://github.com/yeyushengfan258/Win11-icon-theme — repository-level GPL-3.0; candidate for more comprehensive icons. Avoid copying third-party assets with unresolved terms.

No upstream files were included or copied in 0.1.0. The generated code and assets are newly authored for this project, with the target design inspired by Windows 11 and the discussion of native XFCE components. The GTK3 runtime imports the system's existing Adwaita resource (not redistributed here); icon fallback uses installed themes. No Microsoft assets bundled.

Next upstream audit (developer workstation with Git/network): clone each candidate into a separate working directory, record exact commit IDs, inspect licences and notices at file level and verify symlinks stay inside the extracted tree. Compare native GTK/XFWM assets and decide whether the extra coverage is worth the size and complexity. Build any imported source in an isolated developer environment; distribute only compiled static assets and required corresponding source/licence/attribution material where applicable. Never make the upstream installers part of the runtime or ISO build. Keep independently authored assets as fallback.

## 0.4 reference update

The original Kali project was reviewed again for its centered panel, Start, file manager, icons and cursors; the independent implementation deliberately omits its custom flyouts, background session helpers and 125% scaling. Git access failed again. Native panel XML conventions checked against https://github.com/xfce-mirror/xfce4-panel/blob/master/migrate/default.xml.in and https://github.com/xfce-mirror/xfce4-panel-profiles/blob/master/data/layouts/xfce-4.16/config.txt ; configuration generated independently using the native plugin interface. No upstream theme assets are included. The project is not affiliated with Microsoft, Kali or XFCE.
