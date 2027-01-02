"""Write a reader as the model directory satz loads: model.onnx with 8-bit weights and tokenizer.json."""

from __future__ import annotations

import argparse
import shutil
import tempfile
from pathlib import Path

import onnx
import torch
from onnxruntime.quantization import QuantType, quantize_dynamic

from reader import Reader

KEPT_PRECISE = ("mlp/Wo", "/hidden/", "/score/")
"""The layers whose rounding costs the most agreement with full precision."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("encoder", type=Path)
    parser.add_argument("weights", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    shutil.copy(args.encoder / "tokenizer.json", args.out / "tokenizer.json")
    reader = Reader(args.encoder, args.weights).eval()
    ids = torch.randint(5, 5000, (1, 64))
    axes = {name: {0: "batch", 1: "tokens"} for name in ("input_ids", "attention_mask", "scores")}
    with tempfile.TemporaryDirectory() as scratch:
        precise = Path(scratch) / "model.onnx"
        torch.onnx.export(
            reader,
            (ids, torch.ones_like(ids)),
            precise,
            input_names=["input_ids", "attention_mask"],
            output_names=["scores"],
            dynamic_axes=axes,
            opset_version=18,
            dynamo=False,
        )
        products = [node.name for node in onnx.load(precise).graph.node if node.op_type == "MatMul"]
        quantize_dynamic(
            precise,
            args.out / "model.onnx",
            weight_type=QuantType.QInt8,
            per_channel=True,
            op_types_to_quantize=["MatMul", "Gather"],
            nodes_to_exclude=[name for name in products if any(part in name for part in KEPT_PRECISE)],
        )
    print(f"{(args.out / 'model.onnx').stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
