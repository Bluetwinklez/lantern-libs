// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
use lantern_gpu::{GpuContext, GpuFault, GpuJob, GpuJobOutcome, GpuProvider};

/// No-op dispatch for wiring tests; shared readback/composite providers live in sibling modules.
pub struct NoopProvider;

impl GpuProvider for NoopProvider {
    fn id(&self) -> &'static str {
        "lantern.noop"
    }

    fn run(&self, _ctx: &mut dyn GpuContext, job: &GpuJob) -> Result<GpuJobOutcome, GpuFault> {
        Ok(GpuJobOutcome { outputs: job.outputs.clone(), data: None })
    }
}
