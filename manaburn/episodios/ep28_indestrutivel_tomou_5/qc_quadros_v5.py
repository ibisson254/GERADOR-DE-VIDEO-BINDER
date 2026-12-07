"""Folha de QC pedida a 19:28: quadros 0; 1,2; 2,8; 4,4; 7; 9,2; 12; 16,5; último."""
import subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont
mp4, out = sys.argv[1], sys.argv[2]
dur = float(subprocess.run(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {mp4}", shell=True, capture_output=True, text=True).stdout)
n = int(subprocess.run(f"ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 {mp4}", shell=True, capture_output=True, text=True).stdout)
ts = [0, 1.2, 2.8, 4.4, 7.0, 9.2, 12.0, 16.5, (n - 1) / 30]
W, H = 360, 640; s = Image.new("RGB", (W * 5, (H + 50) * 2), "white"); f = ImageFont.truetype("fonts/Geist-Bold.ttf", 30)
for i, t in enumerate(ts):
    raw = subprocess.run(f"ffmpeg -v error -i {mp4} -vf select='eq(n\\,{round(t * 30)})' -vframes 1 -f image2 -c:v png -", shell=True, capture_output=True).stdout
    im = Image.open(io.BytesIO(raw)).resize((W, H)); x, y = (i % 5) * W, (i // 5) * (H + 50)
    s.paste(im, (x, y + 50)); ImageDraw.Draw(s).text((x + W / 2, y + 25), f"{t:.2f} s" + (" (último)" if i == 8 else ""), font=f, fill="black", anchor="mm")
s.save(out); print(dur, n)
