# outside — iPhone Duo launch film

A 35-second, 9:16 (1080×1920, 30fps) product film for social, designed for Apple's foldable **iPhone Duo**. The Outside screens are redesigned for its book-style layout: a narrow cover screen and a wide inner display that splits into two panes at the fold.

| Time | What happens |
|---|---|
| 0–4s | Logo intro, then the closed iPhone Duo rises in with its cover screen showing. |
| 4–9s | The device unfolds. **Discover:** the feed on the left scrolls while the map on the right shows nearby activities. |
| 9–15s | Tapping Editors Pick opens the **activity detail** in the right pane while the feed stays on the left. The camera zooms in on Join. |
| 15–20s | **You're In** fills both panes: the guest pass drops in on its lanyard on the left, with the confirmation and buttons on the right. Confetti plays. |
| 20–27s | The device folds shut. The **cover screen** shows the "starts in 1 hour" reminder and a chat message, and the camera zooms in. |
| 27–30s | Tapping the notification unfolds the device to the **joined activity**: the plan on the left, the meeting point and group chat on the right. |
| 30–35s | The device drops away, then the end card plays. |

Motion: the camera never tilts. The fold and unfold are a flat reveal with a hinge shadow, and the easing is natural. Taps show as a plain dot with no ripple. Green is used only for buttons.

- `outside-launch-duo.mp4`: the rendered video.
- `outside-launch-duo.html`: the film. Open it in a browser to watch it play live.
- `outside-launch-duo.template.html`: the source. The screens are HTML and CSS in Outside's design system: Radio Canada Big, Inter Tight and the colour variables.
- `build.py`: inlines the logo and icon SVGs into the template.
- `render.js`: renders the page frame by frame with Playwright and pipes the frames to ffmpeg.
- `assets/duo/`: photos, avatars and map textures cut from the Outside Figma exports.

```bash
python3 build.py
node render.js outside-launch-duo.html "$PWD/outside-launch-duo.mp4" 30
node render.js outside-launch-duo.html --stills 6.5,14.8,24.6
```

Timeline tables are at the top of the script: `FOLD` (open and closed), `DEV` (entrance and exit), `CAM`, `CAPS` and `CHIPS`.
