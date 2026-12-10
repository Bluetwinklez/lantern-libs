"""Lantern Film. The tree is the upstream release with the changes of the earlier Lantern Reels
work applied first (MCP file confinement, CLI export fixes, vertical sequence and caption style
commands, link cleanup)."""
import common_overlay
import icons

# Markers inside saved project, preset, template and shortcut files.
KEEP = [r"filmcraft\.(?:project|export-presets|effect-presets|effect-preset-library|graphicsTemplate)\b",
        r"filmcraft-keyboard-shortcuts"]

REPO = "https://github.com/Bluetwinklez/lantern-film"


def apply(t, f):
    # the Reels work pointed at its own repository name
    for rel in ("crates/ui-egui/src/links.rs", "crates/ui-egui/src/panels/keyboard.rs"):
        text = t.read(rel).replace("Bluetwinklez/lantern-film-reels", "Bluetwinklez/lantern-film")
        text = text.replace("Lantern Film Reels", "Lantern Film").replace("The Lantern Discord and website", "The upstream community links")
        t.write(rel, text)

    # a wordmark of our own in place of the upstream logo images
    icons.draw_wordmark(t.root, f["display"])
    brand = "crates/ui-egui/src/brand.rs"
    t.replace(brand, "(first-party trademark, used with permission; see `docs/brand/` and", "(drawn by rename/icons.py; see")
    t.replace(brand, "//! AGENTS.md `## This repository`, attribution), decoded", "//! `assets/brand/`), decoded")
    t.replace(brand, '"../../../docs/brand/lantern-logo-white.png"', '"../../../assets/brand/wordmark-light-ink.png"')
    t.replace(brand, '"../../../docs/brand/lantern-logo.png"', '"../../../assets/brand/wordmark-dark-ink.png"')

    common_overlay.finish(t, f, "A video editor for Windows: edit, grade and mix, with vertical (9:16) sequences and caption styles.")
