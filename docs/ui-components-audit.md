# Shared UI component audit

The best first extraction is the embedded SVG icon catalog used by Lantern Photo, Lantern Vector and Lantern PDF. It has a small boundary, real consumers and little dependence on application behavior. The pilot puts that machinery in `lantern-ui::icons` and adopts it in all three apps. A second component, `lantern-ui::buttons::IconButton`, is adopted by Lantern Photo and Lantern PDF. The pane extension adds tab fitting and interaction in Lantern Photo/Lantern Vector, split geometry in Lantern Design/Lantern Photo, and split geometry plus resize handles in Lantern Film/Lantern Effect.

The broader opportunity is a collection of reusable UI components. All twelve Rust Lantern apps use egui 0.36, but their themes, document models, numeric fields and docking behavior have evolved differently. Shared components should accept small style values and return interactions; each app should continue to choose its layout, command, localization and document semantics.

This covers item 3 of [lantern-libs issue 2](upstream issue 2). The [earlier four-app comparison](upstream issue 647) is useful background, but the findings below come from the pinned source revisions listed at the end. This is a source audit, not a claim that every application has passed interactive or cross-platform acceptance.

## Scope and current libraries

The inventory covers the twelve Rust editor apps. The current docking migration covers nine creative editors: Lantern Photo, Lantern Vector, Lantern Design, Lantern Light, Lantern Film, Lantern Effect, Lantern Sound, Lantern CAD and Lantern PDF. The Lantern Word, Lantern Grid and Lantern Deck pilots remain supporting evidence for earlier component reuse and are outside that migration. Service repositories, fonts, test corpora, archived predecessors and unrelated organization repositories are outside the UI scope.

| App | Current UI and useful source | Behavior a shared component must preserve |
| --- | --- | --- |
| Lantern Photo | egui/eframe 0.36; [tokens][pc-theme], [widgets][pc-widgets], [SVG icons][pc-icons], [dock][pc-dock], [rulers][pc-rulers] | Five themes, raster units and resolution, foreground/background colors, grouped panels, tool cursors and command coalescing. |
| Lantern Vector | egui/eframe 0.36; [tokens][vc-theme], [widgets][vc-widgets], [SVG icons][vc-icons], [dock][vc-dock], [canvas rulers][vc-canvas] | Four brightness levels, point-based units, icon rails and flyouts, named/spot/gradient swatches, tool-name aliases. |
| Lantern Design | egui/eframe 0.36; [tokens][dc-theme], [widgets][dc-widgets], [painter icons][dc-icons], [dock][dc-dock], [canvas][dc-canvas] | Four brightness levels plus high contrast, page/spread coordinates, mixed measurements, numeric spinners, floating panels and RTL text. |
| Lantern PDF | egui/eframe 0.36; [tokens][pdf-theme], [widgets][pdf-widgets], [SVG icons][pdf-icons], [dialogs][pdf-dialogs] | System/light/dark preferences, tool catalog, accessible button labels, PDF page coordinates and progress cancellation. |
| Lantern Light | egui/eframe 0.36; [tokens][lc-theme], [widgets][lc-widgets], [menus][lc-menu] | Develop control specifications, reset/fine-adjust gestures, catalog selection and label colors, preview-only explanations. |
| Lantern Film | egui/eframe 0.36; [tokens][fc-theme], [widgets][fc-widgets], [dock][fc-dock] | Three themes, configurable highlights/contrast, split/tab workspaces, compact tool/meter panels, timecode and media focus. |
| Lantern Effect | egui/eframe 0.36; [tokens][ec-theme], [widgets][ec-widgets], [dock][ec-dock] | Three themes plus brightness adjustment, stacked panels and floating layouts, panel-local Tab navigation, composition/viewer identity. |
| Lantern Word | egui/eframe 0.36; [tokens][wc-theme], [ribbon widgets][wc-widgets], [canvas rulers][wc-canvas] | Light/dark appearance, contextual command availability and shortcuts, document theme colors, paragraph indents and tabs. |
| Lantern Grid | egui/eframe 0.36; [tokens][gc-theme], [ribbon widgets][gc-widgets], [dialogs][gc-dialogs] | Light/dark appearance, spreadsheet cell styles and theme tints, formula/selection focus, command-backed dialogs. |
| Lantern Deck | egui/eframe 0.36; [tokens][deck-theme], [ribbon widgets][deck-widgets], [canvas rulers][deck-canvas] | Light/dark appearance, split buttons and galleries, slide theme references, contextual ribbon tabs and shape editing. |
| Lantern CAD | egui/eframe 0.36; [tokens][cad-theme], [chrome][cad-chrome], [palettes][cad-palettes], [dialogs][cad-dialogs] | Drafting toggles, command-line state, model/layout tabs, CAD property types and multicolor painter icons. |
| Lantern Sound | egui/eframe 0.36; [tokens][sc-theme], [widgets][sc-widgets], [toolbar][sc-toolbar], [edit window][sc-edit] | Edit/mix controls, nonlinear dB meters, pan/fader interaction, record state and selectable audio rulers. |

