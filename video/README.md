# outside — launch film (duo)

A 35-second, 9:16 (1080×1920, 30fps) product film for social, in a two-iPhone ("duo") layout over a greenery backdrop. The flow plays across both phones:

- **Left phone:** the Discover feed scrolls and the Editors Pick card gets tapped. Later it shows the lock screen with the reminder notification, and tapping it opens the joined activity.
- **Right phone:** the map view, then the activity detail that the tap opens, Join, the animated "You're In" pass, and finally Notifications.

The camera is flat with no tilt, and the motion uses natural easing (smootherstep, quintic ease-out, damped springs). Taps show as a plain dot with no ripple. Green is used only for buttons.

- `outside-launch-duo.mp4`: the rendered video.
- `outside-launch-duo.html`: the film. Open it in a browser to watch it play live.
- `outside-launch-duo.template.html`: the source to edit. `build.py` inlines the logo SVGs into it.
- `render.js`: renders a page frame by frame with Playwright and pipes the frames to ffmpeg.
- `assets/`: app screens exported from the Outside Figma file, plus the backdrop, wallpaper and You're In layers made from them, and the logo SVGs.

```bash
python3 build.py
node render.js outside-launch-duo.html "$PWD/outside-launch-duo.mp4" 30
node render.js outside-launch-duo.html --stills 5.5,14.8,24.6
```

Timeline tables are at the top of the script: `CAM` (camera over the duo), `PH` (each phone's entrance and exit), `CAPS`, `CHIPS` and `TAPS`.
