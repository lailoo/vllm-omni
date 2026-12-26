# PR #12292 A3 validation at ecf7d027

Tested vLLM-Omni commit `ecf7d027b6bc1cb2cbdd6427931263055ad81889` (source tree `20bc2012d051b552e97281ba412dc50771c28fc4`) on one `Ascend910_9382` with the repository-pinned vLLM 0.36.0.

- [Loader test results](loader-tests.log). Four constructor-capture cases passed and pytest exited 0. The cases cover Mini and Pro in offline and AR step modes.
- [Avatar Mini dispatch](avatar-mini-dispatch.log). Offline, 25 frames, seed 42, CPU DAC. Both G64 and G128 called native `npu_weight_quant_batchmatmul`. All three CPU DAC encodes restored the incoming oneDNN state.
- [Media probe](avatar-mini-media.json) and [decode receipt](avatar-mini-decode.txt). All 25 H.264 frames decoded at 24 fps, AAC was 48 kHz, and no black intervals were detected.
- [Runtime versions](environment.txt). The base image was `quay.nju.edu.cn/atlas-ci/vllm-ascend:v0.36.0rc0-a3` at digest `sha256:a5caff31ea1d679dbd6bdd9f314b05506dec43c2b7340dd4f79f6e720c9cfc38`. The PR's install script pinned core vLLM to `770a0d5eab903ce8c34f7fd24334cb190dabae94`.

This run verifies the four loader cases and one short Avatar Mini inference on this commit.
