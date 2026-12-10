// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Stories of `LayersOptionsDialog`.

use super::{LayersOptions, LayersOptionsDialog};
use lantern_ui::contract::ShowContainer as _;
use lantern_ui::dialog::{DialogStack, StackDialog as _};
use lantern_ui::layout_components::Stack;
use lantern_ui::testing::{Drive, StoryData, StoryOutput, story};
use egui::Ui;

#[story(LayersOptionsDialog, covers = [Open], drive = Drive::Never)]
fn open(ui: &mut Ui, data: &mut StoryData) -> StoryOutput {
    let options = data.value("options", LayersOptions::default());
    let mut dialog = LayersOptionsDialog::new(options.clone());
    let shown = Stack::new().show(ui, |ui, _| {
        let _ = dialog.show(ui, &DialogStack::default());
    });
    *options = dialog.options;
    shown.output.into()
}
