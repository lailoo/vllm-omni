# Vidu S3 Ascend A3 post-cleanup smoke evidence

These are the short offline runs reported in [PR #12292](https://github.com/vllm-project/vllm-omni/pull/12292). They ran on Ascend910_9382 at local revision `0cc30f76b6b45c6f0fa33d0a2837ae7e3389cc8b`. The [source checksums](source.sha256) match the 11 changed files at that revision. The published [40833600](https://github.com/lailoo/vllm-omni/commit/40833600) has identical runtime and test files. Its only change is in the recipe.

| Case | Logical NPUs | Decoded frames | Black intervals | Audio | Receipts |
| --- | ---: | ---: | ---: | --- | --- |
| avatar-pro | 4 | 25 | 0 | AAC 48 kHz | [Dispatch](avatar-pro.dispatch.log) · [Decode](avatar-pro.decode.json) |
| editing-mini | 1 | 25 | 0 | None | [Dispatch](editing-mini.dispatch.log) · [Decode](editing-mini.decode.json) |
| editing-pro | 4 | 25 | 0 | None | [Dispatch](editing-pro.dispatch.log) · [Decode](editing-pro.decode.json) |

Each dispatch trace includes native G64 and G128 calls to `npu_weight_quant_batchmatmul`. The Pro runs use a W4A8 backbone and native INT8 in the refiner. The traces also record which attention implementations ran. Avatar Pro includes CPU DAC state checks.

The stored outputs matched their recorded SHA-256 digests and were decoded again with FFmpeg `-xerror`. The black-frame check used `blackdetect=d=0.04:pix_th=0.02`. These receipts document dispatch and decoding for the tested revision.
