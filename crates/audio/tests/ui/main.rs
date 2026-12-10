// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The trials of the lantern-audio widgets: every test is a registered trial.

mod controls;
mod meter;
mod mixer;
mod response;

lantern_ui::registry!();

fn main() {
    lantern_ui::testing::run(
        module_path!(),
        env!("CARGO_PKG_NAME"),
        &lantern_ui::testing::Registry::of(&[register, lantern_audio::testing::register, lantern_ui::testing::register]),
    );
}
