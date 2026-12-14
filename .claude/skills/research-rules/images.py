"""Lưu ảnh người dùng paste vào chat, và vẽ khung lên ảnh.

  python3 images.py save <thư-mục-lần> <tên-1> [tên-2 ...]
      Lấy N ảnh paste gần nhất trong session hiện tại (N = số tên), theo thứ tự paste.
      Ghi <tên>.png: không cắt, thu nhỏ còn cao tối đa 720px, giữ tỉ lệ.
  python3 images.py blur <ảnh.png> x,y,w,h [x,y,w,h ...]
      Che mờ vùng có dữ liệu cá nhân. Ghi đè lên chính ảnh đó.
  python3 images.py box <ảnh.png> x,y,w,h [x,y,w,h ...]
      Vẽ khung đỏ, ghi đè lên chính ảnh đó. Chạy lại thì vẽ lại từ bản chưa khung.
  Toạ độ là tỉ lệ 0–1 theo chiều rộng/cao ảnh, gốc trên-trái.

ponytail: tìm ảnh trong file transcript mới nhất của project (cách Claude Code lưu hiện nay).
Claude Code đổi cách lưu thì `save` báo lỗi; khi đó nhờ người dùng kéo file vào thư mục.
"""
import base64, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MAX_H = 720
RAW = Path(tempfile.gettempdir()) / "uxw-raw"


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
        h = int(subprocess.run(["sips", "-g", "pixelHeight", str(dst)], check=True, capture_output=True, text=True).stdout.split()[-1])
        if h > MAX_H:
            subprocess.run(["sips", "--resampleHeight", str(MAX_H), str(dst)], check=True, capture_output=True)
        (RAW / str(dst.resolve()).lstrip("/")).unlink(missing_ok=True)
        print(dst)


def draw(mode, img, rects):
    for r in rects:
        v = [float(n) for n in r.split(",")]
        assert len(v) == 4 and all(0 <= n <= 1 for n in v), f"Sai toạ độ: {r} (cần x,y,w,h trong 0–1)"
    dst = Path(img).resolve()
    # Bản chưa khung để ngoài repo, nên vẽ lại nhiều lần vẫn đè lên ảnh sạch.
    # ponytail: /tmp mất khi khởi động lại máy; khi đó xóa ảnh, chạy lại save + blur rồi box.
    raw = RAW / str(dst).lstrip("/")
    src = dst
    if mode == "blur":
        raw.unlink(missing_ok=True)
    elif mode == "box":
        src = raw
        if not raw.exists():
            raw.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(dst, raw)
    subprocess.run(["swift", str(HERE / "box.swift"), mode, str(src), str(dst), *rects], check=True)
    print(dst)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["help"]
    if cmd == "save" and len(args) >= 2:
        save(args[0], args[1:])
    elif cmd in ("box", "blur") and len(args) >= 2:
        draw(cmd, args[0], args[1:])
    else:
        sys.exit(__doc__)
