"""Lantern Design: what the rename can't express."""
import json
from pathlib import Path

# Native `.designcraft` extension, MIME type and manifest marker must stay readable so files
# saved earlier still open. Exclude reverse-DNS app ids (`ai.storyteller.designcraft`) and
# registry keys (`Craft.designcraft`).
KEEP = [
    r"(?<!storyteller)(?<!artcraft)(?<!Craft)\.(?i:designcraft)(?![A-Za-z0-9_-]|\.[A-Za-z])",
    r"application/x-designcraft",
    r'Id="designcraft"',
    r'"format":\s*"designcraft"',
]

RENAME = Path(__file__).resolve().parents[2]
UPSTREAM_FONTS = "b076417b5880bd4154bd22f00695b1d28c6bea83"
FALLBACK_FONTS = "a47c57f4325656580517b601d8c5437812080725"


def apply(t, f):
    repo = "https://github.com/Bluetwinklez/lantern-design"

    # Keep `.designcraft` as the native save format id and extension across engine, UI, CLI, web,
    # xtask and macOS packaging (`SaveFormat::LanternDesign` would otherwise serialize as
    # `"lanterndesign"` and bare `"designcraft"` literals would become `"lantern-design"`).
    t.replace(
        "crates/engine/src/lib.rs",
        "    #[default]\n    LanternDesign,",
        '    #[default]\n    #[serde(rename = "designcraft")]\n    LanternDesign,',
    )
    t.replace(
        "crates/engine/src/lib.rs",
        'SaveFormat::LanternDesign => "lantern-design",',
        'SaveFormat::LanternDesign => "designcraft",',
    )
    t.replace(
        "crates/engine/src/cmd/package.rs",
        'package_output_path(&dir, &title, "lantern-design")',
        'package_output_path(&dir, &title, "designcraft")',
    )
    t.replace(
        "crates/ui-egui/src/dialogs.rs",
        'let formats = [("lantern-design", "Lantern Design (.designcraft)"), ("idml", "InDesign Markup (.idml)")];',
        'let formats = [("designcraft", "Lantern Design (.designcraft)"), ("idml", "InDesign Markup (.idml)")];',
    )
    t.replace(
        "crates/ui-egui/src/dialogs.rs",
        'if let Some(format) = Some(d.s("saveFormat")).filter(|f| f == "lantern-design" || f == "idml") {',
        'if let Some(format) = Some(d.s("saveFormat")).filter(|f| f == "designcraft" || f == "idml") {',
    )
    fd = "crates/ui-egui/src/app/file_dialogs.rs"
    t.replace(fd, '                    "idml",\n                    "lantern-design",\n                    "mp4",',
              '                    "idml",\n                    "designcraft",\n                    "mp4",')
    t.replace(fd, 'extensions: &["lantern-design", "idml", "indd", "indt"]',
              'extensions: &["designcraft", "idml", "indd", "indt"]')
    t.replace(fd, 'extensions: &["lantern-design"]', 'extensions: &["designcraft"]')
    t.replace(fd, 'ext.eq_ignore_ascii_case("lantern-design")', 'ext.eq_ignore_ascii_case("designcraft")')
    t.replace(fd, 'assert!(!exts.contains(&"lantern-design") && !exts.contains(&"idml"));',
              'assert!(!exts.contains(&"designcraft") && !exts.contains(&"idml"));')
    t.replace(fd, 'ext == "lantern-design" || *ext == "idml"', 'ext == "designcraft" || *ext == "idml"')
    t.replace(fd, 'for ext in ["lantern-design", "idml", "indd", "indt"] {',
              'for ext in ["designcraft", "idml", "indd", "indt"] {')
    sft = "crates/ui-egui/src/menus/save_format_tests.rs"
    t.replace(sft, 'assert_eq!(d.fields["saveFormat"], "lantern-design",',
              'assert_eq!(d.fields["saveFormat"], "designcraft",')
    t.replace(sft, 'd.fields.insert("saveFormat".into(), json!("lantern-design"));',
              'd.fields.insert("saveFormat".into(), json!("designcraft"));')
    t.replace(sft, 'with_save_extension("/a/Brochure.idml", "lantern-design")',
              'with_save_extension("/a/Brochure.idml", "designcraft")')
    t.replace(sft, 'with_save_extension("/a/Brochure.IDML", "lantern-design")',
              'with_save_extension("/a/Brochure.IDML", "designcraft")')
    t.replace(sft, 'with_save_extension("/a/v1.2 Brochure", "lantern-design")',
              'with_save_extension("/a/v1.2 Brochure", "designcraft")')
    t.replace(sft, 'for (format, ext) in [("idml", "idml"), ("lantern-design", "lantern-design")] {',
              'for (format, ext) in [("idml", "idml"), ("designcraft", "designcraft")] {')
    t.replace("apps/lantern-design-cli/src/main.rs", 'Some("lantern-design") => Export::Document,',
              'Some("designcraft") => Export::Document,')
    t.replace("apps/lantern-design-web/src/web.rs",
              'const DOC_EXTS: &[&str] = &["lantern-design", "idml", "indd", "indt"];',
              'const DOC_EXTS: &[&str] = &["designcraft", "idml", "indd", "indt"];')
    t.replace("apps/lantern-design-web/src/web.rs",
              '    "idml",\n    "lantern-design",\n];',
              '    "idml",\n    "designcraft",\n];')
    t.replace("apps/lantern-design-web/src/browser_policy.rs",
              'Some("lantern-design") => lantern_design_format::MIME,',
              'Some("designcraft") => lantern_design_format::MIME,')
    t.replace("xtask/src/assets.rs", '    "abr",\n    "lantern-design",\n    "mp4",',
              '    "abr",\n    "designcraft",\n    "mp4",')
    t.replace("packaging/macos/Info.plist.in",
              "<array><string>lantern-design</string></array>",
              "<array><string>designcraft</string></array>")

    # Project links: no chat server / upstream website; point to Bluetwinklez/lantern-design.
    t.write("crates/engine/src/links.rs", f'''// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Lantern project links (Help menu, About, CLI, MCP).

use serde_json::{{Value, json}};

/// The app's slug on GitHub.
pub const APP: &str = "lantern-design";
/// The Lantern app launcher repository.
pub const WEBSITE: &str = "https://github.com/Bluetwinklez/lantern";
/// Lantern Design releases.
pub const APP_PAGE: &str = "{repo}/releases";
/// Lantern Design's source repository.
pub const GITHUB: &str = "{repo}";
/// Where to report bugs and request features.
pub const ISSUES: &str = "{repo}/issues";

/// All links as JSON (the `app.links` command).
pub fn all() -> Value {{
    json!({{
        "website": WEBSITE,
        "appPage": APP_PAGE,
        "github": GITHUB,
        "issues": ISSUES,
    }})
}}

/// A link by key (`website`, `appPage`, `github`, `issues`).
pub fn get(key: &str) -> Option<&'static str> {{
    Some(match key {{
        "website" => WEBSITE,
        "appPage" => APP_PAGE,
        "github" => GITHUB,
        "issues" => ISSUES,
        _ => return None,
    }})
}}

#[cfg(test)]
mod tests {{
    use super::*;

    #[test]
    fn links_follow_the_app_slug() {{
        assert_eq!(APP_PAGE, format!("{{GITHUB}}/releases"));
        assert!(GITHUB.ends_with(&format!("/Bluetwinklez/{{APP}}")));
        assert!(ISSUES.starts_with(GITHUB));
        for k in ["website", "appPage", "github", "issues"] {{
            assert!(get(k).is_some_and(|u| u.starts_with("https://")), "{{k}}");
            assert_eq!(all()[k], get(k).unwrap());
        }}
    }}
}}
''')
    t.replace(
        "crates/engine/src/cmd/inspect.rs",
        '"{} → {discord, website, appPage, github, issues} (Lantern Discord, website, Lantern Design page and repository)"',
        '"{} → {website, appPage, github, issues} (Lantern launcher, releases, repository and issue tracker)"',
    )
    t.replace(
        "crates/mcp/src/server.rs",
        '''        format!(
            "{INSTRUCTIONS} Backend: {}. Community: {} (Discord), {} (app page), {} (source). The `app.links` command returns these links.",
            self.backend.describe(),
            lantern_design_engine::links::DISCORD,
            lantern_design_engine::links::APP_PAGE,
            lantern_design_engine::links::GITHUB
        )''',
        '''        format!(
            "{INSTRUCTIONS} Backend: {}. Links: {} (releases), {} (source), {} (issues). The `app.links` command returns these links.",
            self.backend.describe(),
            lantern_design_engine::links::APP_PAGE,
            lantern_design_engine::links::GITHUB,
            lantern_design_engine::links::ISSUES
        )''',
    )
    cli = "apps/lantern-design-cli/src/main.rs"
    t.replace(cli, "# Discord, website, app page and GitHub links", "# Releases, GitHub, issues and Lantern links")
    t.replace(
        cli,
        '''    format!(
        "\\nCommunity: {}  ·  {}  ·  {}",
        lantern_design_engine::links::DISCORD,
        lantern_design_engine::links::APP_PAGE,
        lantern_design_engine::links::GITHUB
    )''',
        '''    format!(
        "\\nLinks: {}  ·  {}  ·  {}",
        lantern_design_engine::links::APP_PAGE,
        lantern_design_engine::links::GITHUB,
        lantern_design_engine::links::ISSUES
    )''',
    )
    t.replace(
        cli,
        '''        Some("links") => {
            use lantern_design_engine::links::{APP_PAGE, DISCORD, GITHUB, ISSUES, WEBSITE};
            outln!("Discord   {DISCORD}\\nWebsite   {WEBSITE}\\nApp page  {APP_PAGE}\\nGitHub    {GITHUB}\\nIssues    {ISSUES}");
            ExitCode::SUCCESS
        }''',
        '''        Some("links") => {
            use lantern_design_engine::links::{APP_PAGE, GITHUB, ISSUES, WEBSITE};
            outln!("Releases  {APP_PAGE}\\nGitHub    {GITHUB}\\nIssues    {ISSUES}\\nLantern   {WEBSITE}");
            ExitCode::SUCCESS
        }''',
    )

    # No chat server: remove title-bar Discord button, start-screen community card, and Help menu links.
    t.replace(
        "crates/ui-egui/src/chrome/app_bar.rs",
        '''                            ui.add_space(8.0);
                            // Always one click away: the Lantern community Discord.
                            if crate::about::discord_button(ui, "Discord", vec2(78.0, 22.0)) {
                                let _ = app.run("help.discord", json!({}));
                            }
''',
        "",
    )
    start = "crates/ui-egui/src/chrome/start_screen.rs"
    t.replace(start, "                community_card(app, ui);\n", "")
    text = t.read(start)
    cut_at = text.find("/// Start screen: the Lantern community")
    if cut_at >= 0:
        t.write(start, text[:cut_at].rstrip() + "\n")

    t.replace("crates/ui-egui/src/menus/tables.rs", '            "ui:help.discord",\n            "-",\n', "")
    t.replace(
        "crates/ui-egui/src/menus/tree.rs",
        '    AppMenuItem::Cmd { id: "dc-discord", label: "Join the Lantern Discord…", command: "help.discord" },\n',
        "",
    )
    uic = "crates/ui-egui/src/menus/ui_commands.rs"
    t.cut(uic, '("help.discord",', '("help.appPage",')
    t.replace(
        uic,
        '("help.appPage", "Lantern Design Website…", None, "{} — opens https://github.com/Bluetwinklez/lantern-design"),',
        f'("help.appPage", "Lantern Design Releases…", None, "{{}} — opens {repo}/releases"),',
    )
    t.replace(uic, '"Lantern Website…"', '"Lantern App Launcher…"')
    t.replace(
        uic,
        '    ("help.app", "Lantern App Page…", None, "{app} — opens https://github.com/Bluetwinklez/{app} (e.g. lantern-photo)"),\n',
        "",
    )
    t.cut("crates/ui-egui/src/menus/run.rs", '"help.app" =>', 'h if h.starts_with("help.")')
    t.replace(
        "crates/ui-egui/src/menus/tests.rs",
        'assert!(ids.contains(&"help.discord") && ids.contains(&"help.github"), "{ids:?}");',
        'assert!(ids.contains(&"help.issues") && ids.contains(&"help.github"), "{ids:?}");',
    )

    # About dialog & brand mark: replace the upstream ArtCraft SVG path with the Lantern Design mark,
    # remove the Discord CTA and upstream sibling-app links, and use Lantern Design's accent colour.
    about = "crates/ui-egui/src/about.rs"
    t.replace(about, "use egui::{Color32, Rect, Sense, Stroke, pos2, vec2};",
              "use egui::{Color32, Rect, Sense, pos2, vec2};")
    text = t.read(about)
    if "const MARK_PATH" in text:
        a = text.index("/// Lantern brand blue")
        b = text.index("/// The About window's tabs")
        t.write(about, text[:a] + '''/// Lantern Design accent colour (`#C23B7A`, from `rename/icons.py`).
pub const BRAND: Color32 = Color32::from_rgb(0xc2, 0x3b, 0x7a);

/// Kept empty; Lantern Design links to the Lantern launcher repository instead of upstream apps.
pub const SIBLINGS: &[(&str, &str, &str)] = &[];

''' + text[b:])
    text = t.read(about)
    if "fn discord_button(" in text:
        a = text.index("/// Paint the Lantern mark")
        b = text.index("/// A text link that opens `url`.")
        t.write(about, text[:a] + '''/// Paint the Lantern Design mark into `rect` (square), rasterised once per size and cached.
pub fn paint_mark(ui: &egui::Ui, rect: Rect, color: Color32) {
    use lantern_design_render::vello_cpu::{self, kurbo, peniko};
    let ctx = ui.ctx();
    let ppp = ctx.pixels_per_point();
    let px = ((rect.width().min(rect.height()) * ppp).round() as u32).clamp(8, 1024);
    let key = egui::Id::unique(("lantern_mark", px, color.to_array()));
    let tex: Option<egui::TextureHandle> = ctx.data(|d| d.get_temp(key));
    let tex = tex.unwrap_or_else(|| {
        let mut rc = vello_cpu::RenderContext::new_with(px as u16, px as u16, vello_cpu::RenderSettings { num_threads: 0, ..Default::default() });
        rc.set_transform(kurbo::Affine::scale(px as f64 / 128.0));
        let [ar, ag, ab, aa] = color.to_srgba_unmultiplied();
        let shapes: &[(&str, [u8; 4])] = &[
            ("M32,4 H96 A28,28 0 0 1 124,32 V96 A28,28 0 0 1 96,124 H32 A28,28 0 0 1 4,96 V32 A28,28 0 0 1 32,4 Z", [0x10, 0x28, 0x41, 0xff]),
            ("M50.5,33 C50.5,16 77.5,16 77.5,33 H72.5 C72.5,21 55.5,21 55.5,33 Z", [0xf4, 0xe9, 0xd4, 0xff]),
            ("M47,46 L54,34 H74 L81,46 Z M45.5,44 H82.5 A3.5,3.5 0 0 1 82.5,51 H45.5 A3.5,3.5 0 0 1 45.5,44 Z M55,49 H73 A11,11 0 0 1 84,60 V87 A11,11 0 0 1 73,98 H55 A11,11 0 0 1 44,87 V60 A11,11 0 0 1 55,49 Z M45.5,96 H82.5 A3.5,3.5 0 0 1 82.5,103 H45.5 A3.5,3.5 0 0 1 45.5,96 Z", [0xf4, 0xe9, 0xd4, 0xff]),
            ("M55,53 H73 A7,7 0 0 1 80,60 V87 A7,7 0 0 1 73,94 H55 A7,7 0 0 1 48,87 V60 A7,7 0 0 1 55,53 Z", [0xff, 0xcb, 0x5c, 0xff]),
            ("M64,61 C70.5,68.5 73,74.5 73,80 C73,92 55,92 55,80 C55,74.5 57.5,68.5 64,61 Z", [0xff, 0xff, 0xff, 0xff]),
            ("M87,73 H109 A14,14 0 0 1 123,87 V109 A14,14 0 0 1 109,123 H87 A14,14 0 0 1 73,109 V87 A14,14 0 0 1 87,73 Z", [0x0a, 0x18, 0x28, 0xff]),
            ("M87,76 H109 A11,11 0 0 1 120,87 V109 A11,11 0 0 1 109,120 H87 A11,11 0 0 1 76,109 V87 A11,11 0 0 1 87,76 Z", [ar, ag, ab, aa]),
            ("M86,84 H95 A2,2 0 0 1 97,86 V110 A2,2 0 0 1 95,112 H86 A2,2 0 0 1 84,110 V86 A2,2 0 0 1 86,84 Z M102,84 H110 A2,2 0 0 1 112,86 V94 A2,2 0 0 1 110,96 H102 A2,2 0 0 1 100,94 V86 A2,2 0 0 1 102,84 Z M102,99 H110 A2,2 0 0 1 112,101 V110 A2,2 0 0 1 110,112 H102 A2,2 0 0 1 100,110 V101 A2,2 0 0 1 102,99 Z", [0xff, 0xff, 0xff, 0xff]),
        ];
        for &(svg, [r, g, b, a]) in shapes {
            rc.set_paint(peniko::Color::from_rgba8(r, g, b, a));
            if let Ok(p) = kurbo::BezPath::from_svg(svg) {
                rc.fill_path(&p);
            }
        }
        rc.flush();
        let mut pm = vello_cpu::Pixmap::new(px as u16, px as u16);
        let mut res = vello_cpu::Resources::new();
        rc.render(&mut pm, &mut res);
        let ci = egui::ColorImage::from_rgba_premultiplied([px as usize, px as usize], pm.data_as_u8_slice());
        let t = crate::widgets::load_texture(ctx, "lantern_mark", ci, egui::TextureOptions::LINEAR);
        ctx.data_mut(|d| d.insert_temp(key, t.clone()));
        t
    });
    let side = rect.width().min(rect.height());
    let r = Rect::from_center_size(rect.center(), vec2(side, side));
    ui.painter().image(tex.id(), r, Rect::from_min_max(pos2(0.0, 0.0), pos2(1.0, 1.0)), Color32::WHITE);
}

''' + text[b:])
    t.cut(about, "if discord_button(ui,", "ui.horizontal(|ui| {")
    t.replace(
        about,
        '[("Lantern Design page", "appPage"), ("GitHub", "github"), ("github.com/Bluetwinklez/lantern", "website"), ("Report an issue", "issues")]',
        '[("Releases", "appPage"), ("GitHub", "github"), ("Lantern", "website"), ("Report an issue", "issues")]',
    )
    t.cut(about, "ui.add_space(16.0);\n            ui.separator();", "ui.add_space(12.0);")
    t.replace("crates/ui-egui/src/lib.rs", "accent: Some([0x7b, 0xb5, 0x1c]),", "accent: Some([0xc2, 0x3b, 0x7a]),")

    # Windows MSI help link and Linux AppStream metadata.
    t.replace(
        "packaging/windows/lantern-design.wxs",
        '<Property Id="ARPHELPLINK" Value="https://github.com/Bluetwinklez/lantern/issues" />',
        f'<Property Id="ARPHELPLINK" Value="{repo}/issues" />',
    )
    meta = "packaging/linux/io.github.bluetwinklez.lantern-design.metainfo.xml.in"
    t.replace(meta, '  <url type="contact">https://github.com/Bluetwinklez/lantern/issues</url>\n', "")
    t.cut(meta, "<screenshots>", "<branding>")

    # Icon notices and docs.
    t.write("assets/app-icon/README.md", "# Lantern Design icons\n\nDrawn by `rename/icons.py` in "
            "[lantern-libs](https://github.com/Bluetwinklez/lantern-libs): the Lantern mark with a per-app badge.\n")
    own = ("Original Lantern artwork by Bluetwinklez, generated by rename/icons.py in lantern-libs.\n"
           "Licensed under either the MIT License or the Apache License, Version 2.0, at your option\n"
           "(LICENSE-MIT and LICENSE-APACHE).\n")
    t.write("assets/app-icon/LICENSE.txt", "Lantern Design app icon and the files derived from it.\n\n" + own)
    t.delete("assets/app-icon/nightly-provenance.json")

    t.write("README.md", f"""# Lantern Design

A page layout and desktop publishing app for Windows: multi-page spreads, master pages, typography,
styles, preflight and PDF/IDML/EPUB export. Part of the [Lantern](https://github.com/Bluetwinklez/lantern) apps.

Download the installer from [Releases]({repo}/releases) and check
it against `SHA256SUMS.txt`. The builds are not code-signed, so Windows asks before running them.

## Origin and licence

This is a modified version of an open-source project, licensed MIT OR Apache-2.0
(`LICENSE-MIT`, `LICENSE-APACHE`). The original copyright and third-party notices are kept in
`NOTICE`, `ASSETS.md` and `contributors/`; `NOTICE` describes what was changed.
Lantern is not affiliated with or endorsed by the original authors.

Shared code: [lantern-libs](https://github.com/Bluetwinklez/lantern-libs), which also holds the
script that produces this tree from an upstream release (`rename/`).
""")
    t.delete("ROADMAP.md")

    # CI workflow: Design bundles its translations in-crate (no `lantern-i18n.rev`).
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
    t.write(".github/workflows/lantern.yml", ci)