The Rust applications keep egui at the frontend layer. The pilot follows that rule: only their UI crates depend on `lantern-ui`; engine, document and rendering crates do not. Their layer checkers reject a direct dependency on the shared crate below the UI layer: L6 in Lantern Photo/Lantern Vector/Lantern Design/Lantern Word/Lantern Grid/Lantern Deck/Lantern Sound, L5 in Lantern Film/Lantern Effect/Lantern Light/Lantern CAD and L7 in Lantern PDF. The crate depends on egui without enabling its default features. Apps retain their existing `egui_extras` SVG loader and renderer setup.

## Extraction priorities

These are proposed boundaries and adoption pairs, not a commitment to build a framework or migrate every app at once.

| Order | Component | Type of sharing | Initial consumers | Reference and reason |
| --- | --- | --- | --- | --- |
| 1 | Embedded SVG catalog | Extract with two small style policies | Lantern Photo, Lantern Vector, Lantern PDF | Lantern Photo's owned `Arc` bytes avoid leaked allocations; the existing loaders already have almost the same responsibilities. Implemented in the pilot. |
| 2 | Small controls and component styles | Share components | Lantern PDF and Lantern Photo for buttons; Lantern Grid and Lantern Deck for ribbon pieces | Lantern PDF exposes accessibility metadata on its painted controls. Keep the caller's label, geometry, colors, enabled state and command handling. Icon buttons and ribbon-tab interaction are implemented; split buttons and galleries remain proposed. |
| 3 | Numeric editing state | Consolidate selected behavior | Lantern Film and Lantern Effect, then Lantern Light | Lantern Effect adds finite-value checks and panel-local Tab behavior; Lantern Light has explicit cancel/reset and step semantics. These are useful references, not interchangeable implementations. |
| 4 | Swatch grid and color-field painting | Share components | Lantern Word/Lantern Grid/Lantern Deck for grids; Lantern Photo/Lantern Vector for fields | The visual primitives overlap, while the values returned and color-management requirements differ. |
| 5 | Menu viewport and navigation helpers | Consolidate selected behavior | Lantern Photo, Lantern Light, Lantern Vector | Scrolling, overflow and focus are reusable. Menu catalogs, native menus, shortcut resolution and dispatch remain app-owned. |
| 6 | Ruler tick layout and painting | Standardize a primitive API | Lantern Vector and Lantern Design, then Lantern Photo/Lantern Word/Lantern Deck | Share bounded tick placement and painting with caller-supplied labels and coordinates. Keep units, guide commands and paragraph markers outside. |
| 7 | Pane controls | Share geometry and interactions; keep application policy in apps | Lantern Photo, Lantern Vector, Lantern Design, Lantern Film, Lantern Effect | Tabs, bounded splits and resize handles are implemented. The subsequent optional [docking model and renderer](ui-docking.md) have separate consumer migration and acceptance requirements. |

