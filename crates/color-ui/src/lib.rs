// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Colour for Lantern apps: the colour picker, wells, swatch tables, ramps and the hex field.
//!
//! The widgets are behind the `ui` feature; the colour model and conversions are in `lantern-theme`.
//! Without `ui`, the crate has the helpers that need no egui: [`AreaMode`], [`GrayModel`],
//! [`CmykModel`], web-safe colours ([`web_safe`], [`not_web_safe`]), swatch files ([`palette`]), the display transform ([`display`]) and colour
//! harmonies ([`harmony`]) and gradient stops ([`gradient`]).
//! [`AreaMode`] (and `ui::RampKind`) serialize as their [`key`](AreaMode::key); the swatch and harmony settings types serialize too.
#![warn(missing_docs)]

mod cmyk;
pub mod display;
pub mod gradient;
mod gray;
pub mod harmony;
mod mode;
pub mod palette;
#[cfg(feature = "ui")]
pub mod ui;
mod web;

pub use cmyk::CmykModel;
pub use gray::GrayModel;
pub use mode::AreaMode;
pub use web::{not_web_safe, web_safe};

#[cfg(feature = "ui")]
pub use ui::{PanelSession, SystemPanel};

#[cfg(all(test, feature = "screen-testing"))]
extern crate self as lantern_color_ui;
#[cfg(all(test, feature = "screen-testing"))]
#[path = "../tests/it/main.rs"]
pub(crate) mod integration;

#[cfg(test)]
fn main() {
    lantern_ui::registry!();
    lantern_ui::testing::run(module_path!(), env!("CARGO_PKG_NAME"), &lantern_ui::testing::Registry::of(&[register]));
}
