# Reel 1 typography source

The Resolve timeline uses an alpha movie for the animated typography, captions and illustrated inserts. The typography can be revised in motion.py and rendered as a replacement movie. Captions.srt is also available for plain subtitle editing.

Run from the Personal Editor project folder with Python 3.11, NumPy, Pillow, OpenCV, FFmpeg and Windows Arial installed. Render a replacement outside the linked media folder first.

```powershell
$source = 'Output/Reel 1 - Editing Media/Typography Source'
py -3.11 "$source/motion.py" "$source" "C:/path/to/ffmpeg.exe" 0 4291 "Output/Typography Replacement.mov"
```

The replacement uses the same 1080 × 1920, 30 fps and straight alpha as Typography.mov. In Resolve, replace the clip in the Media Pool to update the existing timeline cuts.
