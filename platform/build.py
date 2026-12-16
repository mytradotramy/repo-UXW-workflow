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
    ("nguyen-tac.html", "3", "Nguyên tắc UXW"),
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
    if "<a id=" in intro:  # file không có nhóm ##: intro dừng ở nguyên tắc đầu tiên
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
            "prefix": field(prof, "Mã nguyên tắc"),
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
        ("profile.md", "rule_prefix"): filled(field(prof, "Mã nguyên tắc")),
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
    # Màn nhiều trạng thái: "## Trạng thái X" chứa "### vi" / "### en"
    states = []
    for title, body in secs.items():
        sub = re.split(r"^###\s+(vi|en)\s*$", body, flags=re.M)
        if len(sub) > 1:
            d = {sub[k]: sub[k + 1] for k in range(1, len(sub), 2)}
            states.append((title, fields(d.get("vi")), fields(d.get("en"))))
    if states and not (vi or en):
        vi, en = states[0][1], states[0][2]
    applied = []
    for line in (secs.get("nguyên tắc đã áp dụng") or "").split("\n"):
        ids = re.findall(r"\[(" + RID + r")\]", line)
        if ids:
            summary = re.sub(r"^.*\]\([^)]*\)\s*", "", line).strip()
            applied.append({"ids": ids, "locked": "[locked]" in line, "summary": summary.replace("[locked]", "").strip()})
    return {"slug": path.stem, "product": product, "component": comp.strip(), "name": name.strip() or comp,
            "meta": meta, "vi": vi, "en": en, "states": states, "notes": "\n".join(n for n in notes if n), "applied": applied}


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
TIER = {"general": ("Chung", "t-general"), "domain": ("Domain", "t-domain"), "product": ("Sản phẩm", "t-product")}
PNAME = {}       # slug sản phẩm -> tên hiển thị
RULE_NAMES = {}  # G-003 -> tên nguyên tắc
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
    """(số nguyên tắc đề xuất, đã duyệt, còn chờ) đọc từ research.md."""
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
        label = f"Của {PNAME.get(r['scope'], r['scope'])}"
    return f'<span class="chip {cls}">{esc(label)}</span>'


