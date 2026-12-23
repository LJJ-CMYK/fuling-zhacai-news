import subprocess, os, sys

ROOT = r"G:/大三课程/融合新闻创作/网页/2/榨菜新闻"
os.chdir(ROOT)
os.makedirs("video", exist_ok=True)

IMGS = [
    ("image/背景图片1.png", "北纬30° 涪陵山区的青菜头产地"),
    ("image/文稿1.png",     "三清三洗 三腌三榨"),
    ("image/step1.png",     "穿串 风脱水"),
    ("image/step2.png",     "三次腌制"),
    ("image/step3.png",     "压榨装坛"),
    ("image/社区-食材.png",  "从田头到餐桌"),
    ("image/文稿3.png",     "一碟小菜 百年风味"),
    ("image/根茎类.png",     "守正创新 走向世界"),
]
LOGO = "image/logo.png"

PER = 5.0      # 每段时长（秒）
XF = 1.0       # 转场时长
FPS = 25
D = int(PER * FPS)

inputs = []
for p, _ in IMGS:
    inputs += ["-i", p]
inputs += ["-i", LOGO]

parts = []
for i in range(len(IMGS)):
    parts.append(
        f"[{i}:v]scale=3200:-2,zoompan=z='min(zoom+0.0012,1.20)'"
        f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        f":d={D}:s=1280x720:fps={FPS},format=yuv420p,setsar=1[v{i}]"
    )

chain = "[v0]"
prev = "v0"
total = PER
for k in range(1, len(IMGS)):
    off = total - XF
    out = "xall" if k == len(IMGS) - 1 else f"x{k}"
    chain += f"[v{k}]xfade=transition=fade:duration={XF}:offset={off:.2f}[{out}]"
    if k != len(IMGS) - 1:
        chain += ";"
        chain = chain[:-1] + f";[{out}]"
    total = total + PER - XF

# 上面拼接逻辑简化重建，避免链式错误
chain = ""
cur = "v0"
total = PER
for k in range(1, len(IMGS)):
    off = total - XF
    out = "xall" if k == len(IMGS) - 1 else f"x{k}"
    chain += f"[{cur}][v{k}]xfade=transition=fade:duration={XF}:offset={off:.2f}[{out}];"
    cur = out
    total = total + PER - XF

fade_out = total - 2.0
chain += (
    f"[{len(IMGS)}:v]scale=110:-2,format=rgba[wm];"
    f"[{cur}][wm]overlay=W-w-22:H-h-18[vwm];"
    f"[vwm]fade=t=in:st=0:d=1,fade=t=out:st={fade_out:.2f}:d=2,format=yuv420p[vout]"
)

graph = ";".join(parts) + ";" + chain

cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
    "-filter_complex", graph,
    "-map", "[vout]",
    "-c:v", "libx264", "-preset", "medium", "-crf", "24",
    "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", "-an",
    "video/zhacai_duanpian.mp4",
]

print("total duration:", round(total, 2), "s")
r = subprocess.run(cmd)
sys.exit(r.returncode)
