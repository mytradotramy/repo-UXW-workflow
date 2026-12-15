"""Sinh platform (HTML tĩnh, chỉ đọc) từ dữ liệu trong repo.

    python3 platform/build.py

Đọc rules/, products/, outputs/, hai file required-info.yaml và evals.yaml (chỉ phần tóm tắt),
điền vào platform/template.html, ghi ra platform/dist/. Không sửa tay dist/: chạy lại script.
Chỉ dùng thư viện chuẩn của Python 3 (không cần cài gì).
"""
import hashlib
import html
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "platform"
DIST = HERE / "dist"
RID = r"[GDP](?:-[A-Z]+)?-\d{3}"  # G-001, D-SOC-001, P-ZALO-001

PAGES = [  # thứ tự = thứ tự làm việc: (file, số bước, tên)
    ("index.html", "", "Cách dùng"),
    ("san-pham.html", "1", "Sản phẩm"),
    ("research.html", "2", "Research"),
    ("nguyen-tac.html", "3", "Luật"),
    ("ket-qua.html", "4", "Copy đã viết"),
]


def read(p):
    return Path(p).read_text(encoding="utf-8")


def esc(s):
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- YAML (tập con)
# Đủ cho catalog.yaml và required-info.yaml: map lồng nhau, list "- x", list [a, b], comment "#".

def yaml_load(text):
    rows = []
    for raw in text.split("\n"):
        if raw.strip().startswith("#"):
            continue
        line = re.sub(r"\s#.*$", "", raw) if not re.search(r"['\"]", raw) else raw
        if line.strip():
            rows.append((len(line) - len(line.lstrip()), line.strip()))

    def scalar(v):
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            return [scalar(x) for x in v[1:-1].split(",") if x.strip()]
        if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
            return v[1:-1]
        return v

    def block(i, ind):
        if rows[i][1].startswith("- "):
            out = []
            while i < len(rows) and rows[i][0] == ind and rows[i][1].startswith("-"):
                out.append(scalar(rows[i][1][1:]))
                i += 1
            return out, i
        out = {}
        while i < len(rows) and rows[i][0] == ind:
            key, _, val = rows[i][1].partition(":")
            i += 1
            if val.strip() in ("", ">", ">-", "|"):
                if i < len(rows) and rows[i][0] > ind:
                    if val.strip() in (">", ">-", "|"):
                        parts = []
                        child_ind = rows[i][0]
                        while i < len(rows) and rows[i][0] >= child_ind:
                            parts.append(rows[i][1])
                            i += 1
                        out[key.strip()] = " ".join(parts)
                    else:
                        out[key.strip()], i = block(i, rows[i][0])
                else:
                    out[key.strip()] = None
            else:
                out[key.strip()] = scalar(val)
        return out, i

    return block(0, rows[0][0])[0] if rows else {}


# ---------------------------------------------------------------- Markdown (tập con)

def link_target(href, product=None):
    """Đổi link .md trong repo thành link trong platform."""
    if href.startswith(("http://", "https://", "mailto:")):
        return href, True
    path, _, frag = href.partition("#")
    name = path.split("/")[-1]
    m = re.search(r"products/([^/]+)/", path)
    prod = m.group(1) if m else product
    if name == "research.md" or (not path and product and frag.startswith(("r-", "lan-"))):
        return f"research.html#{prod}-{frag}" if frag else f"research.html#{prod}", False
    if name in ("general.md", "rules.md") or "/domains/" in path or (path.endswith(".md") and "rules/" in path):
        return (f"nguyen-tac.html#{frag}" if frag else "nguyen-tac.html"), False
    if path.endswith(".md") and "outputs" not in path and name not in ("profile.md", "voice.md", "glossary.md"):
        # link giữa hai file output cùng sản phẩm
        return f"ket-qua.html#{prod}-{name[:-3]}", False
    if name in ("profile.md", "voice.md", "glossary.md", "catalog.yaml"):
        return f"san-pham.html#{prod}", False
    return href, False


def inline(text, product=None, code_hook=None):
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    t = re.sub(r"`([^`]+)`", keep_code, text)
    anchors = []

    def keep_anchor(m):
        anchors.append(m.group(1))
        return f"\x01{len(anchors) - 1}\x01"

    t = re.sub(r'<a id="([^"]+)"></a>', keep_anchor, t)
    t = esc(t)

    def link(m):
        label, href = m.group(1), html.unescape(m.group(2))
        url, ext = link_target(href, product)
        extra = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{esc(url)}"{extra}>{label}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\[locked\]", '<span class="chip locked">🔒 locked</span>', t)
    t = re.sub(r"\x01(\d+)\x01", lambda m: f'<a class="anchor" id="{esc(prefix_id(anchors[int(m.group(1))], product))}"></a>', t)

    def put_code(m):
        c = codes[int(m.group(1))]
        if code_hook:
            r = code_hook(c)
            if r:
                return r
        return f"<code>{esc(c)}</code>"

    return re.sub(r"\x00(\d+)\x00", put_code, t)


_ID_PREFIX = {}


def prefix_id(aid, product):
    pre = _ID_PREFIX.get("research")
    return f"{pre}-{aid}" if pre else aid