TIER_DESC = {
    "general": "Áp dụng cho mọi sản phẩm.",
    "domain": "Các nguyên tắc đặc thù theo lĩnh vực sản phẩm. Bổ sung hoặc thay nguyên tắc chung thường, không thay được nguyên tắc 🔒.",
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
    if overridden_by:
        over = '<p class="over">Đã được thay bởi ' + ", ".join(f'<a href="#{id_prefix}{x.lower()}">{x}</a>' for x in overridden_by) + "</p>"
    q = f'{r["id"]} {r["name"]} {r["body"]}'
    return (f'<details class="rule" id="{id_prefix}{r["anchor"]}" data-q="{esc(q)}">'
            f'<summary><span class="rid">{r["id"]}</span><span class="rname"><b>{esc(r["name"])}</b>'
            f'<span class="chips">{"".join(chips)}</span></span></summary>'
            f'<div class="rule-body">{over}{f"<div class=chips>{chr(10).join(rel)}</div>" if rel else ""}'
            f'<div class="md">{md(rule_body(r["body"]), r["scope"] if r["tier"] == "product" else None, shift=3)}</div></div></details>')


def rule_groups(rules, render):
    """Gom nguyên tắc theo nhóm (## trong file), mỗi nhóm một khối để ô tìm kiếm ẩn được cả nhóm."""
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


def picker(panes_id, items, cta):
    """Thẻ to cho từng lựa chọn; bấm thẻ mở popup (<dialog>) có nút đóng.
    items: (pane_id, nội dung thẻ, nội dung popup, tiêu đề). Nội dung popup có thể là (phần ghim trên đầu, phần cuộn);
    tiêu đề có thể là (dòng nhỏ phía trên, tiêu đề chính)."""
    cards = "".join(
        f'<a class="card pick" href="#{pid}" data-pick="{pid}" aria-haspopup="dialog" aria-controls="{pid}">{inner}'
        f'<span class="pick-cta">{esc(cta)}</span></a>'
        for pid, inner, _, _ in items)
    panes = []
    for pid, _, body, title in items:
        head, body = body if isinstance(body, tuple) else ("", body)
        eyebrow, title = title if isinstance(title, tuple) else ("", title)
        panes.append(
            f'<dialog class="pane modal" id="{pid}" aria-labelledby="{pid}-t"><div class="modal-head">'
            f'<div>{f"<p class=eyebrow>{esc(eyebrow)}</p>" if eyebrow else ""}<h2 class="pane-title" id="{pid}-t">{esc(title)}</h2></div>'
            f'<button type="button" class="lb-close" data-unpick aria-label="Đóng">Đóng ✕</button>{head}</div>'
            f'<div class="modal-body">{body}</div></dialog>')
    return f'<div class="picker" data-picker="{panes_id}">{cards}</div><div class="panes" id="{panes_id}">{"".join(panes)}</div>'


def mini(pairs):
    return '<div class="mini">' + "".join(f'<span><b>{n}</b>{esc(label)}</span>' for n, label in pairs) + "</div>"


def search_bar(scope):
    return (f'<div class="toolbar"><input type="search" class="search" data-search="{scope}" '
            f'placeholder="Tìm nguyên tắc: nút, lỗi, xóa, G-003…" aria-label="Tìm nguyên tắc"><span class="search-n" aria-live="polite"></span></div>')


def page_rules(general, domains, products):
    n_lock = sum(1 for r in general["rules"] if r["locked"])
    lock_names = [r["name"] for r in general["rules"] if r["locked"]][:2]
    out = [hero("Nguyên tắc UXW", "Xây dựng bộ nguyên tắc UXW cho sản phẩm",
                "Quản lý nguyên tắc UXW theo 3 tầng: chung, theo domain và riêng cho sản phẩm. Agent sẽ dựa trên đó để viết microcopy.", blob="a")]
    ex_prod = PNAME.get("zalo") or (products[0]["name"] if products else "sản phẩm")
    out.append(f'''
<section class="card layers">
  <div class="layer-stack">
    <div class="layer l-product"><b>Nguyên tắc UXW của sản phẩm</b><span>{" · ".join(esc(p["name"]) for p in products)}</span><em>Ưu tiên cao nhất</em></div>
    <div class="layer l-domain"><b>Nguyên tắc UXW theo domain</b><span>{" · ".join(esc(dom_vi(d["scope"])) for d in domains)}</span></div>
    <div class="layer l-general"><b>Nguyên tắc UXW chung</b><span>Mọi sản phẩm</span><em>Nền</em></div>
  </div>
  <div class="layer-notes">
    <p class="eyebrow">Đọc thế nào</p>
    <p><b>Khi hai tầng nói khác nhau, tầng trên thắng.</b> Ví dụ minh họa: nguyên tắc chung cho phép nút chỉ có động từ ("Xóa").
    Nếu {esc(ex_prod)} có nguyên tắc riêng "nút luôn kèm đối tượng" ("Xóa ảnh"), Agent sẽ theo nguyên tắc của {esc(ex_prod)}.</p>
    <p><b>🔒 {n_lock} nguyên tắc không đổi được</b> luôn thắng, không tầng nào thay được. Ví dụ: {esc(", ".join(f"“{n}”" for n in lock_names))}.</p>
    <p>Nguyên tắc tầng trên luôn ghi rõ nó thay cho nguyên tắc nào, nên không có mâu thuẫn ngầm.</p>
  </div>
</section>''')

    # Mỗi nguyên tắc chỉ hiện một lần, ở tầng của nó. Nguyên tắc bị tầng trên thay thì ghi chú ngay tại nguyên tắc đó.
    over = {}
    for f in domains + [p["rules"] for p in products if p["rules"]]:
        for r in f["rules"]:
            for o in r["overrides"]:
                over.setdefault(o, []).append(r["id"])
    card_rules = lambda r: rule_card(r, overridden_by=over.get(r["id"]))
    dom_users = lambda d: [p["name"] for p in products if p["domain"] == d["scope"]]

    items = [("rules-general",
              '<p class="eyebrow">Mọi sản phẩm</p><h3>Nguyên tắc UXW chung</h3>'
              '<p class="muted">Các nguyên tắc nền tảng áp dụng cho mọi sản phẩm.</p>'
              + mini([(len(general["rules"]), "nguyên tắc"), (n_lock, "🔒 không đổi được")]),
              (search_bar("rules-general"), rule_groups(general["rules"], card_rules)), "Nguyên tắc UXW chung")]
    for d in domains:
        users = " · ".join(dom_users(d)) or "chưa có sản phẩm nào"
        items.append((f'rules-dom-{d["scope"]}',
                      f'<p class="eyebrow">Domain</p><h3>{esc(dom_vi(d["scope"]))}</h3>'
                      f'<p class="muted">Dùng cho: {esc(users)}</p>' + mini([(len(d["rules"]), "nguyên tắc")]),
                      (search_bar(f'rules-dom-{d["scope"]}'),
                       f'<p class="intro">{esc(TIER_DESC["domain"])} Dùng cho: {esc(users)}.</p>' + rule_groups(d["rules"], card_rules)),
                      ("Nguyên tắc UXW theo domain", dom_vi(d["scope"]))))
    out.append('<p class="eyebrow sec">Áp dụng cho nhiều sản phẩm</p><h2>Nguyên tắc UXW chung và theo domain</h2>')
    out.append(picker("rule-panes", items, "Xem nguyên tắc →"))

    items = []
    for p in products:
        dom = next((d for d in domains if d["scope"] == p["domain"]), None)
        mine = p["rules"]["rules"] if p["rules"] else []
        pid = f'rules-{p["slug"]}'
        base = [("rules-general", "Nguyên tắc UXW chung", len(general["rules"]), "general", "")]
        if dom:
            base.append((f'rules-dom-{dom["scope"]}', f'Nguyên tắc UXW domain {dom_vi(dom["scope"])}', len(dom["rules"]), "domain", dom["scope"]))
        entry = (f'<p class="eyebrow">Ngoài nguyên tắc riêng, {esc(p["name"])} còn theo</p><div class="toc">'
                 + "".join(f'<a class="toc-item" href="#{h}">{tier_chip({"tier": t, "scope": sc})}<span>{esc(lb)} →</span>'
                           f'<b>{n} <small>nguyên tắc</small></b></a>' for h, lb, n, t, sc in base) + "</div>")
        body = (rule_groups(mine, card_rules) if mine else
                f'<p class="muted">Chưa có nguyên tắc riêng. Muốn thêm: gõ “Research nguyên tắc UXW cho {esc(p["name"])}” rồi duyệt nguyên tắc đề xuất, '
                f'hoặc gõ “Thêm nguyên tắc cho {esc(p["name"])}: …”.</p>')
        card = (f'<p class="eyebrow">Domain · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3>'
                f'<p class="muted">Các nguyên tắc riêng phản ánh đặc điểm và định hướng của {esc(p["name"])}. Ưu tiên cao nhất.</p>'
                + mini([(len(mine), "nguyên tắc riêng"), (sum(len(r["overrides"]) for r in mine), "nguyên tắc được thay")]))
        items.append((pid, card, (search_bar(pid) if mine else "", entry + body), ("Nguyên tắc UXW của sản phẩm", p["name"])))
    out.append('<p class="eyebrow sec">Áp dụng cho một sản phẩm</p><h2>Nguyên tắc UXW của từng sản phẩm</h2>')
    out.append(picker("rule-product-panes", items, "Xem nguyên tắc →"))
    ex = products[0]["name"] if products else "Zalo"
    out.append(do_box([("Thêm nguyên tắc cho một sản phẩm", f"Thêm nguyên tắc cho {ex}: nút tối đa 2 từ"),
                       ("Hỏi vì sao có một nguyên tắc", "Giải thích nguyên tắc G-007 bằng ví dụ")]))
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
             '<title>Nguyên tắc không đổi được, không tầng nào thay được</title>'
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
        return f'<details class="applied-d"><summary>Nguyên tắc đã theo ({len(items)})</summary>{ul}</details>'
    return f'<p class="eyebrow mt">Nguyên tắc đã theo ({len(items)})</p>{ul}'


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
            + ("".join(f'<p class="eyebrow mt">{esc(cap(t))}</p><div class="pair">{copy_mock(v, e, pname)}</div>'
                       for t, v, e in o["states"]) if o["states"]
               else f'<div class="pair">{copy_mock(o["vi"], o["en"], pname)}</div>')
            + f'{applied_list(o)}{notes}</article>')


