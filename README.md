# Fast Wallpaper Switcher · AI Cutouts

Browse several wallpaper folders in one Windows picker. Choose a picture and watch the transition move around the subject. Bring your own transparent PNGs or let an optional local [BiRefNet helper](cutout-ai/README.md) create missing ones.

**[Download the development build](https://github.com/yatharth-sh/windhawk-wallpaper-adaptive-widgets/archive/refs/heads/develop.zip)** · [Quick start](#quick-start) · [Picker controls](#picker-controls) · [v1.8.0 release notes](RELEASE.md)

![Ink transition playing around the wallpaper subject](previews/transitions/05_ink.webp)

*Ink preview from [sarthakaksh's original project](https://github.com/sarthakaksh/windhawk-wallpaper-adaptive-widgets). Explore all [14 transitions](previews/transitions/) and [14 picker layouts](previews/styles/).*

## What this fork adds

- **One library.** Browse linked folders together. Favorites, random selection and next/previous use the combined list.
- **One cutout folder.** Keep transparent PNGs out of the carousel. Reuse a match when you rename a wallpaper or keep identical copies in different folders.
- **Coverage and generation controls.** Press **Tab** to see matches by folder, check the generation queue or retry failed jobs. Generate missing cutouts in the background or refresh one image at a time.
- **Desktop fixes.** Keep vertically cropped Fill wallpapers aligned at the end of a transition and choose whether virtual desktops share a background.

## Quick start

You need Windows and [Windhawk](https://windhawk.net/). The picker and existing cutouts work without Python or an NVIDIA GPU.

1. Extract the entire ZIP. In Windhawk, enable developer mode and choose **Create a new mod**. If you already have a local switcher, back up its source and edit that copy. Disable any other copy to avoid conflicting shortcuts.
2. Replace the editor contents with the **entire** [fast-wallpaper-switcher.wh.cpp](fast-wallpaper-switcher.wh.cpp) file. Click **Compile Mod** and enable it.
3. Press **Ctrl+Alt+Shift+W**. If that shortcut is busy, try **Ctrl+Alt+Shift+P**. Choose the extracted [wallpaper](wallpaper/) folder. Use **F** to link additional wallpaper folders.
4. In Images, press **Shift+F** and choose the separate [cutout](cutout/) folder. Press **Tab** to check coverage, then **Tab** again to return. The picker remembers both folder choices.
5. Select **0060.jpg**, press **T** until you reach **Ink**, then press **Shift+U** to preview the matched PNG or **Enter** to apply the wallpaper.

**Want automatic cutouts?** Follow the [local AI setup guide](cutout-ai/README.md). Generation starts off. Once setup passes, open **Tab** and press **G** to enable it.

## Check cutout coverage

![Fan layout with wallpaper 46 of 52 selected and the Ink transition enabled](previews/fan-picker.png)

In the Fan layout, **46 / 52** means the 46th wallpaper is selected. Press **Tab** in any Images layout to check cutout coverage.

![AI Cutouts panel in the Slant layout showing 29 of 29 and 23 of 23 matches across two wallpaper folders](previews/ai-cutouts.png)

Here, **52 / 52 cutouts** means every wallpaper in both folders has a usable PNG. The count includes existing cutouts and AI-generated ones. Press **Shift+F** to choose the shared folder or **R** in the panel to refresh the count.

Folder names stay visible while full paths are hidden. Hover over a row or hold **P** on the selected row to reveal its path. Move the pointer outside the panel and release **P** before taking a screenshot.

## How matching works

| Bundled wallpaper · 3840 × 2160 | Bundled cutout · 2560 × 1440 |
| --- | --- |
| ![Original 0060 wallpaper](wallpaper/0060.jpg) | ![Transparent subject on the full 0060 canvas](cutout/0060.png) |

Both files have a 16:9 canvas. In scaled wallpaper modes, the picker accepts up to 0.1% aspect-ratio difference. Center and Tile require identical dimensions. Keep the subject in its original position on a transparent canvas. Cropping tightly around the subject will change its placement.

For `lake.jpg`, try `lake.png`, `lake_cutout.png`, `lake_nobg.png`, `lakeCO.png` or `lakeCO2.png`. A manual assignment takes priority. A cutout named with the wallpaper's SHA-256 hash takes precedence over ordinary filenames. If two different images share a name, use **U** to assign the second one.

<details>
<summary>Match unrelated filenames with an INI file</summary>

The [sample mapping file](cutout/cutout-matches.ini) pairs six wallpapers with differently named PNGs. For example, `a_cat_lying_on_a_piano.jpg` uses `pianoCO.png`.

In PowerShell, run this from the wallpaper directory to produce one mapping line.

```powershell
(Get-FileHash .\lake.jpg -Algorithm SHA256).Hash.ToLowerInvariant() + '=mountain.png'
```

Paste the result under `[matches]` in `cutout-matches.ini` in the shared folder. Keep `mountain.png` in that same folder. Press **Tab**, then **R** to refresh.

</details>

## Picker controls

| In Images | Action |
| --- | --- |
| **← / →** or wheel · **Enter** | Browse, then apply the selected wallpaper |
| **T** · **S** · **H** | Cycle transitions, standard layouts or full-screen layouts |
| **W** | Switch between Images, Wallpaper Engine and Wallhaven |
| **V** · **Q** | Star a wallpaper or filter to favorites |
| **F** · **Shift+F** | Add a wallpaper folder or choose the shared cutout folder |
| **Tab** | Open or close the folder panel |
| **Shift+U** · **Shift+G** | Preview the PNG or request one AI generation or refresh |
| **U** · **Delete** · **Shift+Delete** | Assign a PNG, suppress matching or restore it for Ink, Dust, Anime and Breathe |

| In the folder panel | Action |
| --- | --- |
| **Hover** or hold **P** | Show the full path of the hovered or keyboard-selected folder |
| **1–9** | Jump to a linked folder in the combined library |
| **G** | Toggle automatic generation after setup |
| **R** | Refresh coverage and retry the generation queue |
| **Delete** | Forget the selected wallpaper folder or reset the shared folder to its configured path. Files stay on disk. |

Coverage counts accessible local still files in the top level of active, saved and configured folders. Two copies count twice even when they share a cutout. Videos and GIFs are excluded. If a removed folder still appears, check the active folder and the **Wallpaper folder** setting.

## Desktop behavior

**Virtual desktops.** On Windows 11 builds 26100, 26200 and 26300 with one display, selecting a still picture updates all virtual desktops by default. To keep different backgrounds, turn off **Use the same picture on all virtual desktops** before choosing a picture. Other builds and multi-monitor setups retain the original monitor behavior. If Explorer's internal service is unavailable, Windows may restore an older picture when you switch desktops.

**Transitions.** Ink, Dust, Anime and Breathe have fallback effects while a PNG is missing. If a second Windows fade appears, press **Win+R**, run `SystemPropertiesPerformance.exe` and clear **Animate controls and elements inside windows** under **Visual Effects**. This optional change affects Windows system-wide.

**Updating.** Replace the local mod source and recompile. If you use AI, wait for active jobs to finish and rerun [setup.cmd](cutout-ai/setup.cmd). Setup reuses working packages and verified model weights.

## Optional companion widgets

<details>
<summary>Original desktop gallery, visualizer, clock and YASB setup</summary>

![Upstream desktop example 1](https://github.com/user-attachments/assets/4e920450-9935-4e81-a3f7-3730605a3bbf)

![Upstream desktop example 2](https://github.com/user-attachments/assets/1b754446-f260-4a4a-9668-71d781dfb074)

![Upstream desktop example 3](https://github.com/user-attachments/assets/0fa10fbd-a684-409b-a9d4-dca36bdccdf6)

![Upstream desktop example 4](https://github.com/user-attachments/assets/6784cfd7-a986-40e8-a5d5-da43d3417bdf)

![Upstream desktop example 5](https://github.com/user-attachments/assets/3133d1f0-adc5-4e74-a406-c891d6af43d1)

![Upstream desktop example 6](https://github.com/user-attachments/assets/93916d05-18d4-4250-a0dc-9aaf7dab0613)

![Upstream desktop example 7](https://github.com/user-attachments/assets/3edf7184-9293-440c-bf1b-b81503c82713)

![Upstream desktop example 8](https://github.com/user-attachments/assets/49b98172-25d7-422c-9632-f040682336af)

![Upstream desktop example 9](https://github.com/user-attachments/assets/dc4f76e0-ecd0-4a9e-9b41-9b6cd2b35005)

![Upstream desktop example 10](https://github.com/user-attachments/assets/b37a22e8-9a0c-45a0-854a-59d6c2171b0d)

### Audio Visualizer + Lyrics

Compile [Audio-visualizer-and-lyrics.wh.cpp](Audio-visualizer-and-lyrics.wh.cpp) as a separate Windhawk mod. Enable **Lyrics → Enable lyrics widget** for lyrics. Press **Ctrl+Alt+Shift+L** to position the visualizer, lyrics and album widget, change colors or choose a cutout. Click **Apply** to save the layout for this wallpaper.

![Visualizer layout editor](https://github.com/user-attachments/assets/8c2314d4-d199-48bc-9b19-350e603c7fcb)

### Desktop Clock

Compile [Clock-s.wh.cpp](Clock-s.wh.cpp) separately. Install [electroharmonix.ttf](electroharmonix.ttf) for the Tech style. Press **Ctrl+Alt+Shift+C** to edit the layout. Drag to move, drag a corner or scroll to resize, and press **S** to cycle styles. **Enter** saves the layout for the current wallpaper and **Esc** cancels.

For other fonts, install the font or set **Custom fonts folder** to a directory of TTF or OTF files, then enter the font name in settings. The Custom style also supports **F** and **G** for picking fonts.

![Clock layout editor](https://github.com/user-attachments/assets/61c080ec-692e-4c8c-a9e4-266ac8f8cee1)

### YASB

Install [YASB](https://github.com/amnweb/yasb) and run it once. Back up `~\.config\yasb`, copy [config.yaml](YASB/config.yaml) and [styles.css](YASB/styles.css) into that folder, then restart YASB.

</details>

## Contributing

For bug reports, include your Windows build, Windhawk version, display mode and steps to reproduce. Remove personal paths from logs. See the [test and release checklist](RELEASE.md#maintainer-checklist) before opening a pull request. Keep private images, local mappings, model weights and Python environments out of commits.

## Credits

- Audio visualizer mod by **sarthakaksh**, forked from **NeiZ [NeiZqwe]** and contributors
- Fast Wallpaper Switcher mod by **sarthakaksh**, built on top of the **Mac Island & Dock** Windhawk mod
  - **Ink transition** is inspired from **[pocket-dots](https://github.com/diegoMalagrida/pocket-dots)** by **diegoMalagrida** (Linux)
  - Many ideas and features are inspired from **[skwd-wall](https://github.com/liixini/skwd-wall)** by **liixini** (Linux)
- Lyrics from **[LRCLIB](https://lrclib.net)**
- Built on **[Windhawk](https://windhawk.net)** and **[YASB](https://github.com/amnweb/yasb)**

The repository includes the original [MIT license](LICENSE). The switcher source separately declares GPL-3.0 and credits the projects it derives from. Preserve those notices.
