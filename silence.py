"""Run from a patched vLLM-Omni environment with the official engine on PYTHONPATH."""
import json
import os
from pathlib import Path

import torch
import torch_npu
from engine.audio_vae.dac import DacAudioVAE as Official
from vllm_omni.diffusion.models.vidu_s3.conditioning import DacAudioVAE

path = os.environ.get("DAC_PATH", "audio_vae")
out = Path(os.environ.get("DAC_OUT", "silence.json"))
ref = Official(path, device="cpu")
patched = DacAudioVAE(path, device="cpu")
x = torch.zeros(1, 2, 8000, dtype=torch.float32)
record = dict(device=torch_npu.npu.get_device_name(0), threads=torch.get_num_threads(),
              module="encoder.block.1.block.2.block.1", shape=list(x.shape), runs=[])
assert record["device"] == "Ascend910_9382"


def stats(t):
    finite = t.isfinite()
    return dict(total=t.numel(), nonfinite=int((~finite).sum()),
                max_abs=float(t.abs().max()) if finite.all() else None,
                finite_max_abs=float(t[finite].abs().max()) if finite.any() else None)


@torch.inference_mode()
def run(model, title, enabled):
    captured = []
    states = []

    def hook(mod, args, value):
        states.append(torch.backends.mkldnn.enabled)
        captured.append(value.detach().clone())

    with torch.backends.mkldnn.flags(enabled=enabled):
        handle = model.encoder.get_submodule(record["module"]).register_forward_hook(hook)
        try:
            before = torch.backends.mkldnn.enabled
            y = model.encode(x)
            after = torch.backends.mkldnn.enabled
        finally:
            handle.remove()
        assert before == after == enabled and len(captured)==1
        record["runs"].append(dict(name=title, before=before, during=states[0], after=after,
                                   conv=stats(captured[0]), output=stats(y)))
    return captured[0], y


reference = run(ref, "official_native", False)
for flag in (True, False, True):
    result = run(patched, "patched", flag)
    assert record["runs"][-1]["during"] is False
    for key,a,b in zip(("conv","output"),reference,result):
        record["runs"][-1][key]["max_abs_diff"] = float((a-b).abs().max())
        assert torch.equal(a,b)
run(ref, "official_default", True)
out.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
print(json.dumps(record))
