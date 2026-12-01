# CruzanX — Gemini True 3D Minecraft Short

Source: reconstructed Gemini-derived Three.js project, not a still-image slideshow.

## Automatic rendering
Pushing the source or workflow to `main` starts GitHub Actions automatically.
The workflow unpacks `gemini-minecraft/source.tar.br.b64`, installs `three`, `gsap`,
and `puppeteer-core`, verifies sources, renders a smoke test, then renders the
full 23-second silent MP4 at 720x1280 / 24 FPS.

Output: `CruzanX-Minecraft-True3D.mp4`, available in workflow artifacts;
on successful publishing, also as a GitHub Release download.

For local inspection, extract the embedded source with:
    base64 -d source.tar.br.b64 | brotli -d | tar -xf -

Then run: `npm install && npm run check && npm run render:test && npm run render:full`

X's @xv voiceover is not yet included. The first workflow run is a rendering
test; success and final animation quality should be confirmed from the output,
not inferred from the code.
