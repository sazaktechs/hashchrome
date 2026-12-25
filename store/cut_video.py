"""Cuts the screen recording of the first use of HashChrome: cut_video.py RECORDING OUT.mp4"""
import subprocess, sys
SEG = [  # from, to, speed, caption
    (0.5, 5.8, 1, "1. After installing, this page opens by itself"),
    (5.8, 13.3, 1, "2. Only if Chrome's AI is off: turn on one setting"),
    (13.3, 18, 1, "3. The page notices it by itself"),
    (26, 32, 1, "4. One click: \"Set it up for free\""),
    (32, 125, 15, "5. Chrome downloads its AI, once (15x faster here, really about 100 seconds)"),
    (125, 134, 1, "6. Ready"),
    (134, 140.4, 1, "7. Write a message with mistakes"),
    (140.4, 160, 1, "8. Press Ctrl+Shift+K and wait (real speed on a slow computer)"),
    (168.5, 172, 1, "9. Ctrl+Z brings the old text back"),
    (172, 182.8, 1, "10. German, this time with right-click"),
    (182.8, 198, 1, "11. Corrected on the computer itself, without a key"),
]
f = ""
for i, (a, b, s, t) in enumerate(SEG):
    open(f"/tmp/cap{i}.txt", "w").write(t)
    f += (f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{s},fps=20,pad=1280:870:0:0:color=0x1d2b3a,"
          f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:textfile=/tmp/cap{i}.txt:fontcolor=white:fontsize=25:x=(w-tw)/2:y=824[v{i}];")
f += "".join(f"[v{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=1[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sys.argv[1], "-filter_complex", f, "-map", "[o]", "-c:v", "libx264", "-crf", "22", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], check=True)
