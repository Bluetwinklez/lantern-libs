// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Raster image editing for Lantern apps: warps, adjustments, layer styles, selection tools and masks, the full-window editors, channels and scopes.
//!
//! [`scopes`], [`selection`], [`trace`], [`layer_style`], [`raw`] (the RAW Develop settings), [`save_images`] (its Save Images options) and [`fold_order`] work without egui and build on every target. The widgets are behind the `ui` feature.
#![warn(missing_docs)]

pub mod fold_order;
pub mod layer_style;
pub mod raw;
pub mod save_images;
pub mod scopes;
pub mod selection;
pub mod trace;
#[cfg(feature = "ui")]
pub mod ui;
pub mod wide_angle;

/// The registered stories and suite cases of the widgets, for `tests/it`.
#[cfg(feature = "screen-testing")]
pub mod testing {

    #[cfg(feature = "suite")]
    lantern_ui::registry!();
}

#[cfg(all(test, feature = "screen-testing"))]
extern crate self as lantern_imaging;
#[cfg(all(test, feature = "screen-testing"))]
#[path = "../tests/it/main.rs"]
pub(crate) mod integration;

#[cfg(test)]
fn main() {
    lantern_ui::registry!();
    lantern_ui::testing::run(module_path!(), env!("CARGO_PKG_NAME"), &lantern_ui::testing::Registry::of(&[register]));
}
