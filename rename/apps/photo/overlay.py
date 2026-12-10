"""Lantern Photo."""
import re

import common_overlay

# Preset and brush files; the .pcraft document format is protected in the format crates and has
# no app name in it.
KEEP = [r"photocraft-(?:presets|brush-group)\b"]

REPO = "https://github.com/Bluetwinklez/lantern-photo"


def apply(t, f):
    # There is no chat server: the same commands lead to the issue tracker and our own pages.
    links = "crates/ui-egui/src/links.rs"
    text = t.read(links)
    for const, url in (("DISCORD", REPO + "/issues"), ("LANTERN_WEBSITE", "https://github.com/Bluetwinklez/lantern"),
                       ("APP_PAGE", REPO + "/releases"), ("TUTORIALS", REPO + "#readme")):
        text, n = re.subn(rf'(pub const {const}: &str = )"[^"]*";', rf'\g<1>"{url}";', text)
        if n != 1:
            raise SystemExit(f"overlay: {const} not found in {links}")
    t.write(links, text)
    commands = "crates/engine-core/src/shell_commands.rs"
    t.replace(commands, '"Join the Lantern Discord…"', '"Report an Issue…"') if "Join the Lantern Discord…" in t.read(commands) else None
    t.replace("crates/ui-egui/src/canvas/start_screen.rs", 'tl!("Discord")', 'tl!("Issues")')
    t.replace("crates/ui-egui/src/dialogs/credits.rs", 'tl!("Join us on Discord")', 'tl!("Report an issue")')

    common_overlay.finish(t, f, "An image editor for Windows with layers, masks and adjustment tools, which opens PSD files.")
