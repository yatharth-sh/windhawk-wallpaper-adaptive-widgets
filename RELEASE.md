# Fork release checklist

Base for this review: sarthakaksh/windhawk-wallpaper-adaptive-widgets at d38795a. Switcher version 1.7.1 identifies the modified build.

## 1. Package and attribution

- Keep the upstream author, source notices and companion credits. The root LICENSE says MIT. The switcher declares GPL-3.0 and cites derived code. Before publishing, resolve the scope with upstream, include applicable license texts and verify redistribution rights for bundled media. Check model terms separately. Weights are downloaded during setup.
- Use a clean checkout and review the staged file list. Exclude local images, private mappings, cleanup scripts, logs, compiled binaries, .venv and model weights. Do not zip a working directory.
- Set the fork homepage once its public URL is known. Keep an explicit upstream link. Retain the mod ID for existing settings and run only one copy.

## 2. Build and helper

- Compile the full source in Windhawk. Confirm the settings page loads. On a clean Windows account, run setup twice from a path containing spaces. Verify the second run reuses packages and weights. Confirm a failed GPU test leaves the installed worker script intact.
- Verify normal picker and matching behavior without Python. Test setup with a supported NVIDIA GPU and confirm the sample has transparency. Verify no environment appears in Downloads.

## 3. Picker regression pass

- Link two folders. Check their combined top-level still count, favorites, next/previous and random. Add the shared folder via Shift+F, restart Windhawk and verify no PNGs leak into Images. Forget one inactive folder and verify its files remain on disk.
- Test the six bundled mappings, a smaller same-aspect PNG, an incorrect aspect ratio, duplicate filenames and a renamed copy. Check manual assignment, suppression and restoration. Confirm valid existing PNGs keep their timestamps.
- Add one new image. Check coverage increases, refresh it manually and test a failed refresh preserves the previous PNG. Check the queue pause, retry and full-screen behavior.
- Compare the final frame against the desktop on a 16:10 source in Fill, then test Center, Tile and multiple monitors. Smoke-test video, Wallhaven and Wallpaper Engine separately where available.

## 4. Publish

Record Windows, Windhawk, driver and Python versions with test results. Resolve outstanding items above before tagging. Publish from a reviewed branch on the fork. Propose the picker and alignment changes separately from optional AI if upstream prefers smaller pull requests.
