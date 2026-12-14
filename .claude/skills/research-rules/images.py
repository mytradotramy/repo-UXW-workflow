"""Lưu ảnh người dùng paste vào chat, và vẽ khung lên ảnh.

  python3 images.py save <thư-mục-lần> <tên-1> [tên-2 ...]
      Lấy N ảnh paste gần nhất trong session hiện tại (N = số tên), theo thứ tự paste.
      Ghi <tên>.png (ảnh gốc, không cắt).
  python3 images.py box <ảnh.png> x,y,w,h [x,y,w,h ...]
      Toạ độ là tỉ lệ 0–1 theo chiều rộng/cao ảnh. Ghi <ảnh>.box.png cạnh ảnh gốc.

ponytail: tìm ảnh trong file transcript mới nhất của project (cách Claude Code lưu hiện nay).
Claude Code đổi cách lưu thì `save` báo lỗi; khi đó nhờ người dùng kéo file vào thư mục.
"""
import base64, json, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def pasted_images():
    proj = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
    logs = sorted(proj.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if not logs:
        sys.exit(f"Không thấy transcript ở {proj}")
    imgs = []
    for line in logs[-1].open():
        try:
            m = json.loads(line)
        except ValueError:
            continue
        content = m.get("message", {}).get("content") if m.get("type") == "user" else None
        for b in content if isinstance(content, list) else []:
            if isinstance(b, dict) and b.get("type") == "image" and b.get("source", {}).get("type") == "base64":
                imgs.append(base64.b64decode(b["source"]["data"]))
    return imgs


def save(out_dir, names):
    imgs = pasted_images()
    if len(imgs) < len(names):
        sys.exit(f"Chỉ thấy {len(imgs)} ảnh paste, cần {len(names)}.")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, data in zip(names, imgs[-len(names):]):
        dst = out / f"{name}.png"
        if dst.exists():
            sys.exit(f"Đã có {dst}, không ghi đè.")
        with tempfile.NamedTemporaryFile() as tmp:
            tmp.write(data)
            tmp.flush()
            subprocess.run(["sips", "-s", "format", "png", tmp.name, "--out", str(dst)], check=True, capture_output=True)
        print(dst)


def box(img, rects):
    for r in rects:
        v = [float(n) for n in r.split(",")]
        assert len(v) == 4 and all(0 <= n <= 1 for n in v), f"Sai toạ độ: {r} (cần x,y,w,h trong 0–1)"
    src = Path(img)
    dst = src.with_name(src.stem + ".box.png")
    subprocess.run(["swift", str(HERE / "box.swift"), str(src), str(dst), *rects], check=True)
    print(dst)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["help"]
    if cmd == "save" and len(args) >= 2:
        save(args[0], args[1:])
    elif cmd == "box" and len(args) >= 2:
        box(args[0], args[1:])
    else:
        sys.exit(__doc__)
