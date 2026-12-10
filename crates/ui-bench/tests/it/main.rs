// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! The integration binary of lantern-ui-bench. It installs the counting allocator, so its tests can measure what the
//! library allocates.

use lantern_ui_bench::CountingAlloc;

#[global_allocator]
static ALLOCATOR: CountingAlloc = CountingAlloc;

mod default_fonts;
