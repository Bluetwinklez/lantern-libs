// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! An app that drives its own frames hosts the runtime through the `embed` hooks alone.

use lantern_behavior::Intent;
use lantern_ui::contract::{Bind, Props as _, Role, ShowContainer as _};
use lantern_ui::dialog::Dialog;
use lantern_ui::fonts::{I18nScripts, UiFonts};
use lantern_ui::runtime::commands::{AppCatalog, Binding, CommandDef, CommandInput, FirePhase, Scope};
use lantern_ui::runtime::env::RootEnv;
use lantern_ui::runtime::frame::FrameInput;
use lantern_ui::runtime::keys;
use lantern_ui::sections::{DialogRole, FooterButton};
use lantern_ui::shell::DocumentWindow;
use lantern_ui::shell::embed::{self, CloseDecision};
use lantern_ui::testing::focus::key_release;
use lantern_ui::testing::input::key_press;
use lantern_ui::testing::{Frames, install_spec, trial};
use lantern_ui_test_kit::windows::Windows;
use egui::{Event, Key, Modifiers};

/// The app's own state: its dialog's open state and the Escapes it read at window level.
#[derive(Default)]
struct App {
    open: bool,
    window_escapes: u32,
}

/// One frame as an eframe app with its own `App` runs it: `raw_input_hook`, then `logic` and `ui` in the pass.
fn frame(frames: &mut Frames, app: &mut App, events: Vec<Event>) {
    embed::before_input(&frames.ctx, |_| FrameInput::new(RootEnv::default()));
    frames.frame_without_input(events, |ui| {
        embed::logic(ui.ctx(), || CloseDecision::Close);
        Dialog::new("Settings").opened(Bind::bound(&mut app.open)).buttons([FooterButton::new("Done", DialogRole::Accept)]).show(ui, |_, _| {});
        // Last in the UI: what no component took.
        keys::with_window_intents(ui.ctx(), false, |window| {
            let took = window.take(Intent::Cancel);
            app.window_escapes += u32::from(took);
            took
        });
    });
}

fn idle(frames: &mut Frames, app: &mut App, n: usize) {
    for _ in 0..n {
        frame(frames, app, Vec::new());
    }
}

/// An Escape press and release, then frames until the window rests (a closing dialog's fade has ended).
fn escape(frames: &mut Frames, app: &mut App) {
    frame(frames, app, vec![key_press(Key::Escape, Modifiers::NONE)]);
    frame(frames, app, vec![key_release(Key::Escape, Modifiers::NONE)]);
    for _ in 0..60 {
        frame(frames, app, Vec::new());
        if frames.repaint_delay().is_none() {
            break;
        }
    }
}

/// The app opens a framework dialog and Escape closes it; the next Escape, which no component takes, reaches the
/// app's window-level read, which the dialog's Escape never did.
#[trial]
fn an_app_with_its_own_frame_loop_hosts_a_dialog_and_reads_the_escape_no_component_took() {
    let mut frames = Frames::uninstalled();
    embed::install(&frames.ctx, install_spec(), &UiFonts::new(&I18nScripts)).expect("a fresh context takes the runtime");
    let mut app = App::default();
    idle(&mut frames, &mut app, 2);
    app.open = true;
    idle(&mut frames, &mut app, 3);
    assert!(!frames.tree().with_role(Role::DIALOG).is_empty(), "the dialog shows");
    escape(&mut frames, &mut app);
    assert!(!app.open, "Escape closes the dialog");
    assert_eq!(app.window_escapes, 0, "the dialog took its Escape");
    escape(&mut frames, &mut app);
    assert_eq!(app.window_escapes, 1, "the app reads the Escape no component took");
}

/// A `FrameInput` installed via `embed::before_input` survives `Windows::frame` and reaches a child viewport pass.
#[trial]
fn before_input_survives_windows_frame_and_reaches_child_viewport() {
    const CLOSE: &str = "trialEmbed.close";
    let catalog = AppCatalog::new(
        vec![CommandDef::new(CLOSE, "Close", Scope::app()).with_default(Binding::parse("Cmd+W").expect("the trial's chord parses"))],
        1,
    )
    .expect("the trial's catalog is valid");
    let windows = Windows::new();
    let frame_input = || FrameInput::new(RootEnv::default()).commands(CommandInput::new().catalog(catalog.clone()));
    let show = |root: Vec<Event>, child: Vec<Event>| {
        windows.frame(root, child, |ui| {
            embed::logic(ui.ctx(), || CloseDecision::Close);
            DocumentWindow::new("Document").id_salt("doc").show(ui, |_, _| {});
        });
    };

    embed::before_input(&windows.ctx, |_| frame_input());
    show(vec![], vec![]);

    embed::before_input(&windows.ctx, |_| frame_input());
    show(vec![], vec![key_press(Key::W, Modifiers::COMMAND)]);

    let mut fired = Vec::new();
    embed::before_input(&windows.ctx, |out| {
        fired = out.fired;
        frame_input()
    });
    show(vec![], vec![key_release(Key::W, Modifiers::COMMAND)]);

    assert!(
        fired.iter().any(|item| item.command.id == CLOSE && item.phase == FirePhase::Press),
        "the shortcut installed by embed::before_input must survive Windows::frame and fire in the child viewport; got {fired:?}",
    );
}
