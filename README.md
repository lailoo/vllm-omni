# MiniMax-H3 audio VAE validation for PR #12612

The native MPS validation ran on the original PR head `cfa60fdbbfe56f1c91e0c7f289277b385ae0e92f`. It used the MiniMax-H3 FL2VA checkpoint at ModelScope revision `824573e7e59eb2f7c69efe82081c5092a19400b0`, Torch `2.16.0.dev20261130`, and Transformers `5.25.1`, with MPS CPU fallback disabled.

- `candidate.wav` came from the original checkpoint using the PR loader.
- `reference.wav` came from the same weights using a separate source view with the two DAC decorators removed. Both float32 WAV files contain 29,600 samples per channel at 32 kHz, and their bytes are identical.
- `h3-latents.safetensors` is the original staged-run file. Decode consumed its float32 `audio` tensor of shape `[2, 32, 37]`. The input is from a synthetic kite video request.
- `mps-audio.log` captures the original run, and `regression.log` records the original 466-test run. Machine paths in these copies are shortened.
- `review-loader-smoke.log` records the follow-up isolated loader run with Torch `2.10.0` and Transformers `5.14.1`. It exercised the repository loader definitions using Transformers dynamic loading and real safetensors. The encoder-only case reproduced the missing `torch.jit.script` error on upstream `e345bb2b435c6e1a974dbcb9cbc636009bf69d3c`, and all three cases passed on the follow-up. The isolated run did not import the complete vLLM-Omni runtime.

Verify the original artifacts with `shasum -a 256 -c SHA256SUMS` and `cmp candidate.wav reference.wav`.
