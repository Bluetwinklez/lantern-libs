"""Lantern Fig: what the rename can't express."""
import json
from pathlib import Path

# Native `.figcraft` extension, MIME type, saved document `plugin_data` keys, plugin manifest/ABI
# and Code Connect config filename must stay intact so saved files and plugins keep working.
KEEP = [
    r"(?<!storyteller)(?<!artcraft)(?<!Craft)\.(?i:figcraft)(?![A-Za-z0-9_-]|\.[A-Za-z])",
    r"application/x-figcraft",
    r'Id="figcraft"',
    r"figcraft\.thumbnail",
    r"figcraft\.widget(?:\.[a-z]+)?",
    r"figcraft-plugin\.json",
    r"figcraft_run",
    r'\(import\s+"figcraft"',
    r'wasm_import_module\s*=\s*"figcraft"',
    r"figcraft\.connect\.json",
]

RENAME = Path(__file__).resolve().parents[2]
UPSTREAM_FONTS = "37827adc41fd165f9a9234ac40f94dbad353aa69"
FALLBACK_FONTS = "a47c57f4325656580517b601d8c5437812080725"


def apply(t, f):
    repo = "https://github.com/Bluetwinklez/lantern-fig"

    # Keep `"figcraft"` as the native file extension (without dot) and WASM plugin import module.
    open_rs = "crates/ui-egui/src/open.rs"
    t.replace(open_rs, '&["lantern-fig", "fig", "jam", "penpot", "sketch", "xd", "json",',
              '&["figcraft", "fig", "jam", "penpot", "sketch", "xd", "json",')
    t.replace(open_rs, '["lantern-fig", "fig", "jam", "penpot", "sketch", "xd", "json"]',
              '["figcraft", "fig", "jam", "penpot", "sketch", "xd", "json"]')
    files_rs = "crates/ui-egui/src/app/files.rs"
    t.replace(files_rs, '&["lantern-fig", "fig"]', '&["figcraft", "fig"]')
    t.replace(files_rs, 'p.set_extension("lantern-fig")', 'p.set_extension("figcraft")')
    t.replace(files_rs, 'e.eq_ignore_ascii_case("lantern-fig") || e.eq_ignore_ascii_case("fig")',
              'e.eq_ignore_ascii_case("figcraft") || e.eq_ignore_ascii_case("fig")')
    t.replace(files_rs, '"avif", "lantern-fig", "fig", "jam",', '"avif", "figcraft", "fig", "jam",')
    t.replace(files_rs, 'e.eq_ignore_ascii_case("lantern-fig")', 'e.eq_ignore_ascii_case("figcraft")')
    t.replace("crates/engine/src/cmd/file/load.rs", 'if ext(path) == "lantern-fig"', 'if ext(path) == "figcraft"')
    open_cmd = "crates/engine/src/cmd/file/open.rs"
    t.replace(open_cmd, 'matches!(ext(&path).as_str(), "lantern-fig" | "json")',
              'matches!(ext(&path).as_str(), "figcraft" | "json")')
    t.replace(open_cmd, '"lantern-fig" | "json" | "fig" | "jam" | "sketch" | "penpot" | "xd" => {',
              '"figcraft" | "json" | "fig" | "jam" | "sketch" | "penpot" | "xd" => {')
    services = "apps/lantern-fig/src/services.rs"
    t.replace(services, 'if exts == ["lantern-fig", "fig"] {', 'if exts == ["figcraft", "fig"] {')
    t.replace(services, 'let extensions = ["lantern-fig", "fig"];', 'let extensions = ["figcraft", "fig"];')
    t.replace(services, '[&["lantern-fig"][..], &["fig"][..],', '[&["figcraft"][..], &["fig"][..],')
    t.replace("crates/plugin/src/sandbox.rs", 'pub const IMPORT_MODULE: &str = "lantern-fig";',
              'pub const IMPORT_MODULE: &str = "figcraft";')
    t.replace("packaging/macos/Info.plist.in",
              "<array><string>lantern-fig</string></array>",
              "<array><string>figcraft</string></array>", 2)

    # Fix the two-tone wordmark: mechanical rename turns `"Fig"` + `"Craft"` into `"FigLantern"`.
    theme = "crates/ui-egui/src/theme.rs"
    t.replace(
        theme,
        '''pub fn paint_wordmark(painter: &egui::Painter, left_center: egui::Pos2, size: f32, t: &Tokens) {
    let font = brand(size);
    let fig = painter.layout_no_wrap("Fig".into(), font.clone(), t.text);
    let fig_width = fig.size().x;
    painter.galley(egui::pos2(left_center.x, left_center.y - fig.size().y / 2.0), fig, t.text);
    painter.text(egui::pos2(left_center.x + fig_width, left_center.y), egui::Align2::LEFT_CENTER, "Lantern", font, t.accent_text);
}''',
        '''pub fn paint_wordmark(painter: &egui::Painter, left_center: egui::Pos2, size: f32, t: &Tokens) {
    let font = brand(size);
    let lantern = painter.layout_no_wrap("Lantern ".into(), font.clone(), t.text);
    let lantern_width = lantern.size().x;
    painter.galley(egui::pos2(left_center.x, left_center.y - lantern.size().y / 2.0), lantern, t.text);
    painter.text(egui::pos2(left_center.x + lantern_width, left_center.y), egui::Align2::LEFT_CENTER, "Fig", font, t.accent_text);
}''',
    )
    t.replace(theme, "/// Paint the owner's original chameleon icon from the existing app asset.",
              "/// Paint the Lantern Fig app icon from the existing app asset.")

    # About dialog: remove Discord link, fix duplicated "Lantern Lantern apps", link to GitHub/releases.
    dialogs = "crates/ui-egui/src/dialogs.rs"
    t.replace(
        dialogs,
        '"Interface design and prototyping. A free, open-source, clean-room design tool written from scratch in Rust, part of the Lantern Lantern apps.",',
        '"Interface design and prototyping. A free, open-source, clean-room design tool written from scratch in Rust, part of the Lantern apps.",',
    )
    t.replace(
        dialogs,
        '    ui.hyperlink_to("https://github.com/Bluetwinklez/lantern-fig", "https://github.com/Bluetwinklez/lantern-fig");\n'
        '    ui.hyperlink_to(tr("Join us on Discord"), "https://github.com/Bluetwinklez/lantern/issues");',
        f'    ui.hyperlink_to("github.com/Bluetwinklez/lantern-fig", "{repo}");\n'
        f'    ui.hyperlink_to("Lantern Fig releases", "{repo}/releases");\n'
        '    ui.hyperlink_to("Lantern app launcher", "https://github.com/Bluetwinklez/lantern");',
    )

    # Keep every bundled locale `.toml` in exact key sync with `tr(...)` calls (`i18n::tests`
    # enforces strict key equality against `locales/en.toml` and all other catalogs).
    for path in sorted((t.root / "crates/ui-egui/locales").glob("*.toml")):
        rel = path.relative_to(t.root).as_posix()
        text = t.read(rel)
        if text is None:
            continue
        lines = [ln for ln in text.splitlines(keepends=True) if not ln.startswith('"Join us on Discord" = ')]
        new = "".join(lines).replace(
            '"Interface design and prototyping. A free, open-source, clean-room design tool written from scratch in Rust, part of the Lantern Lantern apps."',
            '"Interface design and prototyping. A free, open-source, clean-room design tool written from scratch in Rust, part of the Lantern apps."',
        )
        if new != text:
            t.write(rel, new)

    # Do not point online sharing at upstream's hosted `collab.craftapps.dev` server by default.
    t.replace(
        "crates/engine/src/sharing/live/types.rs",
        '    None => "wss://collab.craftapps.dev/",',
        '    None => "",',
    )

    # Lantern Fig accent colour (`#5A5FD6`, matching `rename/icons.py`), Windows metadata/MSI,
    # and Linux AppStream metadata.
    t.replace("crates/ui-egui/src/lib.rs", "accent: Some([0x02, 0xda, 0x96]),", "accent: Some([0x5a, 0x5f, 0xd6]),")
    t.replace("packaging/windows/package.ps1", "FromHtml('#0d99ff')", "FromHtml('#5a5fd6')")
    t.replace("apps/lantern-fig/build.rs", '.set("CompanyName", "Lantern")', '.set("CompanyName", "Bluetwinklez")')
    t.replace(
        "packaging/windows/lantern-fig.wxs",
        '<Property Id="ARPHELPLINK" Value="https://github.com/Bluetwinklez/lantern/issues" />',
        f'<Property Id="ARPHELPLINK" Value="{repo}/issues" />',
    )
    t.replace(
        "packaging/linux/io.github.bluetwinklez.lantern-fig.metainfo.xml.in",
        '  <url type="contact">https://github.com/Bluetwinklez/lantern/issues</url>\n',
        "",
    )

    # Icon notices and docs.
    t.write("assets/app-icon/README.md", "# Lantern Fig icons\n\nDrawn by `rename/icons.py` in "
            "[lantern-libs](https://github.com/Bluetwinklez/lantern-libs): the Lantern mark with a per-app badge.\n")
    own = ("Original Lantern artwork by Bluetwinklez, generated by rename/icons.py in lantern-libs.\n"
           "Licensed under either the MIT License or the Apache License, Version 2.0, at your option\n"
           "(LICENSE-MIT and LICENSE-APACHE).\n")
    t.write("assets/app-icon/LICENSE.txt", "Lantern Fig app icon and the files derived from it.\n\n" + own)
    t.delete("assets/app-icon/nightly-provenance.json")

    t.write("README.md", f"""# Lantern Fig

An interface design and prototyping app for Windows: frames, auto layout, components, variants,
variables, prototyping, inspect and SVG/PNG/PDF export. Part of the [Lantern](https://github.com/Bluetwinklez/lantern) apps.

Download the installer from [Releases]({repo}/releases) and check
it against `SHA256SUMS.txt`. The builds are not code-signed, so Windows asks before running them.

## Origin and licence

This is a modified version of an open-source project, licensed MIT OR Apache-2.0
(`LICENSE-MIT`, `LICENSE-APACHE`). The original copyright and third-party notices are kept in
`NOTICE`, `ATTRIBUTION.md` and `contributors/`; `NOTICE` describes what was changed.
Lantern is not affiliated with or endorsed by the original authors.

Shared code: [lantern-libs](https://github.com/Bluetwinklez/lantern-libs), which also holds the
script that produces this tree from an upstream release (`rename/`).
""")
    t.delete("ROADMAP.md")

    # CI workflow: Fig bundles its `.toml` locales in-crate (no `lantern-i18n.rev`) and its MSI
    # (`packaging/windows/package.ps1`) requires WixToolset.UI.wixext and WixToolset.Util.wixext.
    revs = json.loads((RENAME / "revs.json").read_text(encoding="utf-8"))
    fonts_rev = revs.get(UPSTREAM_FONTS) or revs[FALLBACK_FONTS]
    ci = (RENAME / "templates" / "app-ci.yml").read_text(encoding="utf-8")
    ci = ci.replace("__FONTS_REV__", fonts_rev).replace("__SLUG__", f["kebab"]).replace("__NAME__", f["display"])
    ci = ci.replace('  LANTERN_I18N_DIR: ${{ github.workspace }}/lantern-i18n\n  LANTERN_I18N_REQUIRED: "1"\n', "")
    ci = ci.replace(
        '      - &pins\n        id: pins\n        shell: bash\n        run: echo "i18n=$(tr -d \'[:space:]\' < lantern-i18n.rev)" >> "$GITHUB_OUTPUT"\n',
        "",
    )
    ci = ci.replace(
        '      - &i18n\n        uses: actions/checkout@v4\n        with: { repository: Bluetwinklez/lantern-i18n, ref: "${{ steps.pins.outputs.i18n }}", path: lantern-i18n }\n',
        "",
    )
    ci = ci.replace("      - *pins\n", "").replace("      - *i18n\n", "")
    ci = ci.replace(
        "      - name: WiX\n        run: dotnet tool install --global wix --version 5.0.2\n",
        "      - name: WiX\n        run: |\n          dotnet tool install --global wix --version 5.0.2\n"
        "          wix extension add -g WixToolset.UI.wixext/5.0.2 WixToolset.Util.wixext/5.0.2\n",
    )
    t.write(".github/workflows/lantern.yml", ci)
