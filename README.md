# Vidu S3 Avatar Mini smoke on Ascend 9382

An offline Avatar Mini request with real model weights completed successfully at `a0ef498a3fbc942643061bfce27d1112dde0ae9e`. The run used one `Ascend910_9382` device, physical ID `8` (`npu:0` in the container). The container exited with code `0`. [PR #12292](https://github.com/vllm-project/vllm-omni/pull/12292) | [Tested commit](https://github.com/vllm-project/vllm-omni/pull/12292/commits/a0ef498a3fbc942643061bfce27d1112dde0ae9e)

The run used a single device (`ulysses_degree=1`), CPU text encoding, seed `42`, and the `384` backbone resolution preset. The FP32 DAC weights loaded on CPU and all three DAC encoder calls used CPU tensors. oneDNN was enabled before each encode, disabled during the encoder forward pass, and restored to enabled when the encode returned. [DAC observations](dac-observations.jsonl)

The resulting MP4 passed full video and audio decoding. It contains 25 H.264 frames at 24 fps (576 x 1024) and a non-silent 48 kHz AAC track. The frame check found no black frames. [25-frame MP4](avatar-mini-a0ef498.mp4) | [Decode verification](clip-check.json)
