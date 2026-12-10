// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-table: every test is a registered trial.

pub(crate) mod conditions;
pub(crate) mod grid;
pub(crate) mod outline;
pub(crate) mod refpick;
pub(crate) mod slicer;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(module_path!(), env!("CARGO_PKG_NAME"), &lantern_ui::testing::Registry::of(&[register, lantern_table::ui::testing::register]));
}
