# How he Became Hitman of Cricket

**Sarthak Salekar**  ·  1080 × 1920  ·  29.97 fps  ·  57.324 s

## Resolve mein edit karna

ZIP extract karne ke baad Rohit-264.fcpxml ko Resolve mein File → Import → Timeline se kholo. Edit folder XML ke saath rakho. Original computer par local paths set hain. Location change ho toh Edit folder ko relink karo ya project.py se XML dobara banao.

| Track | Content |
| --- | --- |
| V1 | Presenter.mp4 mein original take, dono camera angles, grade aur reframes hain. |
| V2 | Graphics.mp4 mein saat inserts hain. XML inhe sahi time aur source offset pe rakhta hai. |
| V3 | BackType.mov mein head ke peeche wala text aur animated mask hai. |
| V4 | FrontType.mov mein perspective words aur spoken captions hain. |
| A1 | Voice.wav mein level-balanced original voice hai. |
| A2 | Effects.wav mein sirf effects hain. Music ke liye A3 khaali hai. |

MOV layers lossless QuickTime Animation (ARGB), straight alpha hain. Zaroorat pade toh Clip Attributes → Alpha Mode → Straight choose karo. Caption ke words badalne ke liye V3 aur V4 hide karke Dialogue.srt import karo. Style same rakhne ke liye plan.py aur design.py mein timings aur text edit karke overlays.py dobara chalao. Rendered MOVs mein native Text+ controls nahi hain.

XML timing, paths, source lengths aur stream checks pass hue hain. Resolve ke andar actual import test nahi hua. Final MP4 mein voice EQ aur limiter bhi laga hai. Timeline tracks alag hain, isliye Resolve mein naya mix export karte waqt peaks check karna.

## Graphics dekhna

Review-graphics.html browser mein kholkar kisi bhi insert ko play ya scrub kar sakte ho. index.html HyperFrames ke hf-seek event ke liye full-length transparent canvas hai. Pehla insert frame 34 se shuru hota hai. CLI install nahi ho paaya. Final graphics local Node renderer ne usi eden.js code se banaye.

## Rebuild

Pre-rendered tracks seedha timeline mein use kar sakte ho. Optional rebuild ke liye Windows, Python 3.11, OpenCV, NumPy, Pillow, Arial Black, Segoe UI Bold, Segoe Script Bold, FFmpeg, Node aur @napi-rs/canvas chahiye. Working copy pe commands run karo. Render scripts apne derived tracks replace karte hain.

```powershell
$ff = (Get-Command ffmpeg.exe).Source
py -3.11 plan.py
py -3.11 graphics.py $ff
py -3.11 overlays.py $ff back
py -3.11 overlays.py $ff front
py -3.11 assemble.py $ff
py -3.11 project.py
```

Sirf original take se camera ya audio dobara banana ho toh Personal Editor/Output/Rohit-264/Edit ka folder structure aur Raw Footage mein source MP4 chahiye. Camera aur sound ke liye camera.py aur sound.py ko wahi FFmpeg argument do. Original footage ke 1920 × 1080 frame mein x=656 se x=1263 tak 608 × 1080 portrait image thi. Dono black margins hatakar 1080 × 1920 output banaya gaya hai. Extra camera detail recover nahi hoti.

Storyboard.csv har second aur angle change ka plan hai. Dialogue.srt mein recording ke words hain. Sound-cues.csv foley placement dikhata hai. Sources.md mein factual checks hain. Review.md aur Review-map.svg mein edit notes hain.