The [theme comparison](theme-infrastructure.md) verifies all eight principal theme modules and extracts their first common mechanism: `theme::WidgetPalette`, used by Lantern Vector, Lantern Design and Lantern Light to style egui widget states while retaining their full palettes.

Theme roles belong beside the components that consume them. `IconButtonStyle` contains fills, borders, icon and focus colors for the implemented button. That does not require all apps to replace their `Tokens` structs or serialize the same theme enum. Panels, inspectors and dialogs can then reuse those controls while retaining their application-specific contents.

## Icons and the first extraction

Lantern Photo embeds 118 SVGs, Lantern Vector 259, and Lantern PDF 184 through their `icon_data.rs` catalogs. Lantern Photo and Lantern PDF have identical `white_icons` preparation functions at these revisions. Lantern Vector uses the same replacement approach but leaks each prepared buffer to obtain a static slice. The pilot takes the owned-byte approach from Lantern Photo.

| Policy | Lantern Photo | Lantern Vector | Lantern PDF |
| --- | --- | --- | --- |
| `currentColor` replacement | `#ffffff` | `white` | `#ffffff` |
| Exact two-unit stroke replacement | `1.75` | `1.6` | `1.75` |
| Fallback icon | `square` | `square-dashed` | `square` |
| Existing URI prefix | `bytes://icons/` | `bytes://icon/` | `bytes://icons/` |
| Name used in fallback URI | Requested name | Requested name | Resolved fallback name |
| Existing prepared storage | Shared `Arc` | Leaked static slice | Shared `Arc` |

`SvgIconSet` owns prepared bytes and returns egui image sources. Each app supplies its embedded catalog, literal SVG substitutions, URI prefix and fallback. Tool aliases, tint, size, labels and tool cursors remain in the app; the button component accepts the app's hover/selected/pressed style policy. SVG parsing and rasterization stay with `egui_extras`.

The pilot retains all three consumers' cache keys and exact SVG bytes. Its characterization tests cover all 561 catalog entries, tool aliases and missing-name fallbacks. Shared-crate tests cover both style policies, repeated shared-byte lookups, an absent fallback, duplicate names, lossy UTF-8 compatibility and actual SVG rasterization at 16, 24 and 48 pixels. See the [crate guide](../crates/ui/README.md) for the API and limits.

The SVG substitution is deliberately narrow: it preserves the existing literal replacements rather than becoming a general SVG/CSS processor. The catalog is trusted compiled-in data. A new set in the same egui context must use a distinct URI prefix, because egui caches by URI. The existing app prefixes remain appropriate when each app owns its context.

Lantern PDF resolves the fallback name before requesting a source, preserving its existing URI policy. This replaces its indexed fallback lookup with the shared non-panicking lookup; the shared absent-fallback test covers a catalog without that entry. No icon assets move.

Most other Rust apps draw icons with egui's painter. Converting them all to SVG would be a separate visual change with different cost and fidelity questions. Common icon assets are a future candidate after checking file hashes, ownership and each app's asset manifest; Lantern trademarks remain outside such a library.

## Themes and common controls

The `Tokens` name does not imply a common schema. Lantern Photo combines palette, layout radii, layer-label colors and histogram styling. Lantern Design includes high contrast and page-layout chrome. Lantern Film and Lantern Effect include timeline/panel colors; Lantern Grid's theme also covers grid headers and selection. Lantern CAD and Lantern Sound use domain-specific colors for drafting or transport states. The [theme sources above](#scope-and-current-libraries) show why replacing them with a union of every field would increase coupling.

The implemented icon button uses an explicit style struct and a supplied icon painter. It returns `egui::Response` so the app owns dispatch. A future split button should return distinct main/arrow responses. Prefer stable IDs supplied by the caller to IDs derived from translated labels. Keep dimensions configurable where they already differ. Use Lantern PDF's [button and split-pill accessibility metadata][pdf-widgets] and Lantern Light's [control descriptions and tests][lc-widgets] as references; appearance alone is insufficient.