def page_results(outputs, products):
    by_slug = {}
    for o in outputs:
        by_slug.setdefault(o["slug"], []).append(o)
    shared = {s: os_ for s, os_ in by_slug.items() if len({o["product"] for o in os_}) > 1}
    out = [hero("Copy đã viết", "Thư viện UX Writing đã được tạo",
                "Xem lại các microcopy đã được Agent tạo để tham khảo và đánh giá chất lượng output.", blob="b")]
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
                        f'Khác nhau vì mỗi sản phẩm có giọng văn và nguyên tắc riêng.</p>'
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
        card = (f'<p class="eyebrow">Domain · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3>'
                + mini([(len(mine), "màn đã viết")])
                + ('<ul class="pick-list">' + "".join(f"<li>{esc(comp_vi(o['component']))} · {esc(o['name'])}</li>" for o in mine[:5])
                   + (f"<li>và {len(mine) - 5} màn khác</li>" if len(mine) > 5 else "") + "</ul>" if mine else '<p class="muted">Chưa có màn nào.</p>'))
        pane = "".join(output_card(o, p["name"]) for o in mine) or do_box([("Viết màn đầu tiên", f"Viết copy hộp thoại xác nhận xóa cho {p['name']}")])
        items.append((f"out-{p['slug']}", card, pane, f"Copy đã viết cho {p['name']}"))
    out.append(picker("out-panes", items, "Xem copy →"))
    names = [p["name"] for p in products] or ["Zalo"]
    out.append(do_box([("Viết một màn mới", f"Viết copy thông báo lỗi khi gửi tin nhắn thất bại cho {names[-1]}"),
                       ("Sửa một màn đã viết", f"Sửa copy hộp thoại xóa trò chuyện của {names[0]}: ngắn hơn"),
                       ("Rà copy bạn đang có", f"Rà copy này theo nguyên tắc UXW của {names[0]}: …")]))
    return "\n".join(out)


