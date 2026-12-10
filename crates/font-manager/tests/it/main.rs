// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-font-manager: every test is a registered trial.

pub(crate) mod axes;
pub(crate) mod glyphs;
pub(crate) mod missing;
pub(crate) mod panel;
pub(crate) mod picker;
pub(crate) mod properties;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(
        module_path!(),
        env!("CARGO_PKG_NAME"),
        &lantern_ui::testing::Registry::of(&[register, lantern_font_manager::testing::register]),
    );
}
