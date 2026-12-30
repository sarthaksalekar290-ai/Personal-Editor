# How he Became Hitman of Cricket

**Sarthak Salekar · V4 · 57.324 seconds · 1080 × 1920**

The delivery MP4 plays on its own. This folder contains the working materials for the new cut. The original V3 is still separate.

## Start here

- **Dialogue.srt** contains 61 timed speech groups. Some spoken phrases are replaced with larger words or the score on screen. Keep the sidecar off when screening the finished video to avoid double captions.
- **Storyboard.csv** maps the prepared recording to the picture and sound cues. All creative frame numbers start at 0. The rate is 30000/1001 fps. A range ending in 847 includes frame 847.
- **Audio** is available as separate 48 kHz WAV files. Align Dialogue.wav, Music.wav and Effects-V4.wav at frame zero. Use Mix-V4.wav by itself for the limited stereo master. SFX-Plus-2.2dB.wav is an input to the new effects track. Do not add it a second time.
- **FX-cues.csv**, **Original-foley.csv** and **Music-cues.csv** locate the added effects, original contact sounds and musical changes. The music is the existing original composition. The additional foley comes from the scripted sound engine.
- **Review.md** gives frame-specific observations. **QC.json** records export checks. **Sources.md** identifies the evidence used for the illustrated scenes.

## How to work on the picture

Open index.html to load the frame-seekable graphic layers. Frame zero is transparent because the opening starts on camera. The seven insert starts are 34, 247, 408, 510, 695, 949 and 1411. The actual render used the local Canvas renderer and FFmpeg. The HTML is an editable composition, separate from the full video. There is no Resolve or CapCut project in this folder.

The approved opening is Test-02.mp4. Only its first 599 video packets enter the master. Its preview fade is excluded. Four rendered camera sections starting at 599, 848, 1118 and 1606 are included as p*.mp4. These make a graphic-only revision possible without reprocessing the raw file. The camera sections include the original presenter and the approved foreground and rear text.

The source layers use Python 3 with NumPy, OpenCV and Pillow, Node.js with @napi-rs/canvas, FFmpeg with libx264 and Windows fonts Arial Black, Segoe UI Bold and Segoe Script Bold. Use the source machine or install matching fonts from licensed copies. Font binaries and runtimes are excluded. Work in a duplicate folder. Generated files in that folder are replaced when a step runs again.

1. Edit catch.js, board.js or book.js. The first four illustrations and shared materials are in base.js. Run `python graphics.py ffmpeg 695 949 1411` to rebuild the last three inserts with the original captions. This regenerates motion.js and index.html. Use `node run.cjs 751 756 780 831` for a graphic contact sheet.
2. To change sound, edit soundtrack.py and engine.py. Run `python soundtrack.py ffmpeg` to rebuild the WAV files. For graphics-only changes, leave the supplied WAV files in place.
3. To change the camera or caption styling after the opening, put a copy of the supplied recording beside the scripts as Raw.mp4. Run `python presenter.py ffmpeg`. The overlay and camera sources are plan.py, design.py, letters.py, curves.py, presenter.py and switch.py. The prepared picture must have the original crop, dimensions, order and timing for the hair mask and eye tracking to work. The scene list in Storyboard.csv supersedes the original production notes in plan.py.
4. Run `python assemble.py ffmpeg` to join the camera and insert sections, encode the continuous mix and verify the file. A matching FFmpeg and libx264 build is needed for the stream-copy join. If ffmpeg is outside PATH, substitute its full path as the first argument in each command.

## Version notes

The new version reuses the approved test picture through frame 598. Its camera continuation was re-rendered from Sarthak’s supplied recording. The opening audio was rebuilt with the same level automation and carried through the preview endpoint. The mix keeps the prepared dialogue and original score. The raw edit cuts short the end of “all out” around 49.2 seconds. The visible stamp makes the result clear without adding any speech.

