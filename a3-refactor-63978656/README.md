# PR #12292 A3 validation

Tested commit `639786568bbf841b378cb82e340a293a517b5406` on one `Ascend910_9382` with vLLM 0.36.0.

- [Regression summary](regression.txt) for the Vidu S3 pipeline and kernel suites. 392 passed and 65 were deselected.
- [Avatar Mini smoke clip](avatar-mini.mp4), [operator trace](dispatch.log), and [stream metadata](media.json). The offline 25-frame run hit native G64 and G128 INT8 and restored oneDNN after all three CPU DAC encodes.
- [Decode receipt](decode.txt). FFmpeg decoded the full file with zero reported black intervals. Video is H.264 at 24 fps and audio is AAC at 48 kHz.

Other A3 SKU names were exercised with mocks. The hardware runs above used 9382.