def md(text, product=None, code_hook=None, shift=1):
    lines = text.split("\n")
    out, i, n = [], 0, len(lines)
    il = lambda s: inline(s, product, code_hook)
    is_list = lambda s: re.match(r"^(\s*)([-*]|\d+\.)\s+", s)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or s == "---":
            if s == "---":
                out.append("<hr>")
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            lv = min(len(m.group(1)) + shift, 6)
            out.append(f"<h{lv}>{il(m.group(2))}</h{lv}>")
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            while j < n and not lines[j].strip().startswith("```"):
                j += 1
            out.append("<pre>" + esc("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\|\s*:?-", lines[i + 1].strip()):
            head = [c.strip() for c in s.strip("|").split("|")]
            rows = []
            j = i + 2
            while j < n and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            th = "".join(f"<th>{il(c)}</th>" for c in head)
            tb = "".join("<tr>" + "".join(f"<td>{il(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            i = j
            continue
        if is_list(line):
            items = []
            while i < n and (is_list(lines[i]) or (lines[i].startswith("  ") and lines[i].strip() and items)):
                lm = is_list(lines[i])
                if lm:
                    items.append([len(lm.group(1)), lines[i][lm.end():], lm.group(2)[0].isdigit()])
                else:
                    items[-1][1] += " " + lines[i].strip()
                i += 1
            out.append(render_list(items, il))
            continue
        dm = re.match(r"^<details>\s*<summary>(.*?)</summary>$", s)
        if dm:
            out.append(f'<details class="sub"><summary>{il(dm.group(1))}</summary>')
            i += 1
            continue
        if s == "</details>":
            out.append("</details>")
            i += 1
            continue
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote>{il(' '.join(buf))}</blockquote>")
            continue
        buf = [s]  # luôn lấy dòng đầu, tránh lặp vô hạn với dòng "|" lẻ không thành bảng
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,6}\s|```|\||>|---$|</?details)", lines[i].strip()) and not is_list(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{'<br>'.join(il(b) for b in buf)}</p>")
    return "\n".join(out)


def render_list(items, il):
    html_out, stack = [], []
    for ind, text, ordered in items:
        tag = "ol" if ordered else "ul"
        if not stack or ind > stack[-1][0]:
            html_out.append(f"<{tag}>")
            stack.append((ind, tag))
        else:
            while stack and ind < stack[-1][0]:
                html_out.append(f"</li></{stack.pop()[1]}>")
            html_out.append("</li>")
        html_out.append(f"<li>{il(text)}")
    while stack:
        html_out.append(f"</li></{stack.pop()[1]}>")
    return "".join(html_out)


# ---------------------------------------------------------------- Đọc dữ liệu

def parse_rules(path, tier, scope):
    text = read(path)
    title = (re.search(r"^#\s+(.+)$", text, re.M) or [None, path.stem])[1]
    first = re.search(r"^##\s", text, re.M)
    intro = text[text.index("\n") + 1:first.start()] if first else ""
    if "<a id=" in intro:  # file không có nhóm ##: intro dừng ở luật đầu tiên
        intro = intro[:intro.index("###")]
    rules, group = [], ""
    blocks = re.split(r"^(#{2,3}\s.*)$", text, flags=re.M)
    for k in range(1, len(blocks), 2):
        head, body = blocks[k].strip(), blocks[k + 1]
        m = re.match(r'^###\s+<a id="([^"]+)"></a>\s*(' + RID + r")\s+(.*)$", head)
        if head.startswith("## "):
            group = head[3:].strip()
            continue
        if not m:
            continue
        body = re.split(r"^---\s*$|^## Checklist", body, flags=re.M)[0].strip()
        name = m.group(3)
        rules.append({
            "anchor": m.group(1), "id": m.group(2), "tier": tier, "scope": scope, "group": group,
            "locked": "[locked]" in name, "name": name.replace("[locked]", "").strip(),
            "lang": re.findall(r"`lang:\s*([^`]+)`", body) or ["all"],
            "overrides": re.findall(r"Ghi đè:?\s*(" + RID + ")", body),
            "extends": re.findall(RID, " ".join(re.findall(r"Mở rộng ([^.]*)", body))),
            "body": re.sub(r"^`lang:[^`]*`\s*$", "", body, flags=re.M).strip(),
        })
    return {"title": title, "intro": intro.strip(), "rules": rules, "path": path, "tier": tier, "scope": scope}


def field(text, label):
    m = re.search(r"\*\*" + label + r":\*\*\s*(.+)", text)
    return m.group(1).strip().strip("`") if m else ""


def load_products():
    out = []
    for d in sorted((ROOT / "products").iterdir()):
        if not (d / "profile.md").exists():
            continue
        prof = read(d / "profile.md")
        p = {
            "slug": d.name, "dir": d,
            "name": field(prof, "Tên") or d.name,
            "prefix": field(prof, "Mã luật"),
            "domain": field(prof, "Domain"),
            "type": field(prof, "Loại"),
            "files": {f: read(d / f) if (d / f).exists() else "" for f in
                      ["profile.md", "voice.md", "glossary.md", "rules.md", "catalog.yaml", "research.md"]},
        }
        p["catalog"] = yaml_load(p["files"]["catalog.yaml"]) if p["files"]["catalog.yaml"] else {}
        p["rules"] = parse_rules(d / "rules.md", "product", p["slug"]) if (d / "rules.md").exists() else None
        out.append(p)
    return out


def section(text, heading):
    m = re.search(r"^#+\s+" + heading + r".*$", text, re.M | re.I)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^#{1,%d}\s" % len(m.group(0).split()[0]), rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def filled(s):
    return bool(s and s.strip() and not re.search(r"\{[^}]+\}", s) and s.strip() != "Chưa có.")


def completeness(p, req):
    """So products/{x}/ với setup-new-product/required-info.yaml. Trả về [(file, field, required, ok)]."""
    f = p["files"]
    prof, voice, glos = f["profile.md"], f["voice.md"], f["glossary.md"]
    rows = [r for r in re.findall(r"^\|(.+)\|\s*$", glos, re.M)[2:]]
    cat = p["catalog"]
    checks = {
        ("profile.md", "name"): filled(field(prof, "Tên")),
        ("profile.md", "rule_prefix"): filled(field(prof, "Mã luật")),
        ("profile.md", "domain"): filled(field(prof, "Domain")),
        ("profile.md", "type"): filled(field(prof, "Loại")),
        ("profile.md", "persona"): filled(section(prof, "Persona")),
        ("profile.md", "values"): filled(section(prof, "Giá trị")),
        ("profile.md", "competitors"): filled(section(prof, "Competitor")),
        ("profile.md", "direction"): filled(section(prof, "Định hướng")),
        ("profile.md", "sources"): bool(re.search(r"^Nguồn:\s*[^{\s]", prof, re.M)),
        ("voice.md", "personality"): filled(section(voice, "Tính cách")),
        ("voice.md", "formality"): bool(re.search(r"thân mật:\*\*\s*[^{]", voice, re.I)),
        ("voice.md", "humor"): bool(re.search(r"hài hước:\*\*\s*[^{]", voice, re.I)),
        ("voice.md", "never_say"): filled(section(voice, "Tuyệt đối không")),
        ("voice.md", "vi_address"): filled(section(voice, "vi")),
        ("voice.md", "en_address"): filled(section(voice, "en")),
        ("glossary.md", "terms"): len(rows) >= 5,
        ("glossary.md", "banned_terms"): any(r.split("|")[-1].strip() for r in rows),
        ("rules.md", "known_rules"): bool(p["rules"] and p["rules"]["rules"]),
        ("catalog.yaml", "features"): bool(cat.get("features")),
        ("catalog.yaml", "components"): bool(cat.get("components")),
        ("catalog.yaml", "states"): bool(cat.get("states")),
    }
    out = []
    for fname, fields in req.items():
        for key, spec in (fields or {}).items():
            spec = spec or {}
            out.append((fname, key, str(spec.get("required", "")).lower() == "true", checks.get((fname, key), False), spec.get("ask", "")))
    return out


def parse_output(path, product):
    text = read(path)
    t = re.search(r"^#\s+(.+)$", text, re.M)
    comp, _, name = (t.group(1) if t else path.stem).partition(" — ")
    meta = {k: (re.search(r"^" + k + r":\s*(.+)$", text, re.M) or [None, ""])[1].strip()
            for k in ("Yêu cầu", "Tính năng", "Trạng thái", "Ý định")}
    parts = re.split(r"^##\s+(.+)$", text, flags=re.M)
    secs = {parts[k].strip().lower(): parts[k + 1] for k in range(1, len(parts), 2)}
    notes = []

    def fields(block):
        block = block or ""
        g = re.search(r"^Ghi chú:?", block, re.M)
        if g:
            notes.append(block[g.end():].strip())
            block = block[:g.start()]
        out = []
        for line in block.strip().split("\n"):
            m = re.match(r"^([^\-\s][^:]{0,40}):\s*(.*)$", line)
            if m and not line.startswith("    "):
                out.append([m.group(1).strip(), m.group(2).strip()])
            elif out:
                out[-1][1] += "\n" + line
            elif line.strip():
                out.append(["", line.strip()])
        return [(k, v.strip()) for k, v in out]

    vi, en = fields(secs.get("vi")), fields(secs.get("en"))
    applied = []
    for line in (secs.get("luật đã áp dụng") or "").split("\n"):
        ids = re.findall(r"\[(" + RID + r")\]", line)
        if ids:
            summary = re.sub(r"^.*\]\([^)]*\)\s*", "", line).strip()
            applied.append({"ids": ids, "locked": "[locked]" in line, "summary": summary.replace("[locked]", "").strip()})
    return {"slug": path.stem, "product": product, "component": comp.strip(), "name": name.strip() or comp,
            "meta": meta, "vi": vi, "en": en, "notes": "\n".join(n for n in notes if n), "applied": applied}


def eval_summary():
    p = ROOT / "evals.yaml"
    if not p.exists():
        return None
    t = read(p)
    runs = list(re.finditer(r"^  - run:\s*(\d+)", t, re.M))
    cases = len(re.findall(r"^  - id:\s*E\d+", t, re.M))
    if not runs:
        return {"cases": cases, "runs": 0}
    last = t[runs[-1].start():]
    lines = re.findall(r"^      (\w+):\s*(checks .+)$", last, re.M)
    label = (re.search(r"^    label:\s*(.+)$", last, re.M) or [None, ""])[1]
    date = (re.search(r"^    date:\s*(.+)$", last, re.M) or [None, ""])[1]
    return {"cases": cases, "runs": len(runs), "last": runs[-1].group(1), "label": label, "date": date, "lines": lines}


# ---------------------------------------------------------------- Nhãn tiếng Việt cho người không rành kỹ thuật

DOMAIN_VI = {"finance": "Tài chính", "social": "Nhắn tin & mạng xã hội"}
COMP_VI = {"dialog": "Hộp thoại", "bottom-sheet": "Bottom sheet", "toast": "Toast", "banner": "Banner",
           "inline-error": "Lỗi tại chỗ", "empty-state": "Màn trống", "empty state": "Màn trống", "button": "Nút",
           "placeholder": "Chữ gợi ý trong ô nhập", "push-notification": "Thông báo đẩy", "push": "Thông báo đẩy",
           "full-screen": "Toàn màn hình"}
STATE_VI = {"default": "Bình thường", "empty": "Chưa có dữ liệu", "loading": "Đang tải", "success": "Thành công",
            "error": "Lỗi", "offline": "Mất mạng / mạng yếu", "confirm": "Cần xác nhận", "pending": "Đang xử lý"}
LANG_VI = {"all": "Cả vi + en", "vi": "Chỉ bản vi", "en": "Chỉ bản en"}
TIER = {"general": ("Chung", "t-general"), "domain": ("Lĩnh vực", "t-domain"), "product": ("Riêng sản phẩm", "t-product")}
PNAME = {}       # slug sản phẩm -> tên hiển thị
RULE_NAMES = {}  # G-003 -> tên luật
OUT_NAMES = {}   # (sản phẩm, slug output) -> tên màn


def cap(s):
    return s[:1].upper() + s[1:] if s else s


def dom_vi(d):
    return DOMAIN_VI.get(d, d)


def comp_vi(c):
    return COMP_VI.get(c.strip().lower(), c)


def state_vi(s):
    k = (s.split() or [""])[0].lower()
    return STATE_VI.get(k, s)


def strip_h1(text):
    return re.sub(r"^#\s.*\n", "", text, count=1)


def cmd(text):
    return (f'<div class="cmd"><span>“{esc(text)}”</span>'
            f'<button type="button" class="copy" data-copy="{esc(text)}">Sao chép</button></div>')


def do_box(items):
    rows = "".join(f'<div class="do-row"><p>{esc(label)}</p>{cmd(c)}</div>' for label, c in items)
    return (f'<section class="card do"><p class="eyebrow">Làm trong Claude Code</p>'
            f'<h3>Gõ vào ô chat của Claude Code</h3>{rows}</section>')


def research_counts(text):
    """(số luật đề xuất, đã duyệt, còn chờ) đọc từ research.md."""
    proposals = len(re.findall(r'^#### <a id="r-\d+"', text, re.M))
    ok = wait = 0
    for line in text.split("\n"):
        if line.startswith("| ["):
            c = [x.strip() for x in line.split("|")]
            try:
                ok += int(c[5])
                wait += int(c[6])
            except (IndexError, ValueError):
                pass
    return proposals, ok, wait


# ---------------------------------------------------------------- Render

def tier_chip(r):
    label, cls = TIER[r["tier"]]
    if r["tier"] == "domain":
        label = f"{label}: {dom_vi(r['scope'])}"
    elif r["tier"] == "product":
        label = f"Riêng {PNAME.get(r['scope'], r['scope'])}"
    return f'<span class="chip {cls}">{esc(label)}</span>'


def file_title(f):
    if f["tier"] == "general":
        return "Luật chung"
    if f["tier"] == "domain":
        return f"Lĩnh vực: {dom_vi(f['scope'])}"
    return f"Luật riêng {PNAME.get(f['scope'], f['scope'])}"


TIER_DESC = {
    "general": "Áp dụng cho mọi sản phẩm.",
    "domain": "Áp dụng cho các sản phẩm cùng lĩnh vực. Thêm vào hoặc thay luật chung thường, không thay được luật 🔒.",
    "product": "Chỉ áp dụng cho một sản phẩm, ưu tiên cao nhất. Chỉ gồm luật bạn đã duyệt.",
}


def rule_body(body):
    body = re.sub(r"`lang:\s*(\w+)`", lambda m: "**" + LANG_VI.get(m.group(1), m.group(1)) + "**", body)
    return plain_files(body)


def rule_card(r, id_prefix="", overridden_by=None):
    chips = [tier_chip(r)]
    if r["locked"]:
        chips.append('<span class="chip locked">🔒 Không đổi được</span>')
    chips += [f'<span class="chip lang">{esc(LANG_VI.get(l.strip(), l))}</span>' for l in r["lang"]]
    rel = [f'<a class="chip rel" href="#{id_prefix}{o.lower()}">Thay cho {o}</a>' for o in r["overrides"]]
    rel += [f'<a class="chip rel soft" href="#{id_prefix}{e.lower()}">Bổ sung cho {e}</a>' for e in sorted(set(r["extends"]))]
    over = ""
    cls = "rule"
    if overridden_by:
        cls += " overridden"
        over = '<p class="over">Đã được thay bởi ' + ", ".join(f'<a href="#{id_prefix}{x.lower()}">{x}</a>' for x in overridden_by) + "</p>"
    q = f'{r["id"]} {r["name"]} {r["body"]}'
    return (f'<details class="{cls}" id="{id_prefix}{r["anchor"]}" data-q="{esc(q)}">'
            f'<summary><span class="rid">{r["id"]}</span><span class="rname"><b>{esc(r["name"])}</b>'
            f'<span class="chips">{"".join(chips)}</span></span></summary>'
            f'<div class="rule-body">{over}{f"<div class=chips>{chr(10).join(rel)}</div>" if rel else ""}'
            f'<div class="md">{md(rule_body(r["body"]), r["scope"] if r["tier"] == "product" else None, shift=3)}</div></div></details>')


def rule_groups(rules, render):
    """Gom luật theo nhóm (## trong file), mỗi nhóm một khối để ô tìm kiếm ẩn được cả nhóm."""
    out, group, buf = [], None, []

    def flush():
        if buf:
            title = "🔒 Không đổi được" if group and "locked" in group.lower() else group
            out.append('<div class="grp">' + (f'<h3 class="group">{esc(title)}</h3>' if title else "") + "".join(buf) + "</div>")

    for r in rules:
        if r["group"] != group:
            flush()
            group, buf = r["group"], []
        buf.append(render(r))
    flush()
    return "".join(out)


def picker(panes_id, items):
    """Thẻ to cho từng lựa chọn; bấm thẻ mới mở phần chi tiết. items: (pane_id, nội dung thẻ, nội dung phần mở)."""
    cards = "".join(
        f'<a class="card pick" href="#{pid}" data-pick="{pid}" aria-expanded="false" aria-controls="{pid}">{inner}'
        f'<span class="pick-cta"><span class="c-open">Xem chi tiết ↓</span><span class="c-close">Thu gọn ↑</span></span></a>'
        for pid, inner, _, _ in items)
    panes = "".join(
        f'<section class="pane" id="{pid}" hidden><h2 class="pane-title">{esc(title)}</h2>{body}'
        f'<button type="button" class="pill unpick" data-unpick>Thu gọn ↑</button></section>'
        for pid, _, body, title in items)
    return f'<div class="picker" data-picker="{panes_id}">{cards}</div><div class="panes" id="{panes_id}">{panes}</div>'


def mini(pairs):
    return '<div class="mini">' + "".join(f'<span><b>{n}</b>{esc(label)}</span>' for n, label in pairs) + "</div>"


def search_bar(scope):
    return (f'<div class="toolbar"><input type="search" class="search" data-search="{scope}" '
            f'placeholder="Tìm luật: nút, lỗi, xóa, G-003…" aria-label="Tìm luật"><span class="search-n" aria-live="polite"></span></div>')


def page_rules(general, domains, products):
    n_lock = sum(1 for r in general["rules"] if r["locked"])
    n_dom = sum(len(d["rules"]) for d in domains)
    lock_names = [r["name"] for r in general["rules"] if r["locked"]][:2]
    out = [hero("Luật", "Ba tầng luật, một thứ tự ưu tiên",
                "Luật là những điều Claude phải theo khi viết copy. Có ba tầng: chung cho mọi sản phẩm, theo lĩnh vực, "
                "và riêng từng sản phẩm. Chọn một thẻ bên dưới để xem luật.", blob="a")]
    ex_prod = PNAME.get("zalo") or (products[0]["name"] if products else "sản phẩm")
    out.append(f'''
<section class="card layers">
  <div class="layer-stack">
    <div class="layer l-product"><b>Riêng sản phẩm</b><span>{" · ".join(esc(p["name"]) for p in products)}</span><em>Ưu tiên cao nhất</em></div>
    <div class="layer l-domain"><b>Theo lĩnh vực</b><span>{" · ".join(esc(dom_vi(d["scope"])) for d in domains)}</span></div>
    <div class="layer l-general"><b>Chung</b><span>Mọi sản phẩm</span><em>Nền</em></div>
  </div>
  <div class="layer-notes">
    <p class="eyebrow">Đọc thế nào</p>
    <p><b>Khi hai tầng nói khác nhau, tầng trên thắng.</b> Ví dụ minh họa: luật chung cho phép nút chỉ có động từ ("Xóa").
    Nếu {esc(ex_prod)} có luật riêng "nút luôn kèm đối tượng" ("Xóa ảnh"), Claude sẽ theo luật riêng khi viết cho {esc(ex_prod)}.</p>
    <p><b>🔒 {n_lock} luật không đổi được</b> luôn thắng, không tầng nào thay được. Ví dụ: {esc(", ".join(f"“{n}”" for n in lock_names))}.</p>
    <p>Luật tầng trên luôn ghi rõ nó thay cho luật nào, nên không có mâu thuẫn ngầm.</p>
  </div>
</section>''')

    items = []
    files = [general] + domains + [p["rules"] for p in products if p["rules"]]
    body = [search_bar("rules-all"), '<div class="toc">' + "".join(
        f'<a class="toc-item" href="#file-{esc(f["scope"])}">{tier_chip({"tier": f["tier"], "scope": f["scope"]})}'
        f'<span>{esc(file_title(f))}</span><b>{len(f["rules"])} <small>luật</small></b></a>' for f in files) + "</div>"]
    for f in files:
        body.append(f'<div class="file" id="file-{esc(f["scope"])}"><p class="eyebrow">{TIER[f["tier"]][0]}</p>'
                    f'<h2>{esc(file_title(f))}</h2><p class="intro">{esc(TIER_DESC[f["tier"]])}</p>')
        if f["rules"]:
            body.append(rule_groups(f["rules"], rule_card))
        else:
            name = PNAME.get(f["scope"], f["scope"])
            body.append(f'<p class="muted">Chưa có luật riêng. Muốn thêm: gõ “Research luật cho {esc(name)}” rồi duyệt luật đề xuất, '
                        f'hoặc gõ “Thêm luật cho {esc(name)}: …”.</p>')
        body.append("</div>")
    items.append(("rules-all",
                  '<p class="eyebrow">Mọi sản phẩm</p><h3>Tất cả luật</h3>'
                  '<p class="muted">Cả ba tầng, xếp theo file: chung, từng lĩnh vực, riêng từng sản phẩm.</p>'
                  + mini([(len(general["rules"]), "luật chung"), (n_dom, "luật lĩnh vực"), (n_lock, "🔒 không đổi được")]),
                  "".join(body), "Tất cả luật"))

    for p in products:
        dom = next((d for d in domains if d["scope"] == p["domain"]), None)
        layers = [general["rules"], dom["rules"] if dom else [], p["rules"]["rules"] if p["rules"] else []]
        allr = [r for layer in layers for r in layer]
        over = {}
        for r in allr:
            for o in r["overrides"]:
                over.setdefault(o, []).append(r["id"])
        pre = f'{p["slug"]}-'
        locked = [r for r in allr if r["locked"]]
        normal = [r for r in allr if not r["locked"]]
        pid = f'rules-{p["slug"]}'
        card = (f'<p class="eyebrow">Lĩnh vực · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3>'
                f'<p class="muted">Các luật Claude theo khi viết cho {esc(p["name"])}: chung + lĩnh vực + riêng.</p>'
                + mini([(len(allr), "luật đang dùng"), (len(layers[2]), "luật riêng"), (len(over), "luật bị thay")]))
        pane = (search_bar(pid) +
                f'<div class="stats small">'
                f'<div class="stat"><b>{len(layers[0])}</b><span>chung</span></div>'
                f'<div class="stat"><b>{len(layers[1])}</b><span>lĩnh vực {esc(dom_vi(p["domain"]))}</span></div>'
                f'<div class="stat"><b>{len(layers[2])}</b><span>riêng {esc(p["name"])}</span></div>'
                f'<div class="stat"><b>{len(over)}</b><span>luật đã bị thay</span></div></div>'
                '<div class="grp"><h3 class="group">🔒 Không đổi được — luôn thắng</h3>' + "".join(rule_card(r, pre) for r in locked) + "</div>"
                '<div class="grp"><h3 class="group">Luật thường — tầng sau thắng tầng trước: chung → lĩnh vực → sản phẩm</h3>'
                + "".join(rule_card(r, pre, over.get(r["id"])) for r in normal) + "</div>")
        items.append((pid, card, pane, f'Luật {p["name"]} đang dùng'))
    out.append(picker("rule-panes", items))
    ex = products[0]["name"] if products else "Zalo"
    out.append(do_box([("Thêm luật riêng cho một sản phẩm", f"Thêm luật cho {ex}: nút tối đa 2 từ"),
                       ("Hỏi vì sao có một luật", "Giải thích luật G-007 bằng ví dụ")]))
    return "\n".join(out)


def copy_mock(vi, en, product_name):
    """Một khung copy, chuyển qua lại bản vi / en bằng nút VI | EN."""
    seg = ('<div class="seg" role="group" aria-label="Ngôn ngữ">'
           '<button type="button" data-l="vi" aria-pressed="true">VI</button>'
           '<button type="button" data-l="en" aria-pressed="false">EN</button></div>')
    return (f'<div class="mock" data-lang="vi"><div class="mock-top"><span>{esc(product_name)}</span>{seg}</div>'
            f'<div class="mock-pane" data-pane="vi" lang="vi">{copy_pane(vi)}</div>'
            f'<div class="mock-pane" data-pane="en" lang="en" hidden>{copy_pane(en)}</div></div>')


def copy_pane(fields):
    title = body = buttons = None
    rest = []
    for k, v in fields:
        kl = k.lower()
        if kl in ("tiêu đề", "title"):
            title = v
        elif kl.startswith(("nội dung", "body")):
            body = (body + "\n\n" if body else "") + v
        elif kl.startswith(("nút", "buttons", "button")):
            buttons = v
        else:
            rest.append((k, v))
    h = []
    if title:
        h.append(f'<p class="mock-title">{esc(title)}</p>')
    if body:
        h.append(f'<div class="mock-body">{md(body, shift=4)}</div>')
    for k, v in rest:
        h.append(f'<p class="mock-extra"><span>{esc(k)}</span>{esc(v)}</p>')
    if buttons:
        bs = [b.strip() for b in re.split(r"\s*[|·]\s*", buttons) if b.strip()]
        h.append('<div class="mock-btns">' + "".join(
            f'<span class="btn {"primary" if i == 0 else ""}">{esc(b)}</span>' for i, b in enumerate(bs)) + "</div>")
    return "".join(h)


LOCK_ICON = ('<svg class="lk" role="img" aria-label="không đổi được" viewBox="0 0 16 16" width="12" height="12">'
             '<title>Luật không đổi được, không tầng nào thay được</title>'
             '<rect x="3" y="7" width="10" height="7.5" rx="1.8" fill="currentColor"/>'
             '<path d="M5.2 7V5a2.8 2.8 0 0 1 5.6 0v2" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')


def applied_list(o, collapsed=False):
    items = []
    for a in o["applied"]:
        for rid in a["ids"]:
            name = RULE_NAMES.get(rid) or a["summary"]
            items.append(f'<li><a href="nguyen-tac.html#{rid.lower()}">{rid}</a>{LOCK_ICON if a["locked"] else ""}'
                         f'<span>{esc(name)}</span></li>')
    if not items:
        return ""
    ul = f'<ul class="applied">{"".join(items)}</ul>'
    if collapsed:
        return f'<details class="applied-d"><summary>Luật đã theo ({len(items)})</summary>{ul}</details>'
    return f'<p class="eyebrow mt">Luật đã theo ({len(items)})</p>{ul}'


def request_of(o, pname):
    if o["meta"].get("Yêu cầu"):
        return o["meta"]["Yêu cầu"], "Câu đã gõ trong Claude Code"
    name = o["name"][:1].lower() + o["name"][1:]
    return f"Viết copy {comp_vi(o['component']).lower()} {name} cho {pname}", "Gõ câu này để viết màn tương tự"


def plain_notes(text, product):
    """Ghi chú viết cho agent: đổi tên file thành chữ thường."""
    def out_link(m):
        name = OUT_NAMES.get((product, m.group(1)))
        return f"[{name}](" if name else m.group(0)
    text = re.sub(r"\[([\w-]+)\.md\]\(", out_link, text)
    return plain_files(re.sub(r"\bbehavior\b", "hành vi đã xác nhận", text))


def plain_files(text):
    """Đổi đường dẫn file của sản phẩm thành chữ thường (giọng văn, bảng thuật ngữ…)."""
    pre = r"`?(?:products/[\w{}-]+/)?"
    for f, word in (("voice\\.md", "giọng văn"), ("glossary(?:\\.md)?", "bảng thuật ngữ"),
                    ("catalog(?:\\.yaml)?", "danh mục màn hình")):
        text = re.sub(pre + f + r"`?", word, text)
    return text


def output_card(o, pname):
    st = o["meta"].get("Trạng thái", "")
    meta = " · ".join(x for x in (comp_vi(o["component"]), state_vi(st) if st else "") if x)
    intent = f'<p class="intent"><span>Người dùng đang ở đâu, cần gì</span>{esc(cap(o["meta"]["Ý định"]))}</p>' if o["meta"]["Ý định"] else ""
    req, req_label = request_of(o, pname)
    notes = (f'<details><summary>Vì sao viết vậy</summary><div class="md">{md(plain_notes(o["notes"], o["product"]), o["product"], shift=4)}</div></details>'
             if o["notes"] else "")
    return (f'<article class="card out" id="{o["product"]}-{o["slug"]}">'
            f'<header><p class="eyebrow">{esc(pname)} · {esc(meta)}</p><h3>{esc(o["name"])}</h3></header>'
            f'<p class="eyebrow mt">{req_label}</p>{cmd(req)}{intent}'
            f'<div class="pair">{copy_mock(o["vi"], o["en"], pname)}</div>'
            f'{applied_list(o)}{notes}</article>')


def page_results(outputs, products):
    by_slug = {}
    for o in outputs:
        by_slug.setdefault(o["slug"], []).append(o)
    shared = {s: os_ for s, os_ in by_slug.items() if len({o["product"] for o in os_}) > 1}
    out = [hero("Copy đã viết", "Cùng một màn, hai giọng khác nhau",
                "Mỗi màn có bản tiếng Việt và tiếng Anh, câu đã gõ để tạo ra nó, và các luật Claude đã theo. "
                "Chọn một thẻ bên dưới để xem.", blob="b")]
    items = []
    if shared:
        secs = []
        for slug, os_ in sorted(shared.items()):
            head = os_[0]
            cols = "".join(
                f'<div class="cmp-col"><p class="eyebrow">{esc(PNAME.get(o["product"], o["product"]))}</p>'
                f'{copy_mock(o["vi"], o["en"], PNAME.get(o["product"]))}{applied_list(o, collapsed=True)}'
                f'<a class="more" href="#{o["product"]}-{o["slug"]}">Xem chi tiết →</a></div>' for o in os_)
            secs.append(f'<section class="card compare"><p class="eyebrow">So sánh · {esc(comp_vi(head["component"]))}</p>'
                        f'<h2>{esc(head["name"])}</h2><p class="muted">Cùng một yêu cầu, viết cho {len(os_)} sản phẩm. '
                        f'Khác nhau vì mỗi sản phẩm có giọng văn và luật riêng.</p>'
                        f'<div class="cmp-grid">{cols}</div></section>')
        names = sorted({PNAME.get(o["product"], o["product"]) for os_ in shared.values() for o in os_})
        items.append(("out-compare",
                      f'<p class="eyebrow">So sánh</p><h3>Cùng màn, khác sản phẩm</h3>'
                      f'<p class="muted">Đặt cạnh nhau để thấy giọng văn của {esc(" và ".join(names))} khác nhau thế nào.</p>'
                      + mini([(len(shared), "màn so sánh")])
                      + '<ul class="pick-list">' + "".join(f"<li>{esc(os_[0]['name'])}</li>" for os_ in shared.values()) + "</ul>",
                      "".join(secs), "So sánh: cùng màn, khác sản phẩm"))
    for p in products:
        mine = [o for o in outputs if o["product"] == p["slug"]]
        card = (f'<p class="eyebrow">Lĩnh vực · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3>'
                + mini([(len(mine), "màn đã viết")])
                + ('<ul class="pick-list">' + "".join(f"<li>{esc(comp_vi(o['component']))} · {esc(o['name'])}</li>" for o in mine[:5])
                   + (f"<li>và {len(mine) - 5} màn khác</li>" if len(mine) > 5 else "") + "</ul>" if mine else '<p class="muted">Chưa có màn nào.</p>'))
        pane = "".join(output_card(o, p["name"]) for o in mine) or do_box([("Viết màn đầu tiên", f"Viết copy hộp thoại xác nhận xóa cho {p['name']}")])
        items.append((f"out-{p['slug']}", card, pane, f"Copy đã viết cho {p['name']}"))
    out.append(picker("out-panes", items))
    names = [p["name"] for p in products] or ["Zalo"]
    out.append(do_box([("Viết một màn mới", f"Viết copy thông báo lỗi khi gửi tin nhắn thất bại cho {names[-1]}"),
                       ("Sửa một màn đã viết", f"Sửa copy hộp thoại xóa trò chuyện của {names[0]}: ngắn hơn"),
                       ("Rà copy bạn đang có", f"Rà copy này theo luật của {names[0]}: …")]))
    return "\n".join(out)


def voice_words(voice):
    sec = section(voice, "Tính cách") or ""
    names = [re.sub(r"[.:]$", "", m.strip()) for m in re.findall(r"^- \*\*(.+?)\*\*", sec, re.M)]
    return [n for n in names if not n.startswith(("Mức", "Ưu tiên", "Vì sao", "Khi"))][:3]


REQ_CHIP = ' <span class="chip st-no">bắt buộc</span>'


def page_products(products, req, outputs):
    out = [hero("Sản phẩm", "Mỗi sản phẩm một hồ sơ riêng",
                "Hồ sơ gồm người dùng, giọng văn, thuật ngữ và các màn hình. Claude đọc hồ sơ này mỗi lần viết copy, "
                "nên hồ sơ càng đủ thì copy càng đúng. Chọn một sản phẩm để xem hồ sơ đầy đủ.", blob="c")]
    items = []
    for p in products:
        comp = completeness(p, req)
        req_rows = [c for c in comp if c[2]]
        ok = sum(1 for c in req_rows if c[3])
        opt = [c for c in comp if not c[2]]
        pct = round(100 * ok / len(req_rows)) if req_rows else 0
        unsure = sum(p["files"][f].count("[?]") for f in ("glossary.md", "catalog.yaml", "voice.md"))
        miss = [c for c in comp if not c[3]]
        miss_html = "".join(f'<li>{esc(c[4] or c[1])}{REQ_CHIP if c[2] else ""}</li>' for c in miss)
        f = p["files"]
        cat = p["catalog"]
        feats = cat.get("features") or {}
        frows = []
        for key, ft in feats.items():
            ft = ft or {}
            screens = ft.get("screens") or {}
            beh = ft.get("behavior") or {}
            frows.append(
                f'<tr><td><b>{esc(ft.get("name", key))}</b></td>'
                f'<td>{"<br>".join(esc(v) for v in screens.values()) if isinstance(screens, dict) else esc(screens)}</td>'
                f'<td>{", ".join(esc(a) for a in (ft.get("actions") or []))}</td>'
                f'<td>{"".join(f"<p><b>{esc(k)}:</b> {esc(v)}</p>" for k, v in beh.items()) if isinstance(beh, dict) and beh else "<span class=muted>Chưa có</span>"}</td></tr>')
        n_out = sum(1 for o in outputs if o["product"] == p["slug"])
        n_rules = len(p["rules"]["rules"]) if p["rules"] else 0
        persona = next((l[2:].strip() for l in (section(f["profile.md"], "Persona") or "").split("\n") if l.startswith("- ")), "")
        vw = voice_words(f["voice.md"])
        status = "Đủ thông tin để viết copy" if pct == 100 else f"Thiếu {len(req_rows) - ok} mục bắt buộc, chưa viết copy được"
        views = f"views-{p['slug']}"
        card = f'''
    <div class="pick-head"><div>
      <p class="eyebrow">Lĩnh vực · {esc(dom_vi(p["domain"]))}</p>
      <h3>{esc(p["name"])}</h3>
      <p class="lead">{esc(cap(p["type"]))}</p></div>
      <div class="meter sm" style="--p:{pct}"><div class="ring"><b>{pct}%</b><span>thông tin</span></div></div>
    </div>
    <dl class="facts">
      {f"<div><dt>Người dùng</dt><dd>{inline(persona)}</dd></div>" if persona else ""}
      {f"<div><dt>Giọng văn</dt><dd>{esc(' · '.join(vw))}</dd></div>" if vw else ""}
      <div><dt>Tình trạng</dt><dd>{status}</dd></div>
    </dl>
    <div class="chips"><span class="chip">{n_out} màn đã viết</span><span class="chip">{n_rules} luật riêng</span>
      <span class="chip">{len(feats)} tính năng</span>{f'<span class="chip warn">{unsure} chỗ cần xác nhận</span>' if unsure else ""}</div>'''
        pane = f'''
  {f'<details class="card"><summary>{"Có thể bổ sung" if pct == 100 else "Còn thiếu"} ({len(miss)}) · {sum(1 for c in opt if c[3])}/{len(opt)} mục nên có đã điền</summary><ul class="miss">{miss_html}</ul></details>' if miss else ""}
  <nav class="ptabs" data-tabs="{views}">
    <button class="pill on" data-view="profile">Hồ sơ</button><button class="pill" data-view="voice">Giọng văn</button>
    <button class="pill" data-view="glossary">Thuật ngữ</button><button class="pill" data-view="catalog">Màn hình</button>
  </nav>
  <div class="views" id="{views}">
    <section class="view card md" data-view="profile">{md(strip_h1(f["profile.md"]), p["slug"])}</section>
    <section class="view card md" data-view="voice" hidden>{md(strip_h1(f["voice.md"]), p["slug"])}</section>
    <section class="view card md" data-view="glossary" hidden>{md(strip_h1(f["glossary.md"]), p["slug"])}</section>
    <section class="view card" data-view="catalog" hidden><h3>Tính năng, màn hình và hành vi đã xác nhận</h3>
      <div class="table"><table><thead><tr><th>Tính năng</th><th>Màn hình</th><th>Hành động</th><th>Hành vi đã xác nhận</th></tr></thead>
      <tbody>{"".join(frows)}</tbody></table></div>
      <p class="eyebrow mt">Loại thành phần</p><div class="chips">{"".join(f'<span class="chip">{esc(comp_vi(c))}</span>' for c in cat.get("components") or [])}</div>
      <p class="eyebrow mt">Tình huống</p><div class="chips">{"".join(f'<span class="chip">{esc(STATE_VI.get(c, c))}</span>' for c in cat.get("states") or [])}</div>
    </section>
  </div>'''
        items.append((p["slug"], card, pane, f'Hồ sơ {p["name"]}'))
    out.append(picker("product-panes", items))
    ex = products[0]["name"] if products else "Zalo"
    out.append(do_box([("Bổ sung hoặc sửa hồ sơ", f"Bổ sung thông tin cho {ex}: thêm tính năng thanh toán"),
                       ("Đổi giọng văn", f"Đổi cách xưng hô của {ex}: gọi người dùng là \"bạn\""),
                       ("Thêm sản phẩm mới (thay tên)", "Setup sản phẩm mới: ZaloPay")]))
    return "\n".join(out)


def lan_label(folder):
    m = re.match(r"lan-(\d+)-(\d{4})(\d{2})(\d{2})", folder)
    return f"Lần {m.group(1)} · {m.group(4)}/{m.group(3)}/{m.group(2)}" if m else folder


def page_research(products):
    out = [hero("Research", "Luật mới, có dẫn chứng từ app khác",
                "Claude xem các app tương tự, đề xuất luật kèm ảnh làm bằng chứng. Bạn duyệt từng luật. "
                "Chỉ luật đã duyệt mới được dùng khi viết copy. Việc này không bắt buộc.", blob="d")]
    items = []
    for p in products:
        text = p["files"]["research.md"]
        imgdir = p["dir"] / "research-images"
        imgs = sorted(imgdir.rglob("*.png")) if imgdir.exists() else []
        by_name = {}
        for im in imgs:
            by_name.setdefault(im.name, im)

        def rel(im):
            return "../../" + im.relative_to(ROOT).as_posix()

        def hook(code, _by=by_name):
            name = code.split("/")[-1]
            if name.endswith(".png") and name in _by:
                return f'<a class="imgref" data-lightbox href="{esc(rel(_by[name]))}"><img src="{esc(rel(_by[name]))}" alt="{esc(name)}" loading="lazy"></a>'
            return None

        _ID_PREFIX["research"] = p["slug"]
        proposals, approved, pending = research_counts(text)
        gal = {}
        for im in imgs:
            m = re.match(r"lan-(\d+)-", im.parent.name)
            if m:
                gal.setdefault(m.group(1), []).append(im)
        parts = re.split(r'^## <a id="lan-(\d+)"></a>(.*)$', text, flags=re.M)
        lans = []
        for k in range(1, len(parts), 3):
            n, head, body = parts[k], parts[k + 1], parts[k + 2]
            title = re.sub(r"^Lần \d+\s*—\s*", "", head.strip())
            dm = re.match(r"^(\d{1,2}/\d{1,2}/\d{4})\s*—\s*(.*)$", title)
            date, title = (dm.group(1), dm.group(2)) if dm else ("", title)
            n_r = len(re.findall(r'^#### <a id="r-\d+"', body, re.M))
            n_ok = len(re.findall(r"^\*\*Trạng thái:\*\*\s*(đã duyệt|sửa)", body, re.M))
            n_wait = len(re.findall(r"^\*\*Trạng thái:\*\*\s*đề xuất", body, re.M))
            # ảnh của lần này nằm ngay sau phần luật, trước "Chi tiết lần research"
            g = gal.get(n, [])
            gallery = ('<div class="gal"><p class="eyebrow">Ảnh bằng chứng của lần này</p><div class="gal-row">' + "".join(
                f'<a data-lightbox href="{esc(rel(im))}"><img src="{esc(rel(im))}" alt="{esc(im.stem)}" loading="lazy"></a>' for im in g)
                + "</div></div>") if g else ""
            html_body = md(body, p["slug"], hook, shift=1)
            cut = html_body.find('<details class="sub"><summary>Chi tiết lần research')
            html_body = html_body[:cut] + gallery + html_body[cut:] if cut >= 0 else html_body + gallery
            html_body = re.sub(r"(<strong>Trạng thái:</strong>\s*)(đã duyệt|sửa|loại|đề xuất|thay bằng)",
                               lambda m: m.group(1) + f'<span class="chip st-{"ok" if m.group(2) in ("đã duyệt", "sửa") else "no" if m.group(2) == "loại" else "wait"}">{m.group(2)}</span>',
                               html_body)
            chips = (f'<span class="chip">{n_r} đề xuất</span>' if n_r else '<span class="chip">Không có đề xuất</span>')
            chips += f'<span class="chip st-ok">{n_ok} đã duyệt</span>' if n_ok else ""
            chips += f'<span class="chip st-wait">{n_wait} chờ duyệt</span>' if n_wait else ""
            chips += f'<span class="chip">{len(g)} ảnh</span>' if g else ""
            lans.append(f'<details class="card lan" id="{p["slug"]}-lan-{n}"{" open" if not lans else ""}>'
                        f'<summary><span class="lan-n">Lần {n}<small>{date}</small></span><span class="lan-t"><b>{inline(title)}</b>'
                        f'<span class="chips">{chips}</span></span></summary><div class="md research">{html_body}</div></details>')
        _ID_PREFIX.pop("research", None)
        topics = re.findall(r"^\| \[\d+\]\([^)]*\) \|[^|]*\|\s*([^|]+?)\s*\|", text, re.M)
        if not proposals:
            summary = "Chưa research lần nào."
        elif pending:
            summary = f"Còn {pending} luật chờ bạn duyệt."
        else:
            summary = "Đã duyệt xong, không còn luật nào chờ."
        card = (f'<p class="eyebrow">Lĩnh vực · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3><p class="lead">{summary}</p>'
                + mini([(proposals, "đề xuất"), (approved, "đã duyệt"), (pending, "chờ duyệt"), (len(imgs), "ảnh")])
                + ('<ul class="pick-list">' + "".join(f"<li>{esc(t)}</li>" for t in topics[:4]) + "</ul>" if topics else ""))
        if lans:
            pane = '<p class="muted">Mỗi lần research một khối, mới nhất ở trên. Bấm vào để mở hoặc thu gọn.</p>' + "".join(lans)
        else:
            pane = do_box([("Bắt đầu research", f"Research luật cho {p['name']}")])
        items.append((p["slug"], card, pane, f'Research {p["name"]}'))
    out.append(picker("research-panes", items))
    ex = products[-1]["name"] if products else "Zalo"
    out.append(do_box([("Research thêm cho một tính năng", f"Research luật cho {ex}: tính năng gửi ảnh"),
                       ("Duyệt luật đang chờ", f"Duyệt luật đề xuất của {ex}")]))
    return "\n".join(out)


def eval_totals(ev):
    ok = tot = 0
    for _, v in ev.get("lines", []):
        m = re.search(r"checks\s+(\d+)/(\d+)", v)
        if m:
            ok, tot = ok + int(m.group(1)), tot + int(m.group(2))
    return ok, tot


def page_home(general, domains, products, outputs, ev):
    n_dom = sum(len(d["rules"]) for d in domains)
    n_prod = sum(len(p["rules"]["rules"]) for p in products if p["rules"])
    n_lock = sum(1 for r in general["rules"] if r["locked"])
    pending = sum(research_counts(p["files"]["research.md"])[2] for p in products)
    ex = PNAME.get("zalo") or (products[0]["name"] if products else "Zalo")
    steps = [
        ("1", "Tạo hồ sơ sản phẩm", f"Setup sản phẩm mới: {ex}",
         f"Claude hỏi bạn về người dùng, giọng văn, thuật ngữ, các màn hình. Thay {ex} bằng tên sản phẩm của bạn.", "san-pham.html", "Xem hồ sơ mẫu"),
        ("2", "Research luật", f"Research luật cho {ex}",
         "Không bắt buộc. Claude xem app tương tự, đề xuất luật kèm ảnh, bạn duyệt từng luật.", "research.html", "Xem research mẫu"),
        ("3", "Viết copy", f"Viết copy hộp thoại xác nhận xóa trò chuyện cho {ex}",
         "Nhận bản tiếng Việt và tiếng Anh, kèm các luật đã theo. Copy được lưu lại.", "ket-qua.html", "Xem copy đã viết"),
        ("4", "Cập nhật trang này", "Cập nhật platform",
         "Sau khi thêm sản phẩm, duyệt luật hoặc viết màn mới, gõ câu này rồi tải lại trang.", None, None),
    ]
    step_html = "".join(
        f'<div class="card step"><span class="num">{n}</span><h3>{t}</h3>{cmd(c)}<p class="muted">{esc(d)}</p>'
        f'{f"<a class=more href={href}>{lk} →</a>" if href else ""}</div>' for n, t, c, d, href, lk in steps)
    prod_html = "".join(
        f'<a class="card prod" href="san-pham.html#{p["slug"]}"><p class="eyebrow">{esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3>'
        f'<p class="muted">{esc(cap(p["type"]))}</p><span class="more">Xem hồ sơ →</span></a>' for p in products)
    ev_html = ""
    if ev and ev.get("runs"):
        ok, tot = eval_totals(ev)
        rows = "".join(f'<li><b>{esc(PNAME.get(k, k))}</b> {esc(v)}</li>' for k, v in ev["lines"])
        ev_html = (f'<section class="card eval"><p class="eyebrow">Kiểm tra chất lượng</p>'
                   f'<h3>{ok}/{tot} điểm kiểm tra đạt</h3>'
                   f'<p class="muted">Trên {ev["cases"]} màn mẫu, lần kiểm tra thứ {ev["last"]} ({esc(ev["date"])}). '
                   f'Mỗi khi sửa luật, Claude viết lại các màn mẫu này để chắc luật mới không làm copy tệ đi.</p>'
                   f'<details><summary>Chi tiết lần gần nhất</summary><p>{esc(ev["label"])}</p><ul>{rows}</ul></details></section>')
    return f'''
<section class="hero home">
  <div class="blobs"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
  <p class="eyebrow">UX Writing Platform</p>
  <h1>Dặn một lần.<br>Viết bao nhiêu màn cũng đúng giọng.</h1>
  <p class="lead">Bộ hướng dẫn để Claude Code viết copy giao diện đúng giọng của từng sản phẩm, có cả tiếng Việt và tiếng Anh.
  Trang này để xem lại. Mọi việc đều làm bằng cách chat trong Claude Code.</p>
  <div class="cta"><a class="pill dark" href="#bat-dau">Cách bắt đầu</a><a class="pill" href="ket-qua.html">Xem copy đã viết</a></div>
</section>
<section class="stats">
  <div class="stat"><b>{len(products)}</b><span>sản phẩm</span></div>
  <div class="stat"><b>{len(outputs)}</b><span>màn đã viết</span></div>
  <div class="stat"><b>{len(general["rules"])}</b><span>luật chung, {n_lock} luật 🔒 không đổi được</span></div>
  <div class="stat"><b>{n_dom}</b><span>luật theo lĩnh vực</span></div>
  <div class="stat"><b>{n_prod}</b><span>luật riêng sản phẩm</span></div>
  <div class="stat"><b>{pending}</b><span>luật đề xuất chờ duyệt</span></div>
</section>
<section id="bat-dau">
  <p class="eyebrow center">Cách dùng</p>
  <h2 class="center">Bắt đầu trong Claude Code</h2>
  <div class="card step0">
    <span class="num">0</span>
    <div><h3>Trước tiên: mở Claude Code</h3>
    <ol>
      <li>Mở app <b>Claude</b> trên máy tính, chọn tab <b>Code</b>.</li>
      <li>Chọn mở thư mục, chọn thư mục repo này.</li>
      <li>Gõ yêu cầu vào ô chat bằng tiếng Việt bình thường, như nhắn cho đồng nghiệp. Thiếu thông tin thì Claude sẽ hỏi lại.</li>
    </ol></div>
  </div>
  <div class="steps">{step_html}</div>
</section>
<p class="eyebrow center">Sản phẩm đã có</p>
<section class="prods">{prod_html}</section>
<section class="card flow">
  <p class="eyebrow">Khi bạn nhờ viết copy, Claude làm gì</p>
  <ol class="flow-list">
    <li><b>Hiểu yêu cầu</b><span>màn nào, sản phẩm nào</span></li>
    <li><b>Kiểm tra hồ sơ</b><span>thiếu thông tin bắt buộc thì hỏi bạn trước</span></li>
    <li><b>Đọc luật chung</b><span>luôn đọc</span></li>
    <li><b>Đọc luật lĩnh vực</b><span>nếu sản phẩm thuộc lĩnh vực đã có luật</span></li>
    <li><b>Đọc hồ sơ sản phẩm</b><span>giọng văn, thuật ngữ, luật riêng. Không đọc luật research chưa duyệt</span></li>
    <li><b>Viết và lưu</b><span>bản vi + en, tự kiểm, ghi lại luật đã theo</span></li>
  </ol>
</section>
{ev_html}'''


def hero(eyebrow, title, lead, blob="a"):
    return (f'<section class="hero sub {blob}"><div class="blobs"><i class="b1"></i><i class="b2"></i></div>'
            f'<p class="eyebrow">{esc(eyebrow)}</p><h1>{esc(title)}</h1><p class="lead">{esc(lead)}</p></section>')


def main():
    tpl = read(HERE / "template.html")
    general = parse_rules(ROOT / "rules/general.md", "general", "general")
    domains = [parse_rules(p, "domain", p.stem) for p in sorted((ROOT / "rules/domains").glob("*.md"))]
    products = load_products()
    req = yaml_load(read(ROOT / ".claude/skills/setup-new-product/required-info.yaml"))
    outputs = []
    for p in products:
        d = ROOT / "outputs" / p["slug"]
        outputs += [parse_output(f, p["slug"]) for f in sorted(d.glob("*.md"))] if d.exists() else []
    ev = eval_summary()
    PNAME.update({p["slug"]: p["name"] for p in products})
    for f in [general] + domains + [p["rules"] for p in products if p["rules"]]:
        RULE_NAMES.update({r["id"]: r["name"] for r in f["rules"]})
    OUT_NAMES.update({(o["product"], o["slug"]): o["name"] for o in outputs})

    pages = {
        "index.html": page_home(general, domains, products, outputs, ev),
        "nguyen-tac.html": page_rules(general, domains, products),
        "ket-qua.html": page_results(outputs, products),
        "san-pham.html": page_products(products, req, outputs),
        "research.html": page_research(products),
    }
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    if (HERE / "logo.png").exists():  # logo + favicon
        shutil.copy(HERE / "logo.png", DIST / "logo.png")
    built = datetime.now().strftime("%d/%m/%Y %H:%M")
    # Thêm mã theo nội dung ảnh vào link, để trình duyệt tải lại favicon khi đổi logo (không dùng bản cũ trong cache).
    logo = HERE / "logo.png"
    logo_url = f"logo.png?v={hashlib.md5(logo.read_bytes()).hexdigest()[:8]}" if logo.exists() else "logo.png"
    for fname, content in pages.items():
        title = next(t for f, _, t in PAGES if f == fname)
        nav = "".join(f'<a href="{f}"{" class=on" if f == fname else ""}>{t}</a>' for f, _, t in PAGES)
        page = (tpl.replace("{{title}}", esc(title)).replace("{{nav}}", nav)
                .replace("{{content}}", content).replace("{{built}}", built).replace("{{logo}}", logo_url))
        (DIST / fname).write_text(page, encoding="utf-8")
    print(f"Đã build {len(pages)} trang vào {DIST.relative_to(ROOT)}/ — mở platform/dist/index.html")
    print(f"  {len(products)} sản phẩm, {len(general['rules'])} luật chung, {sum(len(d['rules']) for d in domains)} luật domain, {len(outputs)} màn đã viết")


if __name__ == "__main__":
    main()
