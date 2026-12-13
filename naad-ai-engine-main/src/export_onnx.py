import os
import torch
from src.train_multimodal import NAADMultimodalEngine

MODEL_PATH = "api/naad_cognitive_model.onnx"


def export_model():
    print("Loading NAAD model...")

    model = NAADMultimodalEngine()
    model.eval()
    model.cpu()

    dummy_input_ids = torch.ones((1, 128), dtype=torch.long)
    dummy_attention_mask = torch.ones((1, 128), dtype=torch.long)
    dummy_audio_feats = torch.randn((1, 32), dtype=torch.float32)

    os.makedirs("api", exist_ok=True)

    print("Exporting ONNX model...")

    torch.onnx.export(
        model,
        (
            dummy_input_ids,
            dummy_attention_mask,
            dummy_audio_feats
        ),
        MODEL_PATH,
        export_params=True,
        opset_version=14,
        do_constant_folding=True,
        input_names=[
            "input_ids",
            "attention_mask",
            "audio_feats"
        ],
        output_names=[
            "logits",
            "risk_score"
        ],
        dynamic_axes={
            "input_ids": {0: "batch_size"},
            "attention_mask": {0: "batch_size"},
            "audio_feats": {0: "batch_size"},
            "logits": {0: "batch_size"},
            "risk_score": {0: "batch_size"}
        }
    )

    print()
    print("====================================")
    print("✅ ONNX EXPORT COMPLETE")
    print(f"Model: {MODEL_PATH}")
    print("====================================")


if __name__ == "__main__":
    export_model()