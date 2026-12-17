# Fast Wallpaper Switcher 1.8.0

**Release candidate** · [Installation](README.md#quick-start) · [Optional AI helper](cutout-ai/README.md) · [Maintainer checklist](#maintainer-checklist)

## What's new

- Browse all linked wallpaper folders together. Choose a separate shared cutout directory with **Shift+F**.
- Reuse existing transparent PNGs by filename, content hash or explicit mapping. Check per-folder coverage with **Tab**.
- Generate missing PNGs locally with optional NVIDIA acceleration. **Shift+G** refreshes a selected AI result and **Shift+U** opens the matched PNG.
- Track queued jobs, full-screen pauses and setup problems in the folder panel. The installer checks the driver and asks before downloading missing components.
- Keep vertically cropped Fill wallpapers aligned when transitions finish. On supported single-display Windows 11 systems, choose whether virtual desktops share the wallpaper.

## Upgrading

Back up your local mod source and replace it with [the complete switcher file](fast-wallpaper-switcher.wh.cpp). Compile and enable one copy. If you use AI, let generation finish, then rerun [setup.cmd](cutout-ai/setup.cmd) from the extracted repository. Existing verified weights and working packages are reused.

## Known limitations

Only top-level local still images participate in background generation. The helper requires an NVIDIA GPU and a CUDA 12 compatible driver. Virtual desktop persistence uses an internal Explorer interface on builds 26100, 26200 and 26300 with a single display. Other configurations keep the original monitor behavior.

## Verification

The switcher compiled with Windhawk. Tests covered a 1,001-file collection, existing cutout protection, duplicate content, installer cancellation and failure recovery. On an existing Windows installation with an RTX 4060 Laptop GPU, setup passed the sample inference test and new wallpapers generated cutouts successfully. A clean-account installation and broader display testing remain outstanding.

## Maintainer checklist

Upstream base for this review is commit `2820a68`.

## Installer and panel checks

Run `python tests/test_setup.py` on Windows with Python 3.11 to 3.13. These isolated tests cover cancellation, incomplete environments, missing driver handling, offline model verification and preservation of the worker after a simulated inference failure. They use temporary files and require no downloads. The real GPU check is separate.

Before tagging, run setup on a clean NVIDIA machine and a second time with existing weights. Verify cancellation leaves no environment, the second run skips downloads and the sample passes. With no helper installed, check that G explains how to install it. During generation leave Tab open and verify the queue count, pause message and completion updates. Test R after correcting an invalid folder.

## Scanner checks

Run `python tests/test_cutouts.py` from the repository root on Windows with the Windhawk compiler installed. The test builds the scanner and matcher in a temporary directory. It uses Windows image decoding and hashing with in-memory settings and simulated display modes. It does not modify the desktop or start the AI worker.

The scanner now reuses file records and the image decoder factory, reads the display mode at most once per scan, and reserves batch slots for distinct images. Manual generation rechecks for newly matched PNGs before starting and before saving a new file.

The automated checks cover 1,001 files, duplicate content, same-name collisions, transparency, aspect ratio, suppression, delayed PNG arrival and removal. Run the interactive checks below before tagging.

## 1. Package and attribution

- Keep the upstream author, source notices and companion credits. The root LICENSE says MIT. The switcher declares GPL-3.0 and cites derived code. Before publishing, resolve the scope with upstream, include applicable license texts and verify redistribution rights for bundled media. Check model terms separately. Weights are downloaded during setup.
- Use a clean checkout and review the staged file list. Exclude local images, private mappings, cleanup scripts, logs, compiled binaries, .venv and model weights. Do not zip a working directory.
- Keep an explicit upstream link. Retain the mod ID for existing settings and run only one copy.

## 2. Build and helper

- Compile the full source in Windhawk. Confirm the settings page loads. On a clean Windows account, run setup twice from a path containing spaces. Verify the second run reuses packages and weights. Confirm a failed GPU test leaves the installed worker script intact.
- Verify normal picker and matching behavior without Python. Test setup with a supported NVIDIA GPU and confirm the sample has transparency. Verify no environment appears in Downloads.

## 3. Picker regression pass

- Link two folders. Check their combined top-level still count, favorites, next/previous and random. Add the shared folder via Shift+F, restart Windhawk and verify no PNGs leak into Images. Forget one inactive folder and verify its files remain on disk.
- Test the six bundled mappings, a smaller same-aspect PNG, an incorrect aspect ratio, duplicate filenames and a renamed copy. Check manual assignment, suppression and restoration. Confirm valid existing PNGs keep their timestamps.
- Add one new image. Check coverage increases, refresh it manually and test a failed refresh preserves the previous PNG. Check the queue pause, retry and full-screen behavior.
- Compare the final frame against the desktop on a 16:10 source in Fill, then test Center, Tile and multiple monitors. Smoke-test video, Wallhaven and Wallpaper Engine separately where available.

## 4. Publish

Record Windows, Windhawk, driver and Python versions with test results. Resolve outstanding items above before tagging. Review the changes from `develop` into this fork’s `main`. Update the download link to the published release and tag the tested commit. Propose the picker and alignment changes separately from optional AI if upstream prefers smaller pull requests.
