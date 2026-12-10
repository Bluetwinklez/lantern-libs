// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
#![deny(clippy::unwrap_used, clippy::expect_used, clippy::panic, clippy::unimplemented, clippy::todo, clippy::unreachable)]

//! The fixture faces as an app's crate sees them; read by `lantern-fonts-build`'s tests.

use lantern_fonts_build::{EmbeddedFace, ServedFace};

/// The faces the build script embedded.
pub static LANTERN_FONTS: &[EmbeddedFace] = include!(concat!(env!("OUT_DIR"), "/lantern_fonts.rs"));

/// The faces the build script wrote for serving.
pub static LANTERN_FONTS_SERVED: &[ServedFace] = include!(concat!(env!("OUT_DIR"), "/lantern_fonts_served.rs"));
