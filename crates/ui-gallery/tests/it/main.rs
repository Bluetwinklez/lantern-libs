// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The viewer's integration tests: one binary, run by `libtest-mimic` over the registered trials.

pub(crate) mod mock;
pub(crate) mod overview;
pub(crate) mod panels;
pub(crate) mod registry;
pub(crate) mod viewer;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(module_path!(), env!("CARGO_PKG_NAME"), &lantern_ui::testing::Registry::of(&[register, lantern_ui_gallery::register_all]));
}
