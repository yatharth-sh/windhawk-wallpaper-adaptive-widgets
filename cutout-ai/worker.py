"""Local BiRefNet worker. Only --setup accesses the network."""
import hashlib
import logging
import os
from pathlib import Path
import sys
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "birefnet-general.onnx"
URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx"
SHA256 = "58f621f00f5d756097615970a88a791584600dcf7c45b18a0a6267535a1ebd3c"


def checksum(path, algorithm):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def setup(allow_download=True):
    if not MODEL.is_file() or checksum(MODEL, "sha256") != SHA256:
        if not allow_download:
            raise ValueError("Model changed after verification. Rerun setup.cmd.")
        print("Downloading BiRefNet General...")
        with tempfile.NamedTemporaryFile(dir=MODEL.parent, suffix=".part", delete=False) as stream:
            part = Path(stream.name)
        try:
            with urllib.request.urlopen(URL, timeout=120) as response, part.open("wb") as out:
                received = 0
                report_at = 0
                while block := response.read(1024 * 1024):
                    out.write(block)
                    received += len(block)
                    if received >= report_at:
                        print(f"Downloaded {received / 1e6:.0f} MB", flush=True)
                        report_at = received + 64 * 1024 * 1024
            if checksum(part, "sha256") != SHA256:
                raise ValueError("Incomplete or unexpected model download")
            part.replace(MODEL)
        finally:
            part.unlink(missing_ok=True)
    print("Model verified. Running CUDA inference on 0060.jpg...", flush=True)
    from PIL import Image
    sample = Path(sys.argv[2])
    digest = checksum(sample, "sha256")
    with tempfile.TemporaryDirectory() as folder:
        generate(sample, Path(folder), digest, "1440")
        with Image.open(Path(folder) / (digest + ".png")) as output:
            if output.size != (2560, 1440) or output.getchannel("A").getextrema() != (0, 255):
                raise ValueError("Unexpected sample dimensions or transparency")
    print("BiRefNet CUDA test passed on 0060.jpg (2560 x 1440 transparent PNG)")


# cuDNN opens additional engines during inference, after ORT's initial preload.
# Keep their search directories registered for the lifetime of this worker.
_dll_dirs = []


def configure_cuda():
    if os.name != "nt" or _dll_dirs:
        return
    nvidia = Path(sys.prefix) / "Lib/site-packages/nvidia"
    bins = [str(path) for path in sorted(nvidia.glob("*/bin")) if path.is_dir()]
    if bins:
        _dll_dirs.extend(os.add_dll_directory(path) for path in bins)
        os.environ["PATH"] = os.pathsep.join([*bins, os.environ.get("PATH", "")])


def load_model():
    configure_cuda()
    import onnxruntime as ort
    ort.preload_dlls(directory="")
    session = ort.InferenceSession(str(MODEL), providers=["CUDAExecutionProvider"])
    if "CUDAExecutionProvider" not in session.get_providers():
        raise RuntimeError("CUDA unavailable. Run setup.cmd and check the NVIDIA driver.")
    session.disable_fallback()
    return session


def predict(session, image):
    import numpy as np
    from PIL import Image
    # BiRefNet General export from rembg, with ImageNet channel normalization.
    pixels = np.asarray(image.resize((1024, 1024), Image.Resampling.LANCZOS), dtype=np.float32)
    pixels /= max(1.0, float(pixels.max()))
    pixels -= (0.485, 0.456, 0.406)
    pixels /= (0.229, 0.224, 0.225)
    tensor = np.ascontiguousarray(pixels.transpose(2, 0, 1)[None])
    logits = session.run(None, {session.get_inputs()[0].name: tensor})[0][0, 0]
    mask = 1 / (1 + np.exp(-np.clip(logits.astype(np.float32), -60, 60)))
    span = float(np.ptp(mask))
    if not np.isfinite(span) or span < 1e-6:
        raise ValueError("No usable subject mask")
    return Image.fromarray(np.rint((mask - mask.min()) / span * 255).astype("uint8"))


def generate(source, folder, digest, limit):
    from PIL import Image, ImageOps
    if len(digest) != 64 or checksum(source, "sha256") != digest:
        raise ValueError("Wallpaper changed before processing")
    target = folder / (digest + ".png")
    if target.exists():
        return
    folder.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as raw:
        image = ImageOps.exif_transpose(raw).convert("RGB")
    if limit != "original":
        bounds = {"1080": (1920, 1080), "1440": (2560, 1440)}[limit]
        if image.height > image.width:
            bounds = bounds[::-1]
        image.thumbnail(bounds, Image.Resampling.LANCZOS)
    mask = predict(load_model(), image).resize(image.size, Image.Resampling.LANCZOS)
    if mask.getextrema() != (0, 255):
        # Resampling small images can remove the extreme values.
        mask = ImageOps.autocontrast(mask)
        if mask.getextrema() != (0, 255):
            raise ValueError("Empty output mask")
    image.putalpha(mask)
    with tempfile.NamedTemporaryFile(dir=folder, suffix=".tmp", delete=False) as stream:
        temporary = Path(stream.name)
    try:
        image.save(temporary, format="PNG")
        if checksum(source, "sha256") != digest:
            raise ValueError("Wallpaper changed during generation")
        temporary.rename(target)  # Windows rename refuses to overwrite a competing file.
        logging.info("Saved %s at %s", target, image.size)
    finally:
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    logging.basicConfig(filename=ROOT / "worker.log", level=logging.INFO,
                        format="%(asctime)s %(message)s")
    try:
        if len(sys.argv) == 3 and sys.argv[1] in ("--setup", "--test-local"):
            setup(allow_download=sys.argv[1] == "--setup")
        else:
            source, folder, digest, limit = sys.argv[1:]
            generate(Path(source), Path(folder), digest, limit)
    except Exception:
        logging.exception("Cutout worker failed")
        raise
