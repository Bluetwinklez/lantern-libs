// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Vector and shape tools: gradient editing, the Pen and path editing, strokes and corners, shapes, slices, artboards and connectors, Crop and Perspective Crop, Free Transform, measure, symmetry and brush presets.
#![warn(missing_docs)]

pub mod geometry;
pub mod stroke;
#[cfg(feature = "ui")]
pub mod ui;

#[cfg(feature = "screen-testing")]
pub mod testing {
    //! The registrations of this crate's stories, for the `tests/it` harness.

    #[cfg(feature = "suite")]
    lantern_ui::registry!();
}

#[cfg(all(test, feature = "screen-testing"))]
extern crate self as lantern_draw;
#[cfg(all(test, feature = "screen-testing"))]
#[path = "../tests/it/main.rs"]
pub(crate) mod integration;

#[cfg(test)]
fn main() {
    lantern_ui::registry!();
    lantern_ui::testing::run(module_path!(), env!("CARGO_PKG_NAME"), &lantern_ui::testing::Registry::of(&[register]));
}
