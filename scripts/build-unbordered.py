#!/usr/bin/env python3
"""Generate the Unbordered variant from the bordered Tokyo Night theme.

Usage: python3 scripts/build-unbordered.py

Edit themes/tokyo-night-color-theme.json, then rerun this. The unbordered
variant shares all syntax and editor colors; only the window chrome changes:
the #16161e shell becomes the #1a1b26 editor color, chrome borders become
transparent, and the active tab is lifted to #222535 so it still stands out
(same approach as the Zed port's unbordered theme).
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "themes" / "tokyo-night-color-theme.json"
OUT = ROOT / "themes" / "tokyo-night-unbordered-color-theme.json"

EDITOR = "#1a1b26"
ACTIVE_TAB = "#222535"
TRANSPARENT = "#00000000"

# Chrome surfaces that use the darker shell color in the bordered variant.
SHELL_KEYS = [
    "activityBar.background",
    "activityBarTop.background",
    "sideBar.background",
    "sideBarSectionHeader.background",
    "editorGroupHeader.tabsBackground",
    "editorGroupHeader.connectedTabsBackground",
    "tab.inactiveBackground",
    "tab.unfocusedInactiveBackground",
    "panel.background",
    "statusBar.background",
    "statusBar.noFolderBackground",
    "statusBar.debuggingBackground",
    "titleBar.activeBackground",
    "titleBar.inactiveBackground",
    "terminal.background",
    "modernUI.shellBackground",
    "modernUI.inactiveShellBackground",
    "modernEditorTab.inactiveBackground",
]

ACTIVE_TAB_KEYS = [
    "tab.activeBackground",
    "tab.unfocusedActiveBackground",
    "tab.selectedBackground",
]

# Borders that separate chrome regions.
BORDER_KEYS = [
    "window.activeBorder",
    "window.inactiveBorder",
    "activityBar.border",
    "sideBar.border",
    "sideBarSectionHeader.border",
    "sideBarTitle.border",
    "sideBarActivityBarTop.border",
    "editorGroup.border",
    "editorGroupHeader.tabsBorder",
    "editorOverviewRuler.border",
    "editorStickyScroll.border",
    "editorStickyScroll.shadow",
    "tab.border",
    "tab.lastPinnedBorder",
    "panel.border",
    "panelTitle.border",
    "panelSection.border",
    "panelSectionHeader.border",
    "statusBar.border",
    "titleBar.border",
    "terminal.border",
    "surface.border",
    "modernActivityBar.border",
    "modernPanel.border",
]


def main():
    theme = json.loads(SRC.read_text())
    theme["name"] = "Tokyo Night Unbordered"
    colors = theme["colors"]
    for key in SHELL_KEYS:
        colors[key] = EDITOR
    for key in ACTIVE_TAB_KEYS:
        colors[key] = ACTIVE_TAB
    for key in BORDER_KEYS:
        colors[key] = TRANSPARENT
    OUT.write_text(json.dumps(theme, indent=2) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
