# Optional local cutout generation

The picker can use existing PNGs without installing anything. For missing subjects this helper runs [BiRefNet General](https://github.com/ZhengPeng7/BiRefNet) through ONNX Runtime on an NVIDIA GPU. It does not upload wallpapers. Setup needs internet for missing packages and [model weights](https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx). Wallhaven is a separate online feature.

## Install or update

1. Use 64-bit Windows, an NVIDIA driver with CUDA 12 support and 64-bit Python 3.13. The installer allows Python 3.11 through 3.13. Testing used 3.13 and an RTX 4060 Laptop GPU with 8 GB VRAM. Allow several GB of free space for dependencies and the roughly 973 MB model.
2. Close any running generation jobs. Extract the entire repository and double-click **setup.cmd** here. The bundled wallpaper/0060.jpg is the test input. If Python detection fails, run **python -I -B install.py --install** from this directory with a supported interpreter.
3. Setup checks the NVIDIA driver, reports free disk space and checks installed packages and model integrity. Review the proposed downloads. Enter **Y** to continue or press Enter to cancel before installation. A healthy installation skips this prompt.
4. Wait for the BiRefNet CUDA test to pass. Setup verifies the model SHA-256 and tests a transparent 2560 x 1440 output before replacing worker.py. Repeating setup reuses working packages and verified weights. It can update packages in the dedicated environment even if the final test fails.
5. In Windhawk leave **AI helper folder** blank and **Automatically match cutouts** enabled. In Images press **Shift+F** to choose a writable, separate folder. Open **Tab** and press **G** once if AI is off. The toggle persists until changed in the picker or overridden by the generation setting.

The default installation lives in **%LOCALAPPDATA%\FastWallpaperSwitcher**. It contains .venv, worker.py, birefnet-general.onnx and worker.log. Run **python -I -B install.py --check** to check the driver, helper packages, model checksum and installed worker without downloading anything. A worker version difference means setup can update the script. Only setup runs the full inference test. No system Python packages or shared caches need to be removed.

## Reading the folder panel

Press **Tab** in Images. The fraction counts wallpaper files with a usable cutout. The queued number counts jobs waiting in the current batch. Identical copies may share a job. Full-screen pause delays the next background job while an active job can finish.

| Message | Action |
| --- | --- |
| Run cutout-ai\setup.cmd | Run setup from this repository. Press **R** if AI was already enabled, or **G** to enable it. |
| Check the local AI helper path | Clear the custom helper setting to use the default installation. |
| Check the cutout folder | Press **Shift+F** and choose an accessible folder separate from wallpapers. |
| Stopped (R retry) | Read worker.log, correct the error and press **R**. |

## Generation and recovery

- Background preparation waits for stable files and processes one job at a time. It pauses for full-screen applications by default. Turn off **Prepare cutouts in the background** to generate on subject transitions instead. The first transition can use its fallback while a PNG is pending.
- **Shift+G** requests one image even with automatic generation off. Manual and named PNGs are protected. Generated PNGs use the wallpaper SHA-256 as the filename, so identical copies share a result.
- The model predicts at 1024 x 1024. Output options limit the saved PNG to 1920 x 1080, 2560 x 1440 (default), or original size. Portrait bounds rotate. Smaller pictures are never enlarged. Center and Tile use original size.
- After three consecutive failures, check worker.log and press **Tab**, then **R** to retry. Logs can include local paths. Redact them before sharing. For CUDA or cuDNN load errors, check your driver and rerun setup. The worker registers the environment's NVIDIA DLL directories at startup.
- To remove AI, switch off generation and wait for the worker to exit. Remove only the helper files listed above from its installation directory. Keep your shared PNGs. The same directory can contain Fill frames used by Windows. Change the desktop background before removing those.

[Back to picker controls](../README.md#picker-controls)
