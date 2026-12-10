"""Lantern Vector: what the rename can't express."""
import json
import uuid
from pathlib import Path

# Native `.vectorcraft` extension, MIME types, JSON envelope markers, and SVG/PDF/EPS round-trip
# editing markers must stay intact so previously saved files still open and round-trip.
KEEP = [
    r"(?<!storyteller)(?<!artcraft)(?<!Craft)\.(?i:vectorcraft)(?![A-Za-z0-9_-]|\.[A-Za-z])",
    r"application/x-vectorcraft(?:-template)?",
    r'\\?"format\\?"\s*:\s*\\?"vectorcraft\\?"',
    r'\["vectorcraft",',
    r"urn:vectorcraft:editing",
    r"</?vectorcraft:document",
    r"xmlns:vectorcraft",
    r"data-vectorcraft-mask",
    r"vectorcraft-id-",
    r"vectorcraft-editing\.vectorcraft",
    r"VectorCraft editing data; page hash ",
    r"%VectorCraft_BeginData: ",
    r"%VectorCraft_EndData",
]

RENAME = Path(__file__).resolve().parents[2]
UPSTREAM_FONTS = "16bbfc3d451fad51971ca3f2a28c1e69e279b67c"
FALLBACK_FONTS = "a47c57f4325656580517b601d8c5437812080725"


