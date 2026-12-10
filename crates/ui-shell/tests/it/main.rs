// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-ui-shell: every test is a registered trial.

// The test files name the library as `lantern_ui`, as the crates that use it do.
extern crate lantern_ui_shell as lantern_ui;

pub(crate) mod body;
pub(crate) mod commands;
pub(crate) mod contract;
pub(crate) mod dialog;
pub(crate) mod measure;
pub(crate) mod notices;

pub(crate) mod shell;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(
        module_path!(),
        env!("CARGO_PKG_NAME"),
        &lantern_ui::testing::Registry::of(&[register, lantern_ui::testing::register, lantern_ui_test_kit::testing::register]),
    );
}
