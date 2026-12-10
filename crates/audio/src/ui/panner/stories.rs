// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Story of the surround panner.

use super::SurroundPanner;
use lantern_behavior::Mixed;
use lantern_ui::testing::{Drive, Grip, StoryData, StoryOutput, story};
use lantern_ui::value_drag::PointPicker;
use egui::Ui;

#[story(SurroundPanner<'static>, covers = [], drive = Drive::DragChild(Grip::new(PointPicker::WELL)))]
fn surround_panner(ui: &mut Ui, data: &mut StoryData) -> StoryOutput {
    let (values, at) = data.value_at("values", (Mixed::each([0.0, 100.0]), 100.0, -96.0));
    SurroundPanner::new("Surround", at.bind(&mut values.0)).center(at.bind(&mut values.1)).lfe(at.bind(&mut values.2)).show(ui).point.into()
}
