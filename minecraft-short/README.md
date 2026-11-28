# CruzanX — Minecraft Inside Minecraft Short

Original, illustrated 27-second **vertical visual draft** for a Cruz-only Short. NOT authentic Minecraft gameplay.

## Story, script, and sourcing
See [storyboard.json](./storyboard.json) for the locked script and timed beats. The real project was created by sammyuri and collaborators (2022), with a Minecraft-like game running on a Redstone computer. The creator reports a frame could take days without a speed-up. Do not call this new 2026 footage or claim it is the full original Minecraft game.

Primary references:
- Creator: https://www.youtube.com/watch?v=-BP7DhHTU-I
- Minecraft editorial: https://www.minecraft.net/pt-br/article/-minecraftception

## Build
From repo root:

    python3 -m pip install pillow numpy
    sudo apt-get install ffmpeg
    python3 minecraft-short/render.py --output renders/CruzanX_Minecraft_Visual_Draft.mp4

The separate \`.github/workflows/render-minecraft-short.yml\` provides a GitHub Actions renderer and an artifact. This does not change the existing Quote.mp4 / HyperFrames pipeline.

## Production limitations
- **Voiceover is not generated or included.** Record or supply Cruz's authorized @cruz-v narration; lock its waveform first, then adjust scene boundaries to spoken phrases.
- The visuals are a preliminary stylized illustration. To increase quality, replace the illustrative monitor inserts with properly licensed/credited creator footage or additional original AE-style 3D shots.
- H.264, 1080×1920, 24 FPS, 27 seconds, no audio. The voiceover's real duration may differ.
- Do not present generated scenes as the original creator's actual gameplay.

## Next step
Replace visual placeholders and sync individual transitions precisely to the recorded narration, especially the nested-game reveal, redstone explanation, slow-frame twist, and last punchline. Hard cut; no outro.
