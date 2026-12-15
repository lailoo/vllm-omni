# Vidu S3 on Ascend A3

Generated outputs and validation data for [vLLM-Omni #12292](https://github.com/vllm-project/vllm-omni/pull/12292), tested on [da6f0d936](https://github.com/lailoo/vllm-omni/commit/da6f0d936879541a3f5aafbac8c6b888f566aea7). This product is based on Vidu S3.

## Generated videos

All MP4s below are model-generated examples. Each is the first measured request after warmup. The contact sheets show samples at matching playback times. The top row in the Editing sheet comes from the official source video.

**Avatar** · [Mini](avatar-mini.mp4) · [Mini control](avatar-mini-control.mp4) · [Pro](avatar-pro.mp4)

![Generated Avatar comparison](avatar-comparison.jpg)

**Editing** · [Mini, one NPU](editing-mini.mp4) · [Mini, four NPUs](editing-mini-4.mp4) · [Pro](editing-pro.mp4)

![Editing source and generated outputs](editing-comparison.jpg)

## Reproduction

Use the [Ascend recipe](https://github.com/lailoo/vllm-omni/blob/da6f0d936879541a3f5aafbac8c6b888f566aea7/recipes/GensPI/Vidu-S3-Ascend.md#offline-inference-on-910c) with its prompts, the [official inputs](https://github.com/shengshu-ai/Vidu-S3/tree/c03189aacaf4aed85d3cb26ef35ddae150c3086f/assets) and quantized GensPI/Vidu-S3 weights. The [file digests](weight-digests.json) include inputs, weights and configuration. The local text encoder and video VAE were reused from cache. Use the same local components for both tasks.

- Each physical card exposed two 64 GiB logical NPUs (`Ascend910_9382`). Counts below refer to logical NPUs. The driver was 26.1.1, the image was `v0.35.0rc1-a3`, with vLLM `0.35.0+empty`, PyTorch `2.13.0+cpu` and torch_npu `2.13.0.post1`.
- Mini used Ulysses degree equal to the number of logical NPUs, with T5Gemma on CPU. Pro used tensor parallelism across four NPUs. Eager mode, seed 42, no optional G16 cache. Use preset 384 for 25 frames and 512 for 241 frames.
- Run the recipe example with one engine per configuration, four serial calls using the same inputs, and a fresh sampling-params object for each request. Use the recipe timing loop with the matching task and media. Time only `Omni.generate()`. Discard request zero from the mean. Mini can reuse conditioning. These timings do not estimate throughput under concurrent load.
- The full set has 36 PR renders, 16 Mini controls and four Pro controls with the DAC workaround. All 56 decoded with no black frames (mean luma YAVG at most 18) and showed motion. All Avatar audio tracks decoded and were non-silent. Editing has no audio track. An additional four failed upstream Pro renders are recorded separately below.
- The host was shared. Parallel jobs used disjoint devices. The last Pro control overlapped other work on different devices. Peak allocation is the maximum PyTorch allocation across workers. HBM is the highest sampled device total, including runtime overhead, and can miss short peaks.

## Final revision

| Variant | NPUs | Frames | First (s) | Mean (s) | SD (s) | Allocated (GiB) | HBM (GiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| avatar-mini | 1 | 25 | 28.00 | 18.03 | 0.24 | 17.93 | 21.50 |
| avatar-mini | 1 | 241 | 112.91 | 92.74 | 1.24 | 25.75 | 31.42 |
| avatar-mini | 2 | 241 | 84.17 | 57.40 | 0.36 | 20.94 | 26.74 |
| avatar-mini | 4 | 241 | 72.01 | 43.66 | 0.21 | 18.57 | 23.35 |
| avatar-pro | 4 | 25 | 125.71 | 84.02 | 1.74 | 23.87 | 28.78 |
| avatar-pro | 4 | 241 | 931.98 | 860.16 | 1.39 | 26.05 | 31.64 |
| editing-mini | 1 | 25 | 204.87 | 119.65 | 3.23 | 13.25 | 17.64 |
| editing-mini | 4 | 25 | 124.32 | 44.61 | 0.56 | 11.57 | 16.36 |
| editing-pro | 4 | 25 | 164.81 | 120.67 | 4.29 | 24.43 | 29.12 |

The twelve Editing renders match their corresponding earlier upstream controls byte for byte for this input. The reference character and beach appeared, with a difference in blink timing for Pro. The [underlying results](performance.json) give the run times, hashes and individual comparisons.

## Avatar controls

| Model | NPUs | Frames | Control (s) | PR (s) | Ratio | SSIM | PSNR (dB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mini | 1 | 25 | 95.28 | 18.03 | 5.28x | 0.978842 | 41.00 |
| Mini | 1 | 241 | 1458.37 | 92.74 | 15.73x | 0.962590 | 37.12 |
| Mini | 2 | 241 | 658.01 | 57.40 | 11.46x | 0.949304 | 35.23 |
| Mini | 4 | 241 | 354.70 | 43.66 | 8.12x | 0.959394 | 36.61 |
| Pro | 4 | 241 | 854.92 | 860.16 | 0.99x | 1.000000 | identical |

Ratio is mean control time divided by mean PR time. Mini changes the complete acceleration path including runtime settings and MP4 encoding, retaining the CPU audio fix in both cases. SSIM and PSNR compare the decoded clips, with matching decoded PCM. They do not establish lip sync or perceptual quality.

Unmodified upstream at `244b5fb75ecf2c75db1dc6ae05de8c4b7589a89c` produced 240 black frames out of 241 in each of four Pro runs. Their timings are excluded. For the valid Pro comparison, use that revision and wrap only the CPU DAC call in `torch.backends.mkldnn.flags(enabled=False)` in each worker. The Pro videos match byte for byte. The timing difference does not demonstrate a Pro speedup.

## Official components

[Official engine revision](https://github.com/shengshu-ai/Vidu-S3/tree/c03189aacaf4aed85d3cb26ef35ddae150c3086f/engine) against vLLM-Omni on the same A3 host, with identical input tensors per pair. Compare CPU FP32 DAC, NPU BF16 Wav2Vec2, CPU BF16 T5Gemma on each prompt separately, and NPU Wan 2.2 video encoding on both the portrait and 25-frame source. Wan outputs are BF16 in the reference and FP32 in the PR. The comparisons use flattened FP64 values. Audio uses one second of the example resampled to 48 kHz with the PR input loader. Silent input uses 8000 samples.

| Component and input | Device | Cosine | Mean absolute error | Max absolute error |
| --- | --- | ---: | ---: | ---: |
| dac native silence | cpu | 1.000000 | 0.000000 | 0.000000 |
| dac native speech | cpu | 1.000000 | 0.000000 | 0.000000 |
| t5 avatar | cpu | 0.999809 | 0.034026 | 0.750000 |
| t5 editing | cpu | 0.999308 | 0.058421 | 5.750000 |
| wan editing | npu:0 | 0.999988 | 0.002716 | 0.046875 |
| wan portrait | npu:0 | 0.999983 | 0.002144 | 0.023438 |
| wav2vec | npu:0 | 1.000000 | 0.000000 | 0.000000 |

The [tensor results](components.json) include both repetitions, the input hashes and both DAC backends. The native DAC reference disables oneDNN. With oneDNN enabled, the official CPU encoder on this host produced 192 non-finite values on silence and large finite outliers on speech. The PR results were repeatable. These are component checks. The four-GPU CUDA engine was not run end to end. No full model accuracy threshold is implied.

## Real CPU DAC on silence

With the PR installed, use the official Vidu S3 source tree on PYTHONPATH and the actual audio weights. Run the [standalone check](silence.py) with an A3 device visible.

```bash
OMP_NUM_THREADS=4 PYTHONPATH="/path/to/Vidu-S3:$PYTHONPATH" DAC_PATH=/path/to/weights/audio_vae python silence.py
```

The [recorded values](silence.json) cover a zero FP32 tensor of shape (1, 2, 8000). The hook records `encoder.block.1.block.2.block.1` relative to the DAC encoder. The patched activation peak was 1.237621, with 0 non-finite values out of 1,024,000. The final peak was 5.135407, with 0 non-finite values out of 512. Both tensors matched the official native CPU reference exactly. Across three successful calls the oneDNN flag before, during and after encoding was true/false/true, false/false/false, then true/false/true. With oneDNN enabled in the official control the activation peak was 3.04e25 in this process. Its final output contained 192 non-finite values. Peak magnitudes on the faulty path varied across processes.

OpenAI Codex assisted with the hardware runs, analysis, figures and documentation.
