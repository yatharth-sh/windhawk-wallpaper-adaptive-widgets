# Local AI cutouts

[Back to the switcher](../README.md) · [Choose when to generate](#choose-when-to-generate) · [Troubleshooting](#troubleshooting)

Use this optional helper to create transparent subject PNGs for Ink, Dust, Anime and Breathe. If you already have PNGs, [match them directly](../README.md#how-matching-works) and skip setup.

## Before you install

| Requirement | Details |
| --- | --- |
| Windows | 64-bit Windows with an NVIDIA GPU and a driver supporting CUDA 12 |
| Python | [64-bit Python](https://www.python.org/downloads/windows/) 3.11–3.13. We tested 3.13. |
| Storage | Several GB for CUDA packages plus about 973 MB for the model. Generated PNGs need additional space. |
| Network | Setup downloads missing packages and [BiRefNet General weights](https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx). Generation runs locally. |

We tested an RTX 4060 Laptop GPU with 8 GB VRAM. The helper requires CUDA and has no CPU fallback. The switcher's other features remain available without it.

## Install or update

1. Extract the **whole repository**. Keep [setup.cmd](setup.cmd), [install.py](install.py) and [worker.py](worker.py) together in `cutout-ai`. Setup uses [0060.jpg](../wallpaper/0060.jpg) from the neighboring wallpaper folder.
2. Let any active job finish and double-click **setup.cmd**. It checks the driver, free space, helper environment and model checksum. Review the proposed downloads. Press **Y** to accept or **Enter** to cancel. Working packages and verified weights are reused.
3. Wait for **BiRefNet CUDA test passed**. Setup checks that the sample produces a transparent 2560 × 1440 PNG in a temporary folder. It replaces the installed worker script only after the test passes. Package updates can persist even if the final test fails.
4. In Windhawk, leave **AI helper folder** blank for the default installation and keep **Automatically match cutouts** enabled.
5. Open Images with **Ctrl+Alt+Shift+W**. Press **Shift+F** to select a writable folder separate from your wallpapers. Press **Tab**, then **G** if AI is off. Your choice persists until you change it in the picker or override it in Windhawk.

**Check the result.** Add a new still image to the top level of a linked wallpaper folder. The scanner waits for the file to stop changing. Watch the count in **Tab**. Once generation finishes, return to Images, select the wallpaper and press **Shift+U** to inspect the PNG.

## Choose when to generate

| Mode | How to use it |
| --- | --- |
| Background | Enable AI and leave **Prepare cutouts in the background** on. Existing and newly added pictures are scanned. |
| On demand | Enable AI and turn background preparation off. A subject transition queues a missing cutout. The first switch uses a fallback while the PNG is pending. |
| One image | Press **Shift+G** in Images to request or refresh one result, even when automatic generation is off. Keep automatic matching enabled. |

Manual assignments and named PNGs are protected. Generated filenames use the wallpaper's SHA-256 hash. Identical copies share a result, so refreshing one affects its copies.

[BiRefNet](https://github.com/ZhengPeng7/BiRefNet) predicts the mask at 1024 × 1024. **AI cutout resolution** controls the saved PNG. Choose 1080p, 1440p (default) or original size. Portrait bounds rotate, smaller pictures stay at their original size, and Center and Tile require original dimensions. Changing the setting affects future generations. Use **Shift+G** to refresh an existing AI result.

## Troubleshooting

The **Tab** panel counts wallpaper files with usable cutouts. The queued count shows waiting jobs in the current batch. Jobs run one at a time. Full-screen pause delays the next background job while the current one can finish.

| Symptom | What to do |
| --- | --- |
| Python cannot be found | From the extracted `cutout-ai` folder, run `python -I -B install.py --install` with a supported interpreter. |
| CUDA or cuDNN error | Check the NVIDIA driver and rerun setup. The worker loads DLLs from the dedicated environment. |
| Run cutout-ai\setup.cmd | Complete setup, then press **R** in the panel to retry or **G** if AI is off. |
| Check the local AI helper path | Clear the custom helper path in Windhawk to use the default installation. |
| Check the cutout folder | Press **Shift+F** and choose an accessible folder. |
| Stopped after three failures | Check `worker.log` in the helper directory, fix the cause, then press **Tab** and **R**. |
| No PNG appears | Check that the image is local, in a linked folder and not suppressed. **Shift+Delete** restores matching for the selected image. |

For a check without downloads, run the following in PowerShell from the extracted `cutout-ai` directory.

```powershell
python -I -B install.py --check
```

This checks the driver, packages, model integrity and installed worker. Rerun setup if the worker differs from the checkout. Only setup tests actual GPU inference.

## Storage and removal

The default helper directory is `%LOCALAPPDATA%\FastWallpaperSwitcher`. It contains `.venv`, `worker.py`, `birefnet-general.onnx` and `worker.log`. Generated PNGs stay in your chosen shared folder. The helper does not upload wallpapers. Logs may contain local paths, so redact them before sharing.

To remove AI, turn generation off, wait for the worker to exit and remove only those four helper items. The parent directory can also contain Fill frames still in use by Windows. Change the desktop background before removing those frames. Leave other Python environments and shared package caches intact.