An icon button or ribbon split button should be accepted only after mouse, keyboard activation, disabled behavior, focus indication, accessible label and main-versus-arrow hit regions are covered. The icon button deliberately adds a visible keyboard-focus outline in Lantern Photo and Lantern PDF, and an accessible label/selection state in Lantern Photo. Existing hover, selected and pressed treatments remain app-specific. Tests cover click cancellation, keyboard activation, disabled state, label translation without losing identity, duplicate labels and Tab order, focus painting, and invalid geometry. Ribbon split buttons remain proposed.

Inspectors remain app-owned. A layer inspector, a CAD property palette, a spreadsheet format panel and an audio mixer describe different document data and editing transactions. They can share labels, rows, numeric fields, sections and color chips without sharing a panel enum or pulling an engine into a UI utility crate. Similarly, common dialog framing can be separated from save confirmation, color sampling, export settings and progress/cancellation semantics.

## Numeric controls

[Lantern Vector's fields][vc-widgets] parse document units and expressions, scrub labels, select text on focus and handle wheel/key steps with modifier policies. [Lantern Design's `NumField`][dc-widgets] carries measure/number kinds, optional mixed values and spinner controls. Both need their own unit conversion and commit rules.

[Lantern Film's `hot_number`][fc-widgets] and [Lantern Effect's `hot_number_at`][ec-widgets] are a more focused comparison. Lantern Effect supports panel-local Tab order, decimal commas, cancellation and finite-value validation, and returns drag-completion information. Lantern Film's simpler helper does not expose the same completion contract. [Lantern Light's slider][lc-widgets] uses `ControlSpec`, stepped/clamped parsing, Shift for fine adjustment and double-click reset. Shift multiplies the film/effect scrub step instead. Sharing those gestures without a policy would change behavior.

A useful shared layer would manage the edit buffer, focus transitions and commit/cancel/drag lifecycle, with caller-supplied parse/format functions and step/modifier policy. It should return a value plus an edit phase; the caller groups undo history. Keep timecode, percentages, picas and color channels in adapters. Tests need non-finite values, invalid or inverted ranges, empty/mixed values, overflow, Escape, focus loss, Tab, repeated keys, wheel ownership and exactly one undo transaction per drag. Do not extract the current helpers wholesale before those differences are characterized.

## Colors and swatches

Lantern Word's [color grid][wc-widgets] returns a hex string from RGB colors. Lantern Grid's [palette][gc-widgets] applies the spreadsheet model's tint function and also returns hex strings. Lantern Deck's [grid][deck-widgets] returns `ColorRef`, preserving theme-slot references; it distinguishes no selection from an explicit no-color result. A shared grid should receive already-resolved display colors plus opaque IDs and return an ID. It must not flatten Lantern Deck's theme reference into RGB or impose one tint formula on the three apps.

Lantern Photo's [picker][pc-picker] has component fields, Lab/CMYK/hex inputs, gamut/web warnings and canvas sampling, with foreground/background and command-backed commit behavior. Lantern Vector's [picker][vc-picker] has a related field/slider model and feeds its own paint and swatch types. These are good sources for a shared 2D color-field painter and hit testing. Color conversions, profile choice, original/new color, sampling and dialog acceptance should remain injected or app-owned. An sRGB preview chip is not a document color model.

egui's built-in color widgets are worth using for simple sRGB controls. They do not replace these complete document-aware dialogs. Before sharing a custom field, test hue retention at zero saturation, field/slider round trips, out-of-range input, alpha previews and the app's existing color-profile behavior.

## Menus and dialogs