def apply(t, f):
    repo = "https://github.com/Bluetwinklez/lantern-vector"

    # Keep native file extensions, format markers, SVG namespace prefix, and legacy Twist
    # generator detection for upstream `.vectorcraft` files saved by VectorCraft >= 0.21.0.
    t.replace("crates/format/src/lib.rs", 'message(&file("lantern-vector", 9))', 'message(&file("vectorcraft", 9))')
    t.replace(
        "crates/svg/src/export/output.rs",
        'const OURS: [&str; 5] = ["svg", "xlink", "rdf", "dc", "lantern-vector"];',
        'const OURS: [&str; 5] = ["svg", "xlink", "rdf", "dc", "vectorcraft"];',
    )
    t.replace(
        "crates/engine/src/cmd/fileio/formats.rs",
        '    "lantern-vector",\n    "drawcraft",',
        '    "vectorcraft",\n    "drawcraft",',
        count=2,
    )
    t.replace(
        "apps/lantern-vector/src/tests.rs",
        '("lantern-vector", "application/x-vectorcraft"),',
        '("vectorcraft", "application/x-vectorcraft"),',
    )
    t.replace(
        "packaging/macos/Info.plist.in",
        "<array><string>lantern-vector</string><string>drawcraft</string></array>",
        "<array><string>vectorcraft</string><string>drawcraft</string></array>",
    )
    t.replace(
        "crates/doc/src/twist.rs",
        'let Some(version) = generator.and_then(|g| g.strip_prefix("Lantern Vector ")) else { return false };',
        'let Some(version) = generator.and_then(|g| g.strip_prefix("Lantern Vector ").or_else(|| g.strip_prefix("VectorCraft "))) else { return false };',
    )

    # Project links: remove Discord and upstream website, point at Bluetwinklez/lantern-vector.
    t.write("crates/engine/src/cmd/help.rs", f'''// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Help → project links (the Lantern app launcher, releases, GitHub repository and issue tracker).
//! The commands return the URL; the frontend opens it.

use serde_json::{{Value, json}};

use super::{{CommandSpec, Result, always, cmd}};

/// The app's id on GitHub.
pub const APP_ID: &str = "lantern-vector";
pub const WEBSITE_URL: &str = "https://github.com/Bluetwinklez/lantern";
pub const ISSUES_URL: &str = "{repo}/issues";

/// This app's releases page.
pub fn app_page_url() -> String {{
    format!("{{}}/releases", github_url())
}}

/// This app's source repository.
pub fn github_url() -> String {{
    format!("https://github.com/Bluetwinklez/{{APP_ID}}")
}}

pub fn specs() -> Vec<CommandSpec> {{
    vec![
        cmd!(query "help.issues", "Report an Issue", ["Help"], None, "{{}} → {{url}} issue tracker", always, |_, _| url(ISSUES_URL.into())),
        cmd!(query "help.website", "Lantern App Launcher", ["Help"], None, "{{}} → {{url}}", always, |_, _| url(WEBSITE_URL.into())),
        cmd!(query "help.appPage", "Lantern Vector Releases", ["Help"], None, "{{}} → {{url}} releases", always, |_, _| url(app_page_url())),
        cmd!(query "help.github", "Lantern Vector on GitHub", ["Help"], None, "{{}} → {{url}} source code, issues and releases", always, |_, _| url(github_url())),
        cmd!(query "help.links", "Links", [], None, "{{}} → {{issues, website, appPage, github}}", always, |_, _| {{
            Ok(json!({{ "issues": ISSUES_URL, "website": WEBSITE_URL, "appPage": app_page_url(), "github": github_url() }}))
        }}),
    ]
}}

fn url(u: String) -> Result<Value> {{
    Ok(json!({{ "url": u }}))
}}

#[cfg(test)]
mod tests {{
    use super::*;
    use crate::Session;

    #[test]
    fn links() {{
        let mut s = Session::new();
        assert_eq!(s.execute("help.issues", &json!({{}})).unwrap()["url"], "{repo}/issues");
        assert_eq!(s.execute("help.appPage", &json!({{}})).unwrap()["url"], "{repo}/releases");
        assert_eq!(s.execute("help.github", &json!({{}})).unwrap()["url"], "{repo}");
        assert_eq!(s.execute("help.links", &json!({{}})).unwrap()["website"], "https://github.com/Bluetwinklez/lantern");
    }}
}}
''')

    t.write("crates/ui-egui/src/community.rs", f'''// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Project links that About and Home list.

use crate::LanternVectorApp;

/// The launcher, releases and GitHub links as (English label, URL), in that order: the one source
/// About and Home list them from.
pub fn link_urls(app: &mut LanternVectorApp) -> [(&'static str, String); 3] {{
    let l = app.session.execute("help.links", &serde_json::json!({{}})).unwrap_or_default();
    let url = |k: &str| l[k].as_str().unwrap_or("").to_string();
    [
        (tl!("Lantern app launcher"), url("website")),
        (tl!("Lantern Vector releases"), url("appPage")),
        (tl!("Source code on GitHub"), url("github")),
    ]
}}

#[cfg(test)]
mod tests {{
    use super::*;

    /// The URLs the frame after `app`'s last action asked to open.
    fn opened_in_frame(app: &mut LanternVectorApp, ctx: &egui::Context) -> Vec<String> {{
        let mut out = ctx.run_ui(egui::RawInput::default(), |ui| app.tick(ui.ctx()));
        out.textures_delta.clear();
        out.platform_output
            .commands
            .into_iter()
            .filter_map(|c| match c {{
                egui::OutputCommand::OpenUrl(open) => Some(open.url),
                _ => None,
            }})
            .collect()
    }}

    #[test]
    fn link_clicks_open_the_right_urls() {{
        let mut app = LanternVectorApp::new(lantern_vector_engine::Session::new(), Default::default());
        let ctx = crate::testing::ui_context();
        let mut opened = vec![];
        for id in ["help.issues", "help.website", "help.appPage", "help.github"] {{
            crate::menus::invoke(&mut app, id, serde_json::json!({{}}));
            opened.extend(opened_in_frame(&mut app, &ctx));
        }}
        assert_eq!(
            opened,
            [
                "{repo}/issues",
                "https://github.com/Bluetwinklez/lantern",
                "{repo}/releases",
                "{repo}"
            ]
        );
        // The control channel / MCP path returns the URL without opening a browser.
        let v = app.run("help.github", serde_json::json!({{}})).unwrap();
        assert_eq!(v["url"], "{repo}");
        assert!(opened_in_frame(&mut app, &ctx).is_empty(), "nothing more is opened");
    }}

    #[test]
    fn link_urls_reads_the_three_help_links() {{
        crate::i18n::set_current(crate::i18n::Lang::EN);
        let mut app = LanternVectorApp::new(lantern_vector_engine::Session::new(), Default::default());
        let links = link_urls(&mut app);
        assert_eq!(links.each_ref().map(|(label, _)| *label), ["Lantern app launcher", "Lantern Vector releases", "Source code on GitHub"]);
        for (label, url) in &links {{
            assert!(url.starts_with("https://"), "{{label}}: {{url}}");
        }}
        assert_eq!(links, link_urls(&mut app), "the order is stable");
    }}
}}
''')

    # No chat server: remove the Discord button from the app bar, Home screen, About and menus.
    chrome = "crates/ui-egui/src/chrome.rs"
    t.replace(chrome, "    /// The community button.\n    Discord,\n", "")
    t.replace(
        chrome,
        "const SHOWN: [Trailing; 4] = [Trailing::Discord, Trailing::Search, Trailing::Safe, Trailing::Switcher];",
        "const SHOWN: [Trailing; 3] = [Trailing::Search, Trailing::Safe, Trailing::Switcher];",
    )
    t.replace(chrome, "            Trailing::Discord => Some(1),\n", "")
    t.replace(chrome, "            Trailing::Discord => crate::community::discord_button(app, ui),\n", "")
    chrome_tests = "crates/ui-egui/src/chrome/tests.rs"
    t.replace(
        chrome_tests,
        'let controls = ["Discord", "Search commands", "Choose a workspace"];',
        'let controls = ["Search commands", "Choose a workspace"];',
        count=2,
    )
    t.replace(chrome_tests, "if let Some(search) = shown[1] {", "if let Some(search) = shown[0] {")

    home = "crates/ui-egui/src/canvas/home.rs"
    t.cut(home, "let discord = crate::credits::discord_url(app);", "for ((label, url), icon) in")
    t.replace(home, '.links_title(tl!("Community"))', '.links_title(tl!("Project"))')

    credits = "crates/ui-egui/src/credits.rs"
    t.cut(credits, "/// The URL of the community Discord", "/// The About tab's contents.")
    t.replace(credits, "    let discord = discord_url(app);\n", "")
    t.replace(
        credits,
        '''    let mut info = AboutInfo::new(crate::os_window::name(), tl!("Open-source vector illustration in pure Rust."), crate::os_window::version())
        .links(links)
        .built_with(built_with)
        .icon(crate::brand::image());
    if !discord.is_empty() {
        info = info.community(AboutLink::new(tl!("Join our Discord"), discord));
    }
    info''',
        '''    AboutInfo::new(crate::os_window::name(), tl!("Open-source vector illustration in pure Rust."), crate::os_window::version())
        .links(links)
        .built_with(built_with)
        .icon(crate::brand::image())''',
    )

    tree = "crates/ui-egui/src/menus/tree.rs"
    t.replace(tree, 'c("Join Our Discord", "help.discord"),', 'c("Report an Issue", "help.issues"),')
    t.replace(tree, 'c("Lantern Website", "help.website"),', 'c("Lantern App Launcher", "help.website"),')
    t.replace(
        tree,
        'c("Lantern Vector on github.com/Bluetwinklez/lantern", "help.appPage"),',
        'c("Lantern Vector Releases", "help.appPage"),',
    )
    t.replace(tree, '        c("Join Our Discord", "help.discord").platforms(mac),\n', "")

    # Drop `@id\thelp.discord` rows from bundled TSV catalogs so `bundled_catalogs_are_consistent`
    # does not fail on the removed `help.discord` command id.
    for path in sorted((t.root / "crates/ui-egui/src/i18n").glob("*.tsv")):
        rel = path.relative_to(t.root).as_posix()
        text = t.read(rel)
        if text is None:
            continue
        lines = [ln for ln in text.splitlines(keepends=True) if not ln.startswith("@id\thelp.discord\t")]
        new = "".join(lines)
        if new != text:
            t.write(rel, new)

    # Link tests that previously invoked `help.discord`.
    t.replace(
        "crates/ui-egui/src/app/links.rs",
        '        app.open_link("help.discord");\n'
        '        assert_eq!(opened_in_frame(&mut app, &ctx), ["https://github.com/Bluetwinklez/lantern/issues"]);',
        '        app.open_link("help.github");\n'
        f'        assert_eq!(opened_in_frame(&mut app, &ctx), ["{repo}"]);',
    )
    t.replace(
        "apps/lantern-vector/src/tests.rs",
        '    app.open_link("help.discord");\n'
        '    frames.idle(2, |ui| app.tick(ui.ctx()));\n'
        '    assert_eq!(*opened.lock().unwrap(), ["https://github.com/Bluetwinklez/lantern/issues"], "the opener gets the link once");',
        '    app.open_link("help.github");\n'
        '    frames.idle(2, |ui| app.tick(ui.ctx()));\n'
        f'    assert_eq!(*opened.lock().unwrap(), ["{repo}"], "the opener gets the link once");',
    )

    # Lantern Vector accent colour (`#B7791F`, matching `rename/icons.py`), Windows MSI & COM CLSID,
    # and Linux AppStream metadata.
    t.replace("crates/ui-egui/src/lib.rs", "accent: Some([0xe8, 0x57, 0x3f]),", "accent: Some([0xb7, 0x79, 0x1f]),")
    t.replace(
        "packaging/windows/package.ps1",
        "FromHtml('#e8573f')",
        "FromHtml('#b7791f')",
    )
    t.replace(
        "packaging/windows/lantern-vector.wxs",
        '<Property Id="ARPHELPLINK" Value="https://github.com/Bluetwinklez/lantern/issues" />',
        f'<Property Id="ARPHELPLINK" Value="{repo}/issues" />',
    )
    clsid = uuid.uuid5(uuid.NAMESPACE_URL, f"{repo}#1971F5DA-D761-4655-AB25-6B3825BD1748")
    clsid_str = "{" + str(clsid).upper() + "}"
    h = clsid.hex
    clsid_val = f"0x{h[0:4]}_{h[4:8]}_{h[8:12]}_{h[12:16]}_{h[16:20]}_{h[20:24]}_{h[24:28]}_{h[28:32]}"
    thumb = "apps/lantern-vector-thumbnail-handler/src/lib.rs"
    t.replace(thumb, 'pub const CLSID: &str = "{1971F5DA-D761-4655-AB25-6B3825BD1748}";', f'pub const CLSID: &str = "{clsid_str}";')
    t.replace(thumb, "pub const CLSID_VALUE: u128 = 0x1971_f5da_d761_4655_ab25_6b38_25bd_1748;", f"pub const CLSID_VALUE: u128 = {clsid_val};")

    meta = "packaging/linux/io.github.bluetwinklez.lantern-vector.metainfo.xml.in"
    t.replace(meta, '  <url type="contact">https://github.com/Bluetwinklez/lantern/issues</url>\n', "")
    t.cut(meta, "<screenshots>", "<branding>")

    # Icon notices and docs.
    t.write("assets/app-icon/README.md", "# Lantern Vector icons\n\nDrawn by `rename/icons.py` in "
            "[lantern-libs](https://github.com/Bluetwinklez/lantern-libs): the Lantern mark with a per-app badge.\n")
    own = ("Original Lantern artwork by Bluetwinklez, generated by rename/icons.py in lantern-libs.\n"
           "Licensed under either the MIT License or the Apache License, Version 2.0, at your option\n"
           "(LICENSE-MIT and LICENSE-APACHE).\n")
    t.write("assets/app-icon/LICENSE.txt", "Lantern Vector app icon and the files derived from it.\n\n" + own)

    t.write("README.md", f"""# Lantern Vector

A vector illustration app for Windows: paths, brushes, gradients, live effects, typography, SVG and
PDF import/export. Part of the [Lantern](https://github.com/Bluetwinklez/lantern) apps.

Download the installer from [Releases]({repo}/releases) and check
it against `SHA256SUMS.txt`. The builds are not code-signed, so Windows asks before running them.

## Origin and licence

This is a modified version of an open-source project, licensed MIT OR Apache-2.0
(`LICENSE-MIT`, `LICENSE-APACHE`). The original copyright and third-party notices are kept in
`NOTICE`, `ASSETS.md`, `licenses/` and `contributors/`; `NOTICE` describes what was changed.
Lantern is not affiliated with or endorsed by the original authors.

Shared code: [lantern-libs](https://github.com/Bluetwinklez/lantern-libs), which also holds the
script that produces this tree from an upstream release (`rename/`).
""")
    t.delete("ROADMAP.md")

    # CI workflow: Vector bundles its `.tsv` translations in-crate (no `lantern-i18n.rev`) and its
    # MSI (`packaging/windows/package.ps1`) requires WixToolset.UI.wixext and WixToolset.Util.wixext.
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
