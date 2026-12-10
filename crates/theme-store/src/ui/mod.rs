// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The Preferences appearance page over the suite selection: [`AppearancePage`] and its [`ThemeChip`]s.

pub(crate) mod chip;
pub(crate) mod page;
#[cfg(feature = "suite")]
pub(crate) mod stories;

#[cfg(feature = "suite")]
lantern_ui::registry!();

pub use chip::{ThemeChip, ThemeChipOutput, ThemeChipStyle};
pub use page::{AppearancePage, AppearancePageOutput, AppearanceWords};
