# mPIE user guide

Version 1.0.4 · macOS 14 or later · DESKTOP MAC TOOLKIT

## Overview

mPIE is a ring menu that opens under the pointer. Use it to launch apps, get back to a running app, send shortcuts to the frontmost app and control Apple Music or Spotify. It has no Dock icon and lives in the menu bar.

![The Launcher](img/menu-launcher-en.png)

## First launch

The welcome window sets up a starter launcher with the basic apps on your Mac.

- **Control of the Mac**: needed by the Controller. Click “Allow”.
- **Automation**: macOS asks for it the first time you use the remote.

Finish with “Start”.

### Allow control of the Mac

On macOS 27.3 or later, a small panel shows the steps. Click “Open System Settings”: the “System & App Protection Override” pane opens and the panel stays beside it.

1. Click +, then mPIE under “Recently Requested”.
2. Choose “Override System Protections”. “Choose Apps” is not enough: the Controller would send no shortcut.
3. Accept each red warning, then click “Allow System & App Protection Override”.
4. Enter your password if macOS asks for it.

Before macOS 27.3, turn mPIE on in System Settings > Privacy & Security > Accessibility. A permission given before updating to macOS 27.3 stays valid.

## Opening the menu

1. Hold ⌥ Space, or ⌥ and the middle mouse button.
2. Move the pointer toward a slice.
3. Release to confirm. A quick press keeps the menu open: then click the slice.

| Action | Result |
| --- | --- |
| ⇥ or scroll wheel | next module (⇧ ⇥: previous) |
| 1 to 4 | jump to a module |
| Return | confirm the targeted slice |
| Esc | close |
| Click the menu bar icon | open the menu (right-click: command list) |

## Modules

### Launcher

Up to 16 apps, folders or files, clockwise from the top. The name of the targeted item shows in the center. If the launcher is empty, confirming opens its settings.

### Open apps

Running apps, most recently used first, 16 at most. Icons near the pointer grow when the ring is crowded.

![Open apps](img/menu-switcher-en.png)

### Controller

Each slice sends a shortcut to the app you were using. Sets are included for Finder, Safari, Chrome, Mail, Notes, Terminal, DaVinci Resolve, Blender, Xcode and VS Code, plus a generic set for other apps. Nothing is sent without permission to control the Mac.

![Controller on the Finder](img/menu-controller-en.png)

### Music

Play or pause, next, previous, repeat and shuffle, with title, artist and artwork. With no player open, “Play” launches Music.

![Music](img/menu-music-en.png)

## Settings

### General

Menu bar icon, launch at login, apps to leave out of Open apps. If the icon is hidden, relaunch mPIE from the Finder to reopen settings.

![General](img/reglages-general-en.png)

### Trigger

- Global shortcut with ⌘, ⌥ or ⌃ (or a function key). ⌫ clears it.
- Mode: Hold (release to confirm) or Tap (click to confirm).
- Mouse: middle button or any button found by “Detect…”, with a key to hold. The click also reaches the app under the pointer, which is why the key helps. If a button is not detected, your mouse software is capturing it: assign it another click.
- Active modules (at least one) and the module shown on open.
- Size from 70 to 130%, under the pointer or centered, name in the center, sound, animations.
- One shortcut per module to open it directly.

![Trigger](img/reglages-trigger-en.png)

### Presets

Ready-made launchers (macOS essentials, video, development, office, design, communication, your apps) keep only installed apps. “Replace” asks for confirmation, “Add” extends the list. “My apps” reads `~/Applications/Applications Personnelles` and “Skyrim Tools” the folder of the same name. The tab also sets how the menu opens: keyboard and mouse, keyboard only, mouse only, tap then click.

![Presets](img/reglages-presets-en.png)

### Launcher

Add items with “Add…” or drag and drop. The arrows move them around the ring and the cross removes them from the launcher without touching the files. A file that is gone is marked “Not found”.

![Launcher](img/reglages-launcher-en.png)

### Controller

Up to 12 actions per set, each with a name and a shortcut. “Add an app…” creates its set from a copy of the generic one. A changed built-in set can be reset, an added set can be removed.

![Controller](img/reglages-controller-en.png)

### Music and updates

The controlled player is Automatic (the open player, preferably the one playing), Music or Spotify. mPIE looks at the releases published on GitHub at most once a day. With the box in the Updates tab ticked, a new version installs by itself when the app is not in the foreground, and mPIE relaunches without taking focus; if you are using it, the version is offered in a window. Unticking the box stops the check.

## Troubleshooting

| Problem | Check |
| --- | --- |
| The Controller does nothing | See “Allow control of the Mac” |
| The remote does nothing | Privacy & Security > Automation |
| The mouse opens nothing | Trigger tab: the button number should show when you press it |
| The icon is gone | Relaunch mPIE from the Finder |

## Data and privacy

The launcher and shortcuts are stored in `~/Library/Application Support/mPIE`. Only the update check (GitHub) and Spotify artwork go over the Internet.

## About

Starbudweiser & Claude Code (Anthropic). MIT license, © 2026 Starbudweiser. Provided as is, without warranty. Inspired by [Pieoneer](https://appahead.studio/apps/pieoneer/) (App ahead), with no affiliation with its authors. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
