# "Saying yes safely": AI-voiced animated video

This folder holds an animated learning video for the Level 4 Lead Practitioner in Adult Care programme. It is built from `video_scripts/Level 4 positive risk taking video script.md`.

- **Voices:** the open-source Kokoro AI voice model, using British voices.
  - Narrator: `bm_george`
  - Margaret: `bf_alice`
  - Sam: `bm_lewis`
  - Amira: `bf_emma`
- **Visuals:** flat illustrations drawn in code (`scenes.html`) and rendered frame by frame with headless Chromium.
  - Mouths move with the voice audio.
  - Captions are burned into the video.
- **Length:** about 4 min 43 s.
- **Built-in questions:** the video pauses for 6 seconds on each question with an on-screen countdown, then shows the answer.

## Files

| File | What it is |
|---|---|
| `saying-yes-safely.mp4` | The finished video, 1920×1080 with burned-in captions. |
| `captions.srt` | Captions as a separate file, so you can upload a caption track to your learning platform or YouTube. |
| `script.py` | Every spoken line, by scene and speaker. Edit this to change the words. |
| `build_audio.py` | Voices each line and builds the timeline and captions. |
| `scenes.html` | Draws every scene. |
| `render.cjs` | Renders the frames and encodes the MP4 with ffmpeg. |

## Rebuilding after an edit

You need Python 3, Node.js with Playwright and Chromium, and ffmpeg.

1. Install the Python packages:

```bash
pip install kokoro-onnx soundfile
```

2. Download the voice model:

```bash
mkdir -p models && curl -L -o models/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && curl -L -o models/voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

3. Voice the script and build the timeline:

```bash
mkdir -p build && python3 build_audio.py models build
```

4. Optionally, render one still per scene to check the visuals:

```bash
node render.cjs build stills
```

5. Render the video:

```bash
node render.cjs build video 4
```

The finished file is `build/saying-yes-safely.mp4`.

## Interactive version

The questions in this MP4 are timed pauses. For clickable questions that are scored, upload the MP4 to H5P Interactive Video, Edpuzzle or your learning platform's video tool. Add the two questions where the question cards start, at about 1:27 and 3:27, using the answer options and feedback in the script document.

## Before you use it with learners

- Have an experienced assessor check the content against current Mental Capacity Act practice and the apprenticeship standard.
- Disclose in the course materials that the voices are AI-generated.
