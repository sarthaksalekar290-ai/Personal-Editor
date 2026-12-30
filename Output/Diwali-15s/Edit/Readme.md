# Diwali • 15-second edit

DaVinci Resolve mein **File → Import → Timeline** se `Diwali-15s.fcpxml` kholo. Timeline 1080 × 1920, 30 fps aur 450 frames ki hai. Agar folder move kiya hai toh media ko `Edit` folder se relink karo. Timeline ka structure aur timing check kiye gaye hain. Resolve mein import test baaki hai.

| Track | Media | Ismein kya hai |
| --- | --- | --- |
| V1 | Picture.mp4 | Original presenter ka reframed cut, colour aur diya insert |
| V2 | Background.mov | Face ke paas waali typography |
| V3 | Foreground.mov | Foreground words aur chhote captions |
| A1 | Voice.wav | Original voice, cleaned aur levelled |
| A2 | Accents.wav | Soft taps, movement aur diya chime |

**Caption edit.** Dono MOV files transparent ProRes 4444 overlays hain. Agar dark fringe dikhe toh Clip Attributes mein Alpha Mode ko Straight rakho. Text ko badalne ke liye `cues.py` mein words aur frame numbers edit karke overlays render kar sakte ho. Ye native Fusion Text+ titles nahi hain. Plain subtitles ke liye V2 aur V3 hide karke `Dialogue.srt` import karo.

**Source timing.** Raw Footage/Reel 1.mp4 ke frames 0–179, 184–361 aur 367–458 liye hain. Dono trims pauses mein hain. `lamp.py` mein diya aur flame ke controls hain. `render.py` mein crop, colour, hair matte aur text transforms hain. Audio design `mix.py` mein hai.

**Optional rebuild.** Original raw file Personal Editor ke Raw Footage folder mein rakho. Pehle working copy banao kyunki render same naam ki media replace karega. Windows par Python 3.11, Pillow, NumPy, OpenCV, Arial Black, Segoe UI Bold aur FFmpeg chahiye. Edit folder mein PowerShell se ye commands chalti hain jab FFmpeg PATH mein ho.

```powershell
$ff = (Get-Command ffmpeg.exe).Source
$env:REEL_ROOT = (Resolve-Path '..\..\..').Path
py -3.11 render.py $ff render
py -3.11 mix.py $ff
py -3.11 timeline.py
```

Kisi aur folder mein rebuild karte waqt `REEL_ROOT` ko Personal Editor ke absolute path par set karo. Sirf timeline links update karne ke liye `py -3.11 timeline.py` kaafi hai.