def voice_words(voice):
    sec = section(voice, "Tính cách") or ""
    names = [re.sub(r"[.:]$", "", m.strip()) for m in re.findall(r"^- \*\*(.+?)\*\*", sec, re.M)]
    return [n for n in names if not n.startswith(("Mức", "Ưu tiên", "Vì sao", "Khi"))][:3]


REQ_CHIP = ' <span class="chip st-no">bắt buộc</span>'


def page_products(products, req, outputs):
    out = [hero("Sản phẩm", "Hồ sơ sản phẩm – nền tảng cho những microcopy chính xác",
                "Quản lý hồ sơ sản phẩm gồm người dùng, giọng văn, thuật ngữ và màn hình. Agent sẽ đọc hồ sơ mỗi khi viết copy. "
                "Hồ sơ càng đầy đủ, copy càng sát với sản phẩm.", blob="c")]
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
      <p class="eyebrow">Domain · {esc(dom_vi(p["domain"]))}</p>
      <h3>{esc(p["name"])}</h3>
      <p class="lead">{esc(cap(p["type"]))}</p></div>
    </div>
    <dl class="facts">
      {f"<div><dt>Người dùng</dt><dd>{inline(persona)}</dd></div>" if persona else ""}
      {f"<div><dt>Giọng văn</dt><dd>{esc(' · '.join(vw))}</dd></div>" if vw else ""}
      <div><dt>Tình trạng</dt><dd>{status}</dd></div>
    </dl>
    <div class="chips"><span class="chip">{n_out} màn đã viết</span><span class="chip">{n_rules} nguyên tắc riêng</span>
      <span class="chip">{len(feats)} tính năng</span>{f'<span class="chip warn">{unsure} chỗ cần xác nhận</span>' if unsure else ""}</div>'''
        tabs = f'''<nav class="ptabs" data-tabs="{views}">
    <button class="pill on" data-view="profile">Hồ sơ</button><button class="pill" data-view="voice">Giọng văn</button>
    <button class="pill" data-view="glossary">Thuật ngữ</button><button class="pill" data-view="catalog">Màn hình</button>
  </nav>'''
        pane = f'''
  {f'<details class="card"><summary>{"Có thể bổ sung" if pct == 100 else "Còn thiếu"} ({len(miss)}) · {sum(1 for c in opt if c[3])}/{len(opt)} mục nên có đã điền</summary><ul class="miss">{miss_html}</ul></details>' if miss else ""}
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
        items.append((p["slug"], card, (tabs, pane), f'Hồ sơ {p["name"]}'))
    out.append(picker("product-panes", items, "Xem hồ sơ →"))
    ex = products[0]["name"] if products else "Zalo"
    out.append(do_box([("Bổ sung hoặc sửa hồ sơ", f"Bổ sung thông tin cho {ex}: thêm tính năng thanh toán"),
                       ("Đổi giọng văn", f"Đổi cách xưng hô của {ex}: gọi người dùng là \"bạn\""),
                       ("Thêm sản phẩm mới (thay tên)", "Setup sản phẩm mới: ZaloPay")]))
    return "\n".join(out)


