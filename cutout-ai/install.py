"""Install the optional Windows helper without modifying global Python."""
import argparse
import ctypes
import runpy
import shutil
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


def check_cuda():
    # Use the driver directly. A standalone CUDA toolkit and nvidia-smi are optional.
    try:
        driver = ctypes.WinDLL("nvcuda.dll", winmode=0x800)
        count, version = ctypes.c_int(), ctypes.c_int()
        if (driver.cuInit(0) or driver.cuDeviceGetCount(ctypes.byref(count))
                or count.value < 1 or driver.cuDriverGetVersion(ctypes.byref(version))
                or version.value < 12000):
            raise OSError("No device with CUDA 12 driver support")
    except OSError as error:
        raise SystemExit("CUDA unavailable. Check the NVIDIA GPU and driver. "
                         "The picker and existing cutouts still work without AI.") from error
    print(f"CUDA driver ready ({count.value} device(s)).", flush=True)


def confirm_download(packages, weights):
    if not packages and not weights:
        return
    if packages:
        print("Python packages need installation or repair. Allow several GB for CUDA libraries.")
    if weights:
        print("BiRefNet General needs a download (about 973 MB).")
    if input("Continue with setup? [y/N] ").strip().lower() not in ("y", "yes"):
        raise SystemExit("Cancelled before installation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--check", action="store_true", help="Check driver, packages, model and worker without installing")
    modes.add_argument("--install", action="store_true", help="Install and test on the GPU")
    args = parser.parse_args()
    if os.name != "nt" or not (3, 11) <= sys.version_info[:2] <= (3, 13) or struct.calcsize("P") != 8:
        parser.error("Use 64-bit Python 3.11 to 3.13 on Windows (3.13 recommended).")
    root = Path(os.environ["LOCALAPPDATA"]) / "FastWallpaperSwitcher"
    env = root / ".venv"
    python = env / "Scripts/python.exe"
    print("Helper folder:", root, flush=True)
    worker = HERE / "worker.py"
    installed = root / "worker.py"
    if not worker.is_file() or (args.install and not SAMPLE.is_file()):
        parser.error("Extract the full repository. Keep install.py beside worker.py and "
                     "the cutout-ai folder beside wallpaper/0060.jpg.")
    existing = env.exists()
    if not existing and args.check:
        parser.error("No helper environment installed. Run setup.cmd to install.")
    if existing and not all(path.is_file() for path in (
            python, python.with_name("pythonw.exe"), env / "pyvenv.cfg")):
        parser.error(f"Incomplete environment at {env}. Rename just that folder before retrying.")

    def run(*command, required=True):
        return subprocess.run([python, "-I", "-B", *command], check=required).returncode

    check_cuda()
    print(f"Free space on helper drive: {shutil.disk_usage(root if root.exists() else root.parent).free / 2**30:.1f} GiB")
    packages = True
    if existing:
        print("Checking the existing helper environment...", flush=True)
        if run("-c", "import sys; from pathlib import Path; "
               "sys.exit(Path(sys.prefix).resolve() != Path(sys.argv[1]).resolve() "
               "or not (3,11) <= sys.version_info[:2] <= (3,13) or sys.maxsize <= 2**32)",
               env, required=False):
            parser.error(f"Helper Python is unavailable or incompatible. Check {env}.")
        packages = bool(run("-c", PROBE, required=False))
    module = runpy.run_path(str(worker))
    model = root / module["MODEL"].name
    print("Checking model integrity...", flush=True)
    weights = not model.is_file() or module["checksum"](model, "sha256") != module["SHA256"]
    if args.check:
        broken = run("-m", "pip", "check", required=False)
        if packages or broken or weights or not installed.is_file():
            parser.error("Helper incomplete. Run setup.cmd to repair missing components.")
        if installed.read_bytes().replace(b"\r\n", b"\n") != worker.read_bytes().replace(b"\r\n", b"\n"):
            print("Installed worker differs from this checkout. Run setup.cmd to update.")
        print("Driver, packages and model passed. GPU inference runs only during setup.")
        return

    confirm_download(packages, weights)
    if not existing:
        print("Creating the per-user Python environment...", flush=True)
        venv.EnvBuilder(with_pip=True).create(env)
    if packages:
        run("-m", "pip", "--isolated", "install", "--disable-pip-version-check",
            "--only-binary=:all:", "--no-cache-dir", *REQUIREMENTS)
        run("-c", PROBE)
    else:
        print("Reusing installed packages.", flush=True)
    run("-m", "pip", "check")
    print("Testing the new worker before activation...", flush=True)
    with tempfile.NamedTemporaryFile(dir=root, suffix=".py", delete=False) as stream:
        staged = Path(stream.name)
    try:
        staged.write_bytes(worker.read_bytes())
        run(staged, "--setup" if weights else "--test-local", SAMPLE)
        staged.replace(installed)
        print("Ready. In Images use Shift+F for cutouts, then Tab and G to enable AI.")
    finally:
        staged.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("Setup cancelled. Rerun setup.cmd to resume.")
    except OSError as error:
        sys.exit(f"Setup could not access a required file or drive: {error}")
    except subprocess.CalledProcessError as error:
        sys.exit(f"Helper command failed (exit {error.returncode}). See the error above.")
