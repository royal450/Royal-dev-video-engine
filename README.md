# CrezyDeep Animation System

Free, unlimited local 2D animation system. Script do, video banao. Koi per-video credit nahi hai kyunki render local machine par hota hai.

## Setup
One-time setup: `python install.py`

Requirements: Python 3, Node.js, Chrome/Chromium, ffmpeg, HyperFrames CLI, TTS (Muse TTS ya espeak-ng, ya ready voice WAV files).

## Run
`python3 auto/make_video.py auto/test-script.txt demo`

Fast preview ke liye: `python3 auto/make_video.py auto/test-script.txt demo --preview` (12fps preview, final render se tez). Voices cache hoti hain, dobara render me voice dobara nahi banti.

## Script format
```
Guide Uncle: आज हम एक पुरानी कहानी सुनेंगे!
[Larry aur Karry chalte hain, Doono poonch hilata hai]
Larry: वाह! कहानी शुरू करो!
```
Dialogue Devanagari Hindi me rakho. Action bracket me rakho. Doono silent hai, usko dialogue mat do.

## Characters (locked)
Guide Uncle, Larry, Karry, Doono (silent). Designs fixed hain, change mat karo.

## Note
Animation aur render unlimited local hai. Locked Hindi voices Muse TTS se banti hain; dusre system par local TTS ki voice alag hogi ya ready voice files deni hongi.
