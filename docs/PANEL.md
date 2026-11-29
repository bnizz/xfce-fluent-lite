# Optional native panel layout

Do not replace an existing user's panel XML. On a clean XFCE profile or disposable VM, use Panel Preferences:

1. Select the main panel, unlock it, choose horizontal mode, bottom screen edge, 100% length, a single row, and 44–48 px row size at 1x scaling. Use system theme appearance and full opacity. Disable autohide unless desired.
2. Keep the installed native tray, clock, power, volume and notification items. Remove the extra dock panel only if unwanted.
3. Use Applications Menu as Start. In its properties choose the `fluent-lite-start` icon (browse to the installed SVG if not shown). If Whisker is already installed, it can replace Applications Menu instead; don't add a package just for this.
4. Add the built-in Launcher, Window Buttons and Separator plugins as desired. Use expanding transparent separators around the central group; the right tray/clock can shift apparent centering, so exact center is not guaranteed. Disable window-button labels if preferred. Use pinned launchers for file manager, browser, terminal. Window Buttons and launchers remain separate; no replacement dock.
5. Optionally add a native launcher running `xfce4-appfinder` (if already installed) for search. Keep notification and network management unchanged. Lock the panel when satisfied.

To make this reproducible for a new ISO, configure a clean test user, log out to flush xfconf and capture its xfce4-panel.xml plus any generated launcher desktop files. Audit for usernames, absolute home paths, volatile IDs, display-specific settings and external plugin dependencies before adding a profile. Do not deploy a captured layout to existing users without consent. No automatic panel profile ships in 0.1.0.
