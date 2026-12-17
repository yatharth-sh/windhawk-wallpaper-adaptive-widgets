# Fast Wallpaper Switcher - AI Cutouts

A Windows fork of [sarthakaksh's wallpaper-adaptive widgets](https://github.com/sarthakaksh/windhawk-wallpaper-adaptive-widgets). Browse multiple wallpaper folders together and reuse transparent PNGs across them. **Python and a GPU are optional.** Only automatic cutout generation needs them.

**Testing the development build?** Download the [develop ZIP](https://github.com/yatharth-sh/windhawk-wallpaper-adaptive-widgets/archive/refs/heads/develop.zip) and extract it before setup. Existing users can update the local Windhawk source and rerun the optional helper setup. Working packages and verified model weights are reused.

## What changed in the switcher

| Improvement | What you can do |
| --- | --- |
| Combined Images view | Browse linked folders together. Favorites, random and next/previous use the combined list. |
| Shared cutout folder | Keep PNGs out of the wallpaper carousel. Match by filename or content hash and reuse one mask for identical copies. |
| Coverage panel | Check coverage per folder, queued jobs, full-screen pauses and setup errors. |
| Optional local AI | Prepare missing PNGs with BiRefNet on NVIDIA GPUs, or refresh one generated result on demand. |
| Fill alignment | Keep the final animation frame aligned with the desktop when Windows crops the wallpaper vertically. |

Ink, Dust, Anime and Breathe can use a subject cutout. Other picker features, including videos, Wallpaper Engine and Wallhaven, are described in the mod's embedded help. The companion clock, visualizer and YASB configuration are optional.

## Try it with the included wallpapers

1. Extract the whole repository. Install [Windhawk](https://windhawk.net/) and enable developer mode.
2. Disable the original switcher. Create a local mod and replace the editor contents with the entire [switcher source](fast-wallpaper-switcher.wh.cpp). Compile and enable it. If you already have a local copy with this ID, back it up and edit that copy. Both versions request the same shortcuts.
3. Open the picker with **Ctrl+Alt+Shift+W**. If occupied, try **Ctrl+Alt+Shift+P**. Choose [wallpaper](wallpaper/) as the image folder.
4. Press **Shift+F** and choose [cutout](cutout/). **F** alone adds wallpapers. Press **Tab** and look for **AI Cutouts** and the coverage count. These folder choices persist.
5. Return to Images, choose Ink with **T** and press **Enter**. A missing cutout falls back to the regular effect. To generate missing ones, follow the [optional AI setup](cutout-ai/README.md).

## Virtual desktops

On Windows 11 builds 26100, 26200 and 26300 with one display, the next still picture you choose replaces the backgrounds on all virtual desktops by default. To keep different pictures, turn off **Use the same picture on all virtual desktops** in Windhawk before choosing one. The picker updates Explorer when applying the picture, so swiping needs no additional animation or background polling.

Multiple displays and unsupported Windows builds retain the existing monitor behavior. If Explorer blocks its internal desktop service, Windows may still restore an older wallpaper when you swipe. Check the Windhawk log for virtual desktop errors. Video and Wallpaper Engine keep their existing behavior.

## Picker controls

| Where | Key | Action |
| --- | --- | --- |
| Images | F / Shift+F | Add wallpapers / choose the shared PNG folder |
| Images | Tab | Open folders and coverage. Select a folder to jump to its images. |
| Folder panel | G / R | Toggle automatic generation / refresh coverage and retry the queue |
| Folder panel | Delete | Forget the selected folder or reset the shared folder to its configured path. Files stay on disk. |
| Images | Shift+U / Shift+G | Open the matched PNG / generate or refresh one AI result |
| Subject transition | U | Assign a transparent PNG manually |
| Subject transition | Delete / Shift+Delete | Suppress automatic matching for this image / restore it |

The picker scans the top level of active, saved and configured wallpaper folders. If a removed folder still appears, check the active folder and the Windhawk **Wallpaper folder** setting. The shared cutout folder is excluded. Coverage counts accessible local still files, including identical copies, and excludes videos and GIFs.

## Reuse existing PNGs

For `lake.jpg`, try `lake.png`, `lake_cutout.png`, `lake_nobg.png`, `lakeCO.png` or `lakeCO2.png`. Keep the full canvas with transparent background and a visible subject. In scaled modes the aspect ratio must agree within 0.1%. Center and Tile require exact dimensions.

Manual assignments take priority. A SHA-256 match can follow a renamed wallpaper. If different pictures share a name, assign the second PNG manually or add a line under `[matches]` in [cutout-matches.ini](cutout/cutout-matches.ini). Use the wallpaper's lowercase SHA-256 followed by `=filename.png`. Get the hash in PowerShell with `(Get-FileHash .\lake.jpg -Algorithm SHA256).Hash.ToLowerInvariant()`. Press **Tab**, then **R** after external edits.

## Optional Windows fade adjustment

If Windows adds a second fade after the switcher's transition, you can change this system-wide visual effect.

1. Press `Win + R` to open the Run dialog.
2. Type this and press Enter:

```
SystemPropertiesPerformance.exe
```

3. In **Performance Options**, under the **Visual Effects** tab, select **Custom**.
4. In the list, **uncheck** `Animate controls and elements inside windows`.
5. Click **Apply**, then **OK**.

---

## Upstream desktop examples

<img width="1920" height="1200" alt="8VSaopUvhW" src="https://github.com/user-attachments/assets/4e920450-9935-4e81-a3f7-3730605a3bbf" />
<img width="1920" height="1200" alt="DB3K9AQPsf" src="https://github.com/user-attachments/assets/1b754446-f260-4a4a-9668-71d781dfb074" />
<img width="1920" height="1200" alt="WBJNUKBmYb" src="https://github.com/user-attachments/assets/0fa10fbd-a684-409b-a9d4-dca36bdccdf6" />
<img width="1920" height="1200" alt="dUA9AT9vFT" src="https://github.com/user-attachments/assets/6784cfd7-a986-40e8-a5d5-da43d3417bdf" />
<img width="1920" height="1200" alt="wMUItN9MmF" src="https://github.com/user-attachments/assets/3133d1f0-adc5-4e74-a406-c891d6af43d1" />
<img width="1920" height="1200" alt="JDb7sEplN8" src="https://github.com/user-attachments/assets/93916d05-18d4-4250-a0dc-9aaf7dab0613" />
<img width="1920" height="1200" alt="rdARNdq4YY" src="https://github.com/user-attachments/assets/3edf7184-9293-440c-bf1b-b81503c82713" />
<img width="1920" height="1200" alt="jFlKfd5dT1" src="https://github.com/user-attachments/assets/49b98172-25d7-422c-9632-f040682336af" />
<img width="1920" height="1200" alt="Gnqd6WwbES" src="https://github.com/user-attachments/assets/dc4f76e0-ecd0-4a9e-9b41-9b6cd2b35005" />
<img width="1920" height="1200" alt="lOBqWGPaDp" src="https://github.com/user-attachments/assets/b37a22e8-9a0c-45a0-854a-59d6c2171b0d" />

## Optional Audio Visualizer + Lyrics

### Install

1. Open **Windhawk** → **Create a new mod**.
2. Open the file `Audio-visualizer-and-lyrics` from this repo and **copy all of its code**.
3. In Windhawk, **select everything**, delete it, and **paste** the copied code.
4. Click **Compile Mod**, then make sure the mod is **Enabled**.

### Edit the layout for each wallpaper

1. Set the wallpaper you want to customise.
2. Press Ctrl+Alt+Shift+L to open desktop layout editor
3. Move the visualizer, lyrics and album widget where you like, change bars and colors, and optionally choose a **cutout PNG**.
4. Click **Apply**.

<img width="1920" height="1200" alt="rpGdjpW1b3" src="https://github.com/user-attachments/assets/8c2314d4-d199-48bc-9b19-350e603c7fcb" />


That layout is now saved for **that wallpaper only**. Change the wallpaper and repeat. 🎉

> To show lyrics, turn on **Lyrics → Enable lyrics widget** in the mod settings.

---

## Optional Desktop Clock

### Install

1. Install the font first: right-click `electroharmonix.ttf` → **Install** [right click > show more options > install for all users]. The **4th style (Tech)** is made for this font, so it looks right only with it.
2. In Windhawk → **Create a new mod**, paste the code from `Clock-s`, click **Compile Mod**, and make sure it is **Enabled**.

### Edit the clock for each wallpaper

1. Set the wallpaper you want to customise.
2. Press **`Ctrl + Alt + Shift + C`** to enter the layout editor.
3. Drag to move, drag the corners (or scroll) to resize, and press **`S`** to switch between the 7 styles. [Style 6 have 7 more style inside it so you have many styles].
4. Press **`Enter`** to save. **`Esc`** cancels.

<img width="1920" height="1200" alt="TxmyqlWDrG" src="https://github.com/user-attachments/assets/61c080ec-692e-4c8c-a9e4-266ac8f8cee1" />


The clock now remembers that position, size and style for **that wallpaper**. Repeat for your other wallpapers.

> The shortcut can be changed in the mod settings, and the editor shows all other keys on screen.

### 🔤 Use your own fonts

**Option A: Install the font normally**
1. Right-click a `.ttf` / `.otf` file → **Install**.
2. In the clock's Windhawk settings, type the font's name in that style's font setting.

**Option B: Without installing**
1. Put your font files in any folder, for example `C:\ClockFonts`.
2. In the clock's Windhawk settings, set **Custom fonts folder** to that folder.
3. Type the font name in the font settings.

In the editor, **Custom style (5th)** also lets you pick fonts with **`F`** or **`G`**.

---
## 📊 YASB (status bar) setup
NOTE- YASB is not necessary to use the setup. The **Fast Wallpaper Switcher** above can change wallpapers for you, or you can use **any** other wallpaper switcher or change wallpaper manually.

1. Install **YASB** from https://github.com/amnweb/yasb and run it once.
2. Open `C:\Users\<YourName>\.config\yasb\`
3. Copy the files from the `YASB/` folder of this repo into it (back up your old ones first).
4. Restart YASB.

---

## Contributing

For fork changes, include reproduction steps and the checks from the [release checklist](RELEASE.md). Keep personal pictures, logs, environments and model weights out of pull requests.

## 🙏 Credits

- Audio visualizer mod by **sarthakaksh**, forked from **NeiZ [NeiZqwe]** and contributors
- Fast Wallpaper Switcher mod by **sarthakaksh**, built on top of the **Mac Island & Dock** Windhawk mod
  - **Ink transition** is inspired from **[pocket-dots](https://github.com/diegoMalagrida/pocket-dots)** by **diegoMalagrida** (Linux)
  - Many ideas and features are inspired from **[skwd-wall](https://github.com/liixini/skwd-wall)** by **liixini** (Linux)
- Lyrics from **[LRCLIB](https://lrclib.net)**
- Built on **[Windhawk](https://windhawk.net)** and **[YASB](https://github.com/amnweb/yasb)**

## 📄 License


The repository includes the original [MIT license](LICENSE). The switcher source separately declares GPL-3.0 and credits derived work. Preserve those notices. See [release notes](RELEASE.md) for the outstanding licensing review.
