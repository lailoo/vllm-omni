# Avatar Mini INT8 comparison on Ascend A3

Additional offline validation for [vLLM-Omni PR #12292](https://github.com/vllm-project/vllm-omni/pull/12292) at commit `4083360048ae10c580683e6d5fb1335e2e9e260f`.

Both groups ran on the same logical `Ascend910_9382` NPU with FlashAttention, CPU DAC, the same checkpoint and inputs, and seed 42. The only setting changed was 9382 native INT8 weight preparation. Each group ran two 25-frame Avatar Mini requests.

| Path | Observed INT8 implementation | First clip | Repeat clip |
| --- | --- | --- | --- |
| Groupwise INT8 | `groupwise_int8_linear` | [MP4](avatar-mini-groupwise-1.mp4) | [MP4](avatar-mini-groupwise-2.mp4) |
| Native INT8 | `npu_weight_quant_batchmatmul`, G64 and G128 | [MP4](avatar-mini-native-1.mp4) | [MP4](avatar-mini-native-2.mp4) |

All four clips decoded fully as 25 H.264 frames at 24 fps, with 48 kHz AAC and no detected black intervals. The dispatch excerpts record FlashAttention and CPU DAC behavior in both groups. The Mini tensor comparison uses sampled outputs from the first request. Refiner differences include the effect of upstream Backbone output differences.

- [Groupwise dispatch excerpt](groupwise-dispatch.log)
- [Native dispatch excerpt](native-dispatch.log)
- [Decode and black-frame checks](video-verification.log)
- [Sampled tensor comparison](tensor-comparison.json)
- [MP4 SHA-256 checksums](SHA256SUMS)
