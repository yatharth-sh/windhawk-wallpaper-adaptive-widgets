"""Install the optional Windows helper without modifying global Python."""
import argparse
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import venv

HERE = Path(__file__).resolve().parent
SAMPLE = HERE.parent / "wallpaper/0060.jpg"
REQUIREMENTS = ("onnxruntime-gpu[cuda,cudnn]==1.23.2", "nvidia-cublas-cu12>=12,<13",
                "numpy>=2,<3", "Pillow>=11")
PROBE = """
import numpy, PIL, onnxruntime as ort
from importlib.metadata import version
if (ort.__version__ != '1.23.2' or numpy.__version__.split('.')[0] != '2'
        or int(PIL.__version__.split('.')[0]) < 11
        or not version('nvidia-cublas-cu12').startswith('12.')
        or 'CUDAExecutionProvider' not in ort.get_available_providers()):
    raise SystemExit('Incompatible helper packages')
ort.preload_dlls(directory='')
print('ONNX Runtime', ort.__version__, 'with CUDA provider')
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--check", action="store_true", help="Inspect packages without installing")
    modes.add_argument("--install", action="store_true", help="Install and test on the GPU")
    args = parser.parse_args()
    if os.name != "nt" or not (3, 11) <= sys.version_info[:2] <= (3, 13) or struct.calcsize("P") != 8:
        parser.error("Use 64-bit Python 3.11 to 3.13 on Windows (3.13 recommended).")
    root = Path(os.environ["LOCALAPPDATA"]) / "FastWallpaperSwitcher"
    env = root / ".venv"
    python = env / "Scripts/python.exe"
    print("Helper folder:", root, flush=True)
    if args.install and not SAMPLE.is_file():
        parser.error("Keep cutout-ai beside wallpaper/0060.jpg in the extracted repository.")
    if not env.exists():
        if args.check:
            parser.error("No helper environment installed.")
        venv.EnvBuilder(with_pip=True).create(env)
    if not all(path.is_file() for path in (python, python.with_name("pythonw.exe"), env / "pyvenv.cfg")):
        parser.error("Incomplete helper environment. Move it aside before retrying.")

    def run(*command, required=True):
        return subprocess.run([python, "-I", "-B", *command], check=required).returncode

    run("-c", "import sys; from pathlib import Path; "
        "sys.exit(Path(sys.prefix).resolve() != Path(sys.argv[1]).resolve())", env)
    if args.check:
        run("-m", "pip", "check")
        run("-c", PROBE)
        return
    if not (env / "Lib/site-packages/onnxruntime").is_dir() or run("-c", PROBE, required=False):
        run("-m", "pip", "--isolated", "install", "--disable-pip-version-check",
            "--only-binary=:all:", "--no-cache-dir", *REQUIREMENTS)
        run("-c", PROBE)
    run("-m", "pip", "check")
    with tempfile.NamedTemporaryFile(dir=root, suffix=".py", delete=False) as stream:
        staged = Path(stream.name)
    try:
        staged.write_bytes((HERE / "worker.py").read_bytes())
        run(staged, "--setup", SAMPLE)
        staged.replace(root / "worker.py")
    finally:
        staged.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(f"Helper command failed (exit {error.returncode}). See the error above.")
