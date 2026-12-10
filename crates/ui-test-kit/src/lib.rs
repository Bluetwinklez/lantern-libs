// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The test kits the lantern-ui crates' integration binaries share: components written with the derives, and a
//! frame driver for child viewports. Their registrations are this package's, so no library's suite runs them.
#![warn(missing_docs)]

// The kits name the library as `lantern_ui`, as the test files do.
extern crate lantern_ui_contract as lantern_ui;

pub mod body;
pub mod contract;
pub mod windows;

/// Registrations of the shared test components.
#[cfg(feature = "suite")]
pub mod testing {
    lantern_ui::registry!();
}