def lan_label(folder):
    m = re.match(r"lan-(\d+)-(\d{4})(\d{2})(\d{2})", folder)
    return f"Lần {m.group(1)} · {m.group(4)}/{m.group(3)}/{m.group(2)}" if m else folder


def page_research(products):
    out = [hero("Research", "Research UXW từ những sản phẩm tương tự",
                "Nhập yêu cầu hoặc đính kèm ảnh màn hình. Agent sẽ phân tích các sản phẩm tương tự và đề xuất nguyên tắc UXW để bạn duyệt.", blob="d")]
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
            # ảnh của lần này nằm ngay sau phần nguyên tắc, trước "Chi tiết lần research"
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
            summary = f"Còn {pending} nguyên tắc chờ bạn duyệt."
        else:
            summary = "Đã duyệt xong, không còn nguyên tắc nào chờ."
        card = (f'<p class="eyebrow">Domain · {esc(dom_vi(p["domain"]))}</p><h3>{esc(p["name"])}</h3><p class="lead">{summary}</p>'
                + mini([(proposals, "đề xuất"), (approved, "đã duyệt"), (pending, "chờ duyệt"), (len(imgs), "ảnh")])
                + ('<ul class="pick-list">' + "".join(f"<li>{esc(t)}</li>" for t in topics[:4]) + "</ul>" if topics else ""))
        if lans:
            pane = '<p class="muted">Mỗi lần research một khối, mới nhất ở trên. Bấm vào để mở hoặc thu gọn.</p>' + "".join(lans)
        else:
            pane = do_box([("Bắt đầu research", f"Research nguyên tắc UXW cho {p['name']}")])
        items.append((p["slug"], card, pane, f'Research {p["name"]}'))
    out.append(picker("research-panes", items, "Xem research →"))
    ex = products[-1]["name"] if products else "Zalo"
    out.append(do_box([("Research thêm cho một tính năng", f"Research nguyên tắc UXW cho {ex}: tính năng gửi ảnh"),
                       ("Duyệt nguyên tắc đang chờ", f"Duyệt nguyên tắc đề xuất của {ex}")]))
    return "\n".join(out)


def eval_totals(ev):
    ok = tot = 0
    for _, v in ev.get("lines", []):
        m = re.search(r"checks\s+(\d+)/(\d+)", v)
        if m:
            ok, tot = ok + int(m.group(1)), tot + int(m.group(2))
    return ok, tot


