# PR #12292 A3 fallback validation

Hardware: one physical-host Ascend910_9382 logical NPU, vLLM 0.36.0.

- [Regression](regression.txt) on PR commit `684f6787f2cabc29555c76f7340eeee3afa9833c`.
- [Dispatch and DAC trace](dispatch.log) for two offline 25-frame Avatar Mini runs.
- [Native G64/G128 INT8 MP4](avatar-mini.mp4)
- [Groupwise INT8 fallback (simulated 9391 name on 9382) MP4](avatar-mini-control.mp4)
- [Media and decode receipts](decode.txt). Both clips decoded fully with no detected black intervals.

Both runs used FlashAttention, CPU DAC, seed 42, and the same source inputs.
The fallback run simulated the 9391 name at the INT8 dispatcher only and ran the real groupwise kernel on 9382.
The native run started before a one-line test-only addition. Runtime source was identical to the PR commit throughout both runs.
