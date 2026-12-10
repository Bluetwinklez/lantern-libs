// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
#![deny(clippy::unwrap_used, clippy::expect_used, clippy::panic, clippy::unimplemented, clippy::todo, clippy::unreachable)]

//! The share dialog, the cloud Open and Save pages, the request-signatures dialog, the account
//! menu and the presence bar that every Lantern app shares.
//!
//! This is Bluetwinklez main's cloud and share UI as main wrote it in lantern-ui: raw egui, outside the
//! lantern UI library's component contract, themes and tokens. It is to be ported onto the
//! framework's components. Until then the `lantern-ui` facade re-exports `account`, `cloud`, `esign`,
//! `share` and `presence` from here, with the same `share`, `cloud` and `esign` features, so
//! `lantern_ui::…` paths stay as on main.

#[cfg(feature = "share")]
pub mod account;
mod buttons;
#[cfg(feature = "cloud")]
pub mod cloud;
#[cfg(feature = "esign")]
pub mod esign;
pub mod menu;
pub mod presence;
#[cfg(feature = "share")]
pub mod share;
