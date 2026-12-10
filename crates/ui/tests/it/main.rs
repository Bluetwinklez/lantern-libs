// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-ui: every test is a registered trial.

pub(crate) mod api_map;
pub(crate) mod canvas;
pub(crate) mod components_index;
pub(crate) mod form_dialogs;

pub(crate) mod shell;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(
        module_path!(),
        env!("CARGO_PKG_NAME"),
        &lantern_ui::testing::Registry::of(&[register, lantern_ui::testing::register_library]),
    );
}
