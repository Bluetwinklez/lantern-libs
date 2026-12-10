// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-ui-patterns: every test is a registered trial.

// The test files name the library as `lantern_ui`, as the crates that use it do.
extern crate lantern_ui_patterns as lantern_ui;

pub(crate) mod blend_keys;
pub(crate) mod docking;
pub(crate) mod form_dialogs;
pub(crate) mod language_packs;

// Panels family.
pub(crate) mod panels;

pub(crate) mod preferences;
pub(crate) mod presets;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(
        module_path!(),
        env!("CARGO_PKG_NAME"),
        &lantern_ui::testing::Registry::of(&[register, lantern_ui::testing::register, lantern_ui_test_kit::testing::register]),
    );
}
