// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Embedded PCM essence in and out of WAVE and AIFF wrappers (lantern-audio does the containers).

/// PCM (little-endian, 8-bit unsigned), channels, sample rate and bits of a WAVE file.
pub(crate) fn parse_wav(b: &[u8]) -> Option<(Vec<u8>, u16, u32, u16)> {
    lantern_audio::wav_pcm(b).map(|p| (p.data, p.channels, p.sample_rate, p.bits))
}
