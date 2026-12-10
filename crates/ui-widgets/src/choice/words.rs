// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Built-in words of the choice family.

lantern_ui::words! {
    /// The words of the rating's stars.
    pub struct ChoiceWords {
        unrated: "choice.ratingUnrated" = "Unrated";
        swatch_mixed: "choice.swatchMixed" = "Mixed";
        swatch_none: "choice.swatchNone" = "None";
        swatch_empty: "choice.swatchEmpty" = "Empty";
        swatch_split: template "choice.swatchSplit" = "{before} / {after}";
        stars: count "choice.ratingStars" = "{n} star" | "{n} stars";
    }
}