def page_home(general, domains, products, outputs, ev):
    n_prod = sum(len(p["rules"]["rules"]) for p in products if p["rules"])
    n_dom = sum(len(d["rules"]) for d in domains)
    n_lock = sum(1 for r in general["rules"] if r["locked"])
    pending = sum(research_counts(p["files"]["research.md"])[2] for p in products)
    ex = PNAME.get("zalo") or (products[0]["name"] if products else "Zalo")
    steps = [
        ("1", "Tạo hồ sơ sản phẩm", f"Setup sản phẩm mới: {ex}",
         f"Agent hỏi bạn về người dùng, giọng văn, thuật ngữ, các màn hình. Thay {ex} bằng tên sản phẩm của bạn.", "san-pham.html", "Xem hồ sơ mẫu"),
        ("2", "Research nguyên tắc UXW", f"Research nguyên tắc UXW cho {ex}",
         "Không bắt buộc. Agent xem app tương tự, đề xuất nguyên tắc kèm ảnh, bạn duyệt từng nguyên tắc.", "research.html", "Xem research mẫu"),
        ("3", "Viết copy", f"Viết copy hộp thoại xác nhận xóa trò chuyện cho {ex}",
         "Nhận bản tiếng Việt và tiếng Anh, kèm các nguyên tắc đã theo. Copy được lưu lại.", "ket-qua.html", "Xem copy đã viết"),
        ("4", "Cập nhật trang này", "Cập nhật platform",
         "Sau khi thêm sản phẩm, duyệt nguyên tắc hoặc viết màn mới, gõ câu này rồi tải lại trang.", None, None),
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
                   f'Mỗi khi sửa nguyên tắc, Agent viết lại các màn mẫu này để chắc nguyên tắc mới không làm copy tệ đi.</p>'
                   f'<details><summary>Chi tiết lần gần nhất</summary><p>{esc(ev["label"])}</p><ul>{rows}</ul></details></section>')
    return f'''
<section class="hero home">
  <div class="blobs"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
  <p class="eyebrow">UX Writing Platform</p>
  <h1>Viết UXW nhất quán, dựa trên research và nguyên tắc rõ ràng</h1>
  <p class="lead">Research UXW từ các sản phẩm tương tự, xây dựng nguyên tắc UXW và để Agent áp dụng chúng khi viết microcopy cho sản phẩm.</p>
  <div class="cta"><a class="pill dark" href="#bat-dau">Cách bắt đầu</a><a class="pill" href="ket-qua.html">Xem copy đã viết</a></div>
</section>
<section class="stats">
  <div class="stat"><b>{len(products)}</b><span>sản phẩm</span></div>
  <div class="stat"><b>{len(outputs)}</b><span>màn đã viết</span></div>
  <div class="stat"><b>{len(general["rules"])}</b><span>nguyên tắc UXW chung, {n_lock} nguyên tắc 🔒 không đổi được</span></div>
  <div class="stat"><b>{n_dom}</b><span>nguyên tắc UXW theo domain</span></div>
  <div class="stat"><b>{n_prod}</b><span>nguyên tắc UXW của sản phẩm</span></div>
  <div class="stat"><b>{pending}</b><span>nguyên tắc đề xuất chờ duyệt</span></div>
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
      <li>Gõ yêu cầu vào ô chat bằng tiếng Việt bình thường, như nhắn cho đồng nghiệp. Thiếu thông tin thì Agent sẽ hỏi lại.</li>
    </ol></div>
  </div>
  <div class="steps">{step_html}</div>
</section>
<p class="eyebrow center">Sản phẩm đã có</p>
<section class="prods">{prod_html}</section>
<section class="card flow">
  <p class="eyebrow">Khi bạn nhờ viết copy, Agent làm gì</p>
  <ol class="flow-list">
    <li><b>Hiểu yêu cầu</b><span>màn nào, sản phẩm nào</span></li>
    <li><b>Kiểm tra hồ sơ</b><span>thiếu thông tin bắt buộc thì hỏi bạn trước</span></li>
    <li><b>Đọc nguyên tắc UXW chung</b><span>luôn đọc</span></li>
    <li><b>Đọc nguyên tắc UXW theo domain</b><span>nếu domain của sản phẩm đã có nguyên tắc</span></li>
    <li><b>Đọc hồ sơ sản phẩm</b><span>giọng văn, thuật ngữ, nguyên tắc riêng. Không đọc nguyên tắc research chưa duyệt</span></li>
    <li><b>Viết và lưu</b><span>bản vi + en, tự kiểm, ghi lại nguyên tắc đã theo</span></li>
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
    print(f"  {len(products)} sản phẩm, {len(general['rules'])} nguyên tắc chung, {sum(len(d['rules']) for d in domains)} nguyên tắc domain, {len(outputs)} màn đã viết")


if __name__ == "__main__":
    main()