[Lantern Photo's menu navigation][pc-menu-nav] has scrolling and keyboard behavior with a [dedicated test module][pc-menu-tests]; `widgets::menu_scroll` also serves context menus. Lantern Light separates a [menu level][lc-menu-level] from its menu definitions. Lantern Vector's [menus][vc-menus] add dynamic labels, command availability, swatches, fonts and native-menu integration. Those are different layers.

Share viewport-constrained popup geometry, scrolling, hover delays and focus/navigation state before sharing a menu tree. Inputs should be display labels, stable IDs, checked/enabled state and callbacks or returned selections. The app resolves shortcuts, localizes labels and runs commands. Native menu services belong to issue 2's platform workstream, so this audit does not propose a second OS integration abstraction.

Dialog shells need explicit modality, Escape/default-button policy, focus restoration and child-popup handling. Lantern CAD uses ordinary [egui windows][cad-dialogs] for some tools; Lantern Photo has a [dialog stack][pc-dialogs] and canvas interactions during color sampling. One unconditional modal wrapper would lose these differences. Preserve existing save/cancel behavior and test nested popups, narrow windows and focus recovery before adopting a shell.

## Rulers and docking

[Lantern Photo's rulers][pc-rulers] use pixels and document resolution, have unit-menu/guide-drag tests and normalize flipped ranges. [Lantern Vector][vc-canvas] and [Lantern Design][dc-canvas] use document units and their own tick/label painting; Lantern Design also has page/spread origins and stacked vertical labels. [Lantern Word][wc-canvas] adds paragraph indent and tab-stop interaction. [Lantern Deck][deck-canvas] paints slide rulers. Lantern Sound's [ruler area][sc-edit] is based on audio time formats. A generic list of ticks can serve these consumers; a shared unit enum or guide controller cannot yet.

Start with an axis range, screen transform, tick budget and caller-produced labels. Tick generation must terminate for tiny zoom, non-finite values and enormous ranges. Guides, indent markers, unit menus and time conversion stay in adapters. Reuse the existing ruler tests as characterization and add bounded-work tests before extracting loops.

Lantern Film's [dock tree][fc-dock] has splits, fixed/relative sizes and tab groups. Lantern Effect's [dock tree][ec-dock] adds stacks, floating layouts and additional panel/viewer identities. Lantern Photo's [dock][pc-dock] allocates vertical groups with preferred/minimum/fill heights and has [interaction/persistence tests][pc-dock-tests]. Lantern Vector and Lantern Design also have icon rails and flyouts. These are related capabilities, not a single interchangeable serialized model.

The pane extraction compared [egui_dock 0.21.1](https://docs.rs/egui_dock/0.21.1/egui_dock/) and [egui_tiles 0.17.1](https://docs.rs/egui_tiles/0.17.1/egui_tiles/) at their egui 0.36 APIs. `egui_dock` offers binary fraction splits and floating egui windows within one OS window. `egui_tiles` offers tab, linear and grid containers with relative shares. Neither directly represents Lantern Effect's accordion stack plus Lantern Film/Lantern Effect's fixed-first/fixed-second sizing. Migrating either would require adapters for saved layouts, panel IDs and commands, as well as bounds on untrusted layout traversal. This source comparison does not establish runtime acceptance of either library.

The initial extraction kept a small boundary: `lantern-ui::tabs` fits labels and registers accessible tab interactions; `lantern-ui::layout` computes one bounded split and reports resize movement. At that stage, apps retained dock trees, panel contents, stacks, floating state and serialization. Lantern Photo and Lantern Vector retained their existing overflow/drag policies in adapters; Lantern Vector gained fitted tabs and an overflow menu. Lantern Film and Lantern Effect retained fixed and relative sizing, with focusable resize handles. Lantern Design and Lantern Photo reused geometry for their existing split document views.

The subsequent optional `lantern-ui::docking` module adds validated layout transactions, saved locations and an optional customizable renderer. Its [contract and host boundary](ui-docking.md) supersede the primitive-only boundary for consumers that adopt it. Panel registries, document state, commands, application menus and native window ownership remain in each app. Primitive-adapter checks do not establish acceptance of a later docking migration.

The shared geometry relaxes minima in tiny areas and rejects non-finite or inverted inputs. Lantern Effect's former inverted-clamp case receives a synthetic regression test. Interaction tests cover pointer deltas, arrow keys, focus indication and AccessKit identity/value/actions; application tests retain responsibility for docking, pane focus, document cameras and saved layouts.

## Adoption and acceptance

`lantern-ui` exposes focused components; each app adopts them independently through its UI crate and pins an immutable shared revision. The original primitive-adapter trial covered all twelve Rust apps; its evidence below is separate from the current nine-app docking integration:

| App | Shared mechanisms | Preserved application responsibilities |
| --- | --- | --- |
| Lantern Photo | SVG catalogs, icon buttons, tabs, split geometry | Five themes, Classic bevels, dock groups, canvas state and commands |
| Lantern Vector | SVG catalogs, tabs, widget-state theme application | Theme presets, dock/floating models and tool aliases |
| Lantern Design | Split geometry, widget-state theme application | High Contrast, input exceptions, taskbars and document focus |
| Lantern PDF | SVG catalogs, icon buttons, document/Combine tab interaction | Horizontal scrolling, stable document IDs, dirty/RTL labels and close requests |
| Lantern Film | Split geometry and resize handles | Fixed/relative pane sizing, workspace state and timeline focus |
| Lantern Effect | Split geometry and resize handles | Accordion stacks, floating layouts and composition identity |
| Lantern Light | Widget-state theme application | Full dark palette, label colors, fonts and catalog state |
| Lantern Word | Ribbon-tab interaction | File/backstage state, contextual tabs, double-click collapse and commands |
| Lantern Grid | Ribbon-tab interaction and icon/toggle buttons | Formula/cell focus, command dispatch, undo and contextual tabs |
| Lantern Deck | Ribbon-tab interaction | Active-tab collapse, contextual selection, galleries and split buttons |
| Lantern CAD | Icon buttons | Multicolor icon painting, disabled tint and drafting commands |
| Lantern Sound | Icon and record-enable buttons | Transport-specific colors, track arming and audio commands |

The trials reuse existing APIs except for an opt-in `IconButton::single_shape_frame()` method.
Lantern Sound paints fill and border with one `Painter::rect`; splitting them changes translucent
edges. The option preserves that tessellation while the default retains existing consumers'
separate fill/stroke behavior. A shared regression compares the original and adapted meshes at
three display scales, enabled and disabled.

Lantern Word's pressed/selected button precedence and Lantern Deck's disabled hover behavior differ
from the shared button contract, so those controls stay local. Lantern PDF preserves inherited
foreground-stroke widths; Lantern Film/Lantern Effect use different foregrounds by widget state. Those
themes retain their own application functions.

Acceptance is recorded per application. The suite trial compares native offscreen renders at
normal and narrow widths and exercises keyboard, pointer, disabled and accessible-selection
behavior through the real adapters. Matching renders preserve each application's current layout;
they do not certify whole-app usability or physical-control behavior on every platform.

Six candidates remain held by existing application checks: Lantern CAD's renderer has a tautological
test assertion rejected by Clippy; Lantern Grid has date-conversion and frontend boolean-expression
lints; Lantern Sound's CLI argument filter and Lantern Word's hit-testing expression trigger
`nonminimal_bool`; Lantern Light has two GPU neural-network numerical failures; Lantern Effect retains
its earlier Audio Spectrum golden mismatch. The lint diagnostics occur in unchanged source with
Rust 1.96. Lantern Light's numerical failures also reproduce individually and together on its original
commit with GPU denoising enabled. Their focused adapter checks pass, but the full application
gates remain blocked. These candidates remain separate from the adapters whose complete local
checks pass.

Run the shared crate's fmt, strict Clippy, tests and wasm check, followed by each adopting app's own gates. Compare actual UI renders at normal and narrow sizes, verify pointer and keyboard interactions, and distinguish passing focused checks from full application acceptance. Local path overrides are development tools; dependency manifests use immutable Git pins.

A shared UI dependency stays above the engine boundary, compiles for wasm, preserves source notices and avoids panic paths. An app can roll back adoption independently by reverting its adapter and dependency pin. Dock trees, layout persistence, document identity, command catalogs and platform windows remain app-owned.
## Source revisions

Snapshot date: 2026-10-09. The source-audit links throughout this report resolve to the original revisions below. The later adapter scope is recorded above; source-audit revisions are not adapter release revisions.

| Repository | Revision |
| --- | --- |
| `Bluetwinklez/lantern-cad` | [`86f3199b400c`](upstream file 86f3199b400c271a1166103519b3785e4ac88e72) |
| `Bluetwinklez/lantern-deck` | [`4b09f35c1d6f`](upstream file 4b09f35c1d6fa50e2d94243a5d65d98fe49558e0) |
| `Bluetwinklez/lantern-design` | [`66c7ce7e96ec`](upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6) |
| `Bluetwinklez/lantern-effect` | [`2a460986ee7a`](upstream file 2a460986ee7a4b32656a3d434849693904b486bc) |
| `Bluetwinklez/lantern-film` | [`7b6c13447228`](upstream file 7b6c134472287db4367fca80bcb498240ba36567) |
| `Bluetwinklez/lantern-grid` | [`51b531be3e8b`](upstream file 51b531be3e8b3f5a19d2b7714a4780a79569ca92) |
| `Bluetwinklez/lantern-light` | [`88ea1a804b35`](upstream file 88ea1a804b35709e1fe436e3792adf0428b97daa) |
| `Bluetwinklez/lantern-pdf` | [`f626db25cca2`](upstream file f626db25cca2c89f8fa3f7e30d22bf59faea65ec) |
| `Bluetwinklez/lantern-photo` | [`e7a83ca342cd`](upstream file e7a83ca342cdff568254f85f442b9cc8afb08066) |
| `Bluetwinklez/lantern-sound` | [`eac0edd896cd`](upstream file eac0edd896cd6bdf27c0cdd0f9f9158c8956248a) |
| `Bluetwinklez/lantern-vector` | [`825d4fdb8b52`](upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a) |
| `Bluetwinklez/lantern-word` | [`d7d9702bda1f`](upstream file d7d9702bda1fe626952024dc37fd2624323dad0f) |

[pc-theme]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/theme.rs
[pc-widgets]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/widgets.rs
[pc-icons]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/icons.rs
[pc-dock]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/dock.rs
[pc-rulers]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/rulers.rs
[pc-picker]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/color_picker_ui.rs
[pc-menu-nav]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/menu_nav.rs
[pc-menu-tests]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/menu_nav_tests.rs
[pc-dock-tests]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/dock_tests.rs
[pc-dialogs]: upstream file e7a83ca342cdff568254f85f442b9cc8afb08066/crates/ui-egui/src/dialogs.rs
[vc-theme]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/theme.rs
[vc-widgets]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/widgets.rs
[vc-icons]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/icons.rs
[vc-dock]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/dock.rs
[vc-canvas]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/canvas.rs
[vc-picker]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/dialogs/color_picker.rs
[vc-menus]: upstream file 825d4fdb8b527c597855d273fb4bcc1971855b6a/crates/ui-egui/src/menus.rs
[dc-theme]: upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6/crates/ui-egui/src/theme.rs
[dc-widgets]: upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6/crates/ui-egui/src/widgets.rs
[dc-icons]: upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6/crates/ui-egui/src/icons.rs
[dc-dock]: upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6/crates/ui-egui/src/dock.rs
[dc-canvas]: upstream file 66c7ce7e96ec286a091878cc2541ee8369aa79d6/crates/ui-egui/src/canvas.rs
[pdf-theme]: upstream file f626db25cca2c89f8fa3f7e30d22bf59faea65ec/crates/ui-egui/src/theme.rs
[pdf-widgets]: upstream file f626db25cca2c89f8fa3f7e30d22bf59faea65ec/crates/ui-egui/src/widgets.rs
[pdf-icons]: upstream file f626db25cca2c89f8fa3f7e30d22bf59faea65ec/crates/ui-egui/src/icons.rs
[pdf-dialogs]: upstream file f626db25cca2c89f8fa3f7e30d22bf59faea65ec/crates/ui-egui/src/dialogs.rs
[lc-theme]: upstream file 88ea1a804b35709e1fe436e3792adf0428b97daa/crates/ui-egui/src/theme.rs
[lc-widgets]: upstream file 88ea1a804b35709e1fe436e3792adf0428b97daa/crates/ui-egui/src/widgets.rs
[lc-menu]: upstream file 88ea1a804b35709e1fe436e3792adf0428b97daa/crates/ui-egui/src/menubar.rs
[lc-menu-level]: upstream file 88ea1a804b35709e1fe436e3792adf0428b97daa/crates/ui-egui/src/menu_level.rs
[fc-theme]: upstream file 7b6c134472287db4367fca80bcb498240ba36567/crates/ui-egui/src/theme.rs
[fc-widgets]: upstream file 7b6c134472287db4367fca80bcb498240ba36567/crates/ui-egui/src/widgets.rs
[fc-dock]: upstream file 7b6c134472287db4367fca80bcb498240ba36567/crates/ui-egui/src/dock.rs
[ec-theme]: upstream file 2a460986ee7a4b32656a3d434849693904b486bc/crates/ui-egui/src/theme.rs
[ec-widgets]: upstream file 2a460986ee7a4b32656a3d434849693904b486bc/crates/ui-egui/src/widgets.rs
[ec-dock]: upstream file 2a460986ee7a4b32656a3d434849693904b486bc/crates/ui-egui/src/dock.rs
[wc-theme]: upstream file d7d9702bda1fe626952024dc37fd2624323dad0f/crates/ui-egui/src/theme.rs
[wc-widgets]: upstream file d7d9702bda1fe626952024dc37fd2624323dad0f/crates/ui-egui/src/widgets.rs
[wc-canvas]: upstream file d7d9702bda1fe626952024dc37fd2624323dad0f/crates/ui-egui/src/canvas.rs
[gc-theme]: upstream file 51b531be3e8b3f5a19d2b7714a4780a79569ca92/crates/ui-egui/src/theme.rs
[gc-widgets]: upstream file 51b531be3e8b3f5a19d2b7714a4780a79569ca92/crates/ui-egui/src/widgets.rs
[gc-dialogs]: upstream file 51b531be3e8b3f5a19d2b7714a4780a79569ca92/crates/ui-egui/src/dialogs.rs
[deck-theme]: upstream file 4b09f35c1d6fa50e2d94243a5d65d98fe49558e0/crates/ui-egui/src/theme.rs
[deck-widgets]: upstream file 4b09f35c1d6fa50e2d94243a5d65d98fe49558e0/crates/ui-egui/src/widgets.rs
[deck-canvas]: upstream file 4b09f35c1d6fa50e2d94243a5d65d98fe49558e0/crates/ui-egui/src/canvas.rs
[cad-theme]: upstream file 86f3199b400c271a1166103519b3785e4ac88e72/crates/ui-egui/src/theme.rs
[cad-chrome]: upstream file 86f3199b400c271a1166103519b3785e4ac88e72/crates/ui-egui/src/chrome.rs
[cad-palettes]: upstream file 86f3199b400c271a1166103519b3785e4ac88e72/crates/ui-egui/src/palettes.rs
[cad-dialogs]: upstream file 86f3199b400c271a1166103519b3785e4ac88e72/crates/ui-egui/src/dialogs.rs
[sc-theme]: upstream file eac0edd896cd6bdf27c0cdd0f9f9158c8956248a/crates/ui-egui/src/theme.rs
[sc-widgets]: upstream file eac0edd896cd6bdf27c0cdd0f9f9158c8956248a/crates/ui-egui/src/widgets.rs
[sc-toolbar]: upstream file eac0edd896cd6bdf27c0cdd0f9f9158c8956248a/crates/ui-egui/src/toolbar.rs
[sc-edit]: upstream file eac0edd896cd6bdf27c0cdd0f9f9158c8956248a/crates/ui-egui/src/edit_window.rs
