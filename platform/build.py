"""Sinh platform (HTML tĩnh, chỉ đọc) từ dữ liệu trong repo.

    python3 platform/build.py

Đọc rules/, products/, outputs/, hai file required-info.yaml và evals.yaml (chỉ phần tóm tắt),
điền vào platform/template.html, ghi ra platform/dist/. Không sửa tay dist/: chạy lại script.
Chỉ dùng thư viện chuẩn của Python 3 (không cần cài gì).
"""
import html
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "platform"
DIST = HERE / "dist"
RID = r"[GDP](?:-[A-Z]+)?-\d{3}"  # G-001, D-SOC-001, P-ZALO-001

PAGES = [
    ("index.html", "Tổng quan"),
    ("nguyen-tac.html", "Nguyên tắc"),
    ("ket-qua.html", "Kết quả"),
    ("san-pham.html", "Sản phẩm"),
    ("research.html", "Research"),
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
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f"<blockquote>{il(' '.join(buf))}</blockquote>")
            continue
        buf = [s]  # luôn lấy dòng đầu, tránh lặp vô hạn với dòng "|" lẻ không thành bảng
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,6}\s|```|\||>|---$)", lines[i].strip()) and not is_list(lines[i]):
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
            for k in ("Tính năng", "Trạng thái", "Ý định")}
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


# ---------------------------------------------------------------- Render

TIER = {"general": ("Chung", "t-general"), "domain": ("Domain", "t-domain"), "product": ("Sản phẩm", "t-product")}


def tier_chip(r):
    label, cls = TIER[r["tier"]]
    scope = "" if r["tier"] == "general" else f" · {r['scope']}"
    return f'<span class="chip {cls}">{label}{esc(scope)}</span>'


def rule_card(r, id_prefix="", overridden_by=None):
    chips = [tier_chip(r)]
    if r["locked"]:
        chips.append('<span class="chip locked">🔒 locked</span>')
    chips += [f'<span class="chip lang">lang: {esc(l)}</span>' for l in r["lang"]]
    for o in r["overrides"]:
        chips.append(f'<a class="chip rel" href="#{id_prefix}{o.lower()}">ghi đè {o}</a>')
    for e in sorted(set(r["extends"])):
        chips.append(f'<a class="chip rel soft" href="#{id_prefix}{e.lower()}">mở rộng {e}</a>')
    over = ""
    cls = "rule"
    if overridden_by:
        cls += " overridden"
        over = '<p class="over">Bị ghi đè bởi ' + ", ".join(f'<a href="#{id_prefix}{x.lower()}">{x}</a>' for x in overridden_by) + "</p>"
    return (f'<article class="{cls}" id="{id_prefix}{r["anchor"]}" data-id="{r["id"]}">'
            f'<header><span class="rid">{r["id"]}</span><h4>{esc(r["name"])}</h4></header>'
            f'<div class="chips">{"".join(chips)}</div>{over}'
            f'<div class="md">{md(r["body"], r["scope"] if r["tier"] == "product" else None, shift=3)}</div></article>')


def page_rules(general, domains, products):
    tabs = ['<button class="pill on" data-view="tiers">Ba tầng luật</button>']
    tabs += [f'<button class="pill" data-view="merged-{p["slug"]}">Áp dụng cho {esc(p["name"])}</button>' for p in products]
    out = [hero("Nguyên tắc", "Ba tầng luật, một thứ tự ưu tiên",
                "Sản phẩm thắng domain, domain thắng luật chung. Luật 🔒 locked luôn thắng, không tầng nào ghi đè được.",
                blob="a"),
           f'<nav class="tabs" data-tabs>{"".join(tabs)}</nav>']

    # Ba tầng
    tiers = ['<section class="view" data-view="tiers">']
    files = [general] + domains + [p["rules"] for p in products if p["rules"]]
    tiers.append('<div class="toc">' + "".join(
        f'<a class="toc-item" href="#file-{esc(f["scope"])}">{tier_chip({"tier": f["tier"], "scope": f["scope"]})}'
        f'<span>{esc(f["title"])}</span><b>{len(f["rules"])}</b></a>' for f in files) + "</div>")
    for f in files:
        tiers.append(f'<div class="file" id="file-{esc(f["scope"])}"><p class="eyebrow">{TIER[f["tier"]][0]}</p>'
                     f'<h2>{esc(f["title"])}</h2><div class="md intro">{md(f["intro"], shift=2)}</div>')
        group = None
        for r in f["rules"]:
            if r["group"] != group and r["group"]:
                group = r["group"]
                tiers.append(f'<h3 class="group">{esc(group)}</h3>')
            tiers.append(rule_card(r))
        if not f["rules"]:
            tiers.append('<p class="muted">Chưa có luật.</p>')
        tiers.append("</div>")
    tiers.append("</section>")
    out += tiers

    # Gộp theo sản phẩm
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
        counts = [len(general["rules"]), len(layers[1]), len(layers[2])]
        sec = [f'<section class="view" data-view="merged-{p["slug"]}" hidden>',
               f'<div class="stats small">'
               f'<div class="stat"><b>{len(allr)}</b><span>luật áp dụng cho {esc(p["name"])}</span></div>'
               f'<div class="stat"><b>{counts[0]}</b><span>chung</span></div>'
               f'<div class="stat"><b>{counts[1]}</b><span>domain {esc(p["domain"])}{"" if dom else " (chưa có file)"}</span></div>'
               f'<div class="stat"><b>{counts[2]}</b><span>riêng {esc(p["name"])}</span></div>'
               f'<div class="stat"><b>{len(over)}</b><span>luật bị ghi đè</span></div></div>',
               '<h3 class="group">🔒 Locked — luôn thắng</h3>']
        sec += [rule_card(r, pre) for r in locked]
        sec.append('<h3 class="group">Luật thường — theo thứ tự ưu tiên tăng dần: chung → domain → sản phẩm</h3>')
        sec += [rule_card(r, pre, over.get(r["id"])) for r in normal]
        sec.append("</section>")
        out += sec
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


LOCK_ICON = ('<svg class="lk" role="img" aria-label="locked" viewBox="0 0 16 16" width="12" height="12">'
             '<title>Luật locked, không tầng nào ghi đè được</title>'
             '<rect x="3" y="7" width="10" height="7.5" rx="1.8" fill="currentColor"/>'
             '<path d="M5.2 7V5a2.8 2.8 0 0 1 5.6 0v2" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')


def applied_chips(o, prefix=""):
    out = []
    for a in o["applied"]:
        for rid in a["ids"]:
            # Dạng chữ, không dạng viên thuốc, để không bị nhầm là nút bấm trong mock.
            out.append(f'<a href="nguyen-tac.html#{rid.lower()}" title="{esc(a["summary"])}">{rid}</a>'
                       + (LOCK_ICON if a["locked"] else ""))
    return '<p class="applied">' + ", ".join(out) + "</p>"


def output_card(o, pname):
    meta = " · ".join(f"{k}: {esc(v)}" for k, v in o["meta"].items() if v and k != "Ý định")
    intent = f'<p class="intent"><span>Ý định</span>{esc(o["meta"]["Ý định"])}</p>' if o["meta"]["Ý định"] else ""
    notes = f'<details><summary>Ghi chú</summary><div class="md">{md(o["notes"], o["product"], shift=4)}</div></details>' if o["notes"] else ""
    return (f'<article class="card out" id="{o["product"]}-{o["slug"]}">'
            f'<header><p class="eyebrow">{esc(pname)} · {esc(o["component"])}</p><h3>{esc(o["name"])}</h3>'
            f'<p class="muted">{meta}</p></header>{intent}'
            f'<div class="pair">{copy_mock(o["vi"], o["en"], pname)}</div>'
            f'<p class="eyebrow mt">Luật đã áp dụng</p>{applied_chips(o)}{notes}</article>')


def page_results(outputs, products):
    names = {p["slug"]: p["name"] for p in products}
    by_slug = {}
    for o in outputs:
        by_slug.setdefault(o["slug"], []).append(o)
    shared = {s: os_ for s, os_ in by_slug.items() if len({o["product"] for o in os_}) > 1}
    out = [hero("Kết quả", "Cùng một màn, hai giọng khác nhau",
                "Copy đã viết trong Claude Code, mỗi màn một file trong outputs/. Mỗi bản có tiếng Việt và tiếng Anh, kèm luật đã áp dụng.",
                blob="b")]
    filt = ['<button class="pill on" data-filter="all">Tất cả</button>']
    if shared:
        filt.append('<button class="pill" data-filter="compare">So sánh</button>')
    filt += [f'<button class="pill" data-filter="{p["slug"]}">{esc(p["name"])}</button>' for p in products]
    out.append(f'<nav class="tabs" data-filters>{"".join(filt)}</nav>')
    for slug, os_ in sorted(shared.items()):
        head = os_[0]
        cols = "".join(
            f'<div class="cmp-col"><p class="eyebrow">{esc(names.get(o["product"], o["product"]))}</p>'
            f'{copy_mock(o["vi"], o["en"], names.get(o["product"]))}'
            f'<p class="eyebrow mt">Luật đã áp dụng</p>{applied_chips(o)}'
            f'<a class="more" href="#{o["product"]}-{o["slug"]}">Xem chi tiết →</a></div>' for o in os_)
        out.append(f'<section class="card compare" data-group="compare"><p class="eyebrow">So sánh · {esc(head["component"])}</p>'
                   f'<h2>{esc(head["name"])}</h2><p class="muted">{len(os_)} sản phẩm × 2 ngôn ngữ</p>'
                   f'<div class="cmp-grid">{cols}</div></section>')
    for p in products:
        mine = [o for o in outputs if o["product"] == p["slug"]]
        out.append(f'<section data-group="{p["slug"]}"><h2 class="section-title">{esc(p["name"])} <span class="count">{len(mine)}</span></h2>')
        out += [output_card(o, p["name"]) for o in mine] or ['<p class="muted">Chưa có copy nào.</p>']
        out.append("</section>")
    return "\n".join(out)


def page_products(products, req, outputs):
    out = [hero("Sản phẩm", "Mỗi sản phẩm một thư mục",
                "Profile, giọng văn, thuật ngữ và danh mục màn hình mà agent đọc mỗi lần viết copy. Mức đầy đủ đo theo phiếu setup-new-product.",
                blob="c")]
    out.append('<nav class="tabs">' + "".join(f'<a class="pill" href="#{p["slug"]}">{esc(p["name"])}</a>' for p in products) + "</nav>")
    for p in products:
        comp = completeness(p, req)
        req_rows = [c for c in comp if c[2]]
        ok = sum(1 for c in req_rows if c[3])
        opt = [c for c in comp if not c[2]]
        pct = round(100 * ok / len(req_rows)) if req_rows else 0
        unsure = sum(p["files"][f].count("[?]") for f in ("glossary.md", "catalog.yaml", "voice.md"))
        miss = [c for c in comp if not c[3]]
        miss_html = "".join(
            f'<li><code>{esc(c[0])}</code> {esc(c[1])}{" <b>bắt buộc</b>" if c[2] else ""} — <span class="muted">{esc(c[4])}</span></li>'
            for c in miss) or "<li>Đủ hết.</li>"
        f = p["files"]
        cat = p["catalog"]
        feats = cat.get("features") or {}
        frows = []
        for key, ft in feats.items():
            ft = ft or {}
            screens = ft.get("screens") or {}
            beh = ft.get("behavior") or {}
            frows.append(
                f'<tr><td><b>{esc(ft.get("name", key))}</b><br><code>{esc(key)}</code></td>'
                f'<td>{"<br>".join(esc(v) for v in screens.values()) if isinstance(screens, dict) else esc(screens)}</td>'
                f'<td>{", ".join(esc(a) for a in (ft.get("actions") or []))}</td>'
                f'<td>{"".join(f"<p><b>{esc(k)}:</b> {esc(v)}</p>" for k, v in beh.items()) if isinstance(beh, dict) and beh else "<span class=muted>chưa có</span>"}</td></tr>')
        n_out = sum(1 for o in outputs if o["product"] == p["slug"])
        n_rules = len(p["rules"]["rules"]) if p["rules"] else 0
        out.append(f'''
<section class="product" id="{p["slug"]}">
  <div class="card product-head">
    <div>
      <p class="eyebrow">Domain · {esc(p["domain"])}</p>
      <h2 class="big">{esc(p["name"])}</h2>
      <p class="lead">{esc(p["type"])}</p>
      <div class="chips"><span class="chip">Mã luật <b>{esc(p["prefix"])}</b></span>
        <span class="chip">{n_rules} luật riêng</span><span class="chip">{n_out} màn đã viết</span>
        <span class="chip">{len(feats)} tính năng</span>{f'<span class="chip warn">{unsure} mục [?] cần xác nhận</span>' if unsure else ""}</div>
    </div>
    <div class="meter" style="--p:{pct}">
      <div class="ring"><b>{pct}%</b><span>bắt buộc</span></div>
      <p>{ok}/{len(req_rows)} mục bắt buộc · {sum(1 for c in opt if c[3])}/{len(opt)} tùy chọn</p>
    </div>
  </div>
  <details class="card"><summary>Còn thiếu so với phiếu setup ({len(miss)})</summary><ul class="miss">{miss_html}</ul></details>
  <div class="grid2">
    <div class="card md">{md(f["profile.md"], p["slug"])}</div>
    <div class="card md">{md(f["voice.md"], p["slug"])}</div>
  </div>
  <div class="card md">{md(f["glossary.md"], p["slug"])}</div>
  <div class="card"><h3>Catalog — tính năng, màn hình, hành vi</h3>
    <div class="table"><table><thead><tr><th>Tính năng</th><th>Màn hình</th><th>Hành động</th><th>Hành vi đã xác nhận</th></tr></thead>
    <tbody>{"".join(frows)}</tbody></table></div>
    <p class="eyebrow mt">Component</p><div class="chips">{"".join(f'<span class="chip">{esc(c)}</span>' for c in cat.get("components") or [])}</div>
    <p class="eyebrow mt">Trạng thái</p><div class="chips">{"".join(f'<span class="chip">{esc(c)}</span>' for c in cat.get("states") or [])}</div>
  </div>
</section>''')
    return "\n".join(out)


def page_research(products):
    out = [hero("Research", "Luật có dẫn chứng, chờ người duyệt",
                "Luật đề xuất từ sản phẩm tham chiếu. Chỉ luật đã duyệt mới được chép sang rules.md hoặc rules/domains/. Agent không đọc trang này khi viết copy.",
                blob="d")]
    out.append('<nav class="tabs">' + "".join(f'<a class="pill" href="#{p["slug"]}">{esc(p["name"])}</a>' for p in products) + "</nav>")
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
                return f'<a class="imgref" href="{esc(rel(_by[name]))}" target="_blank"><img src="{esc(rel(_by[name]))}" alt="{esc(name)}" loading="lazy"><span>{esc(name)}</span></a>'
            return None

        _ID_PREFIX["research"] = p["slug"]
        body = text.split("\n", 1)[1] if "\n" in text else ""
        pending = sum(int(x) for x in re.findall(r"^\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*(\d+)\s*\|", text, re.M))
        proposals = len(re.findall(r"^#### <a id=\"r-\d+\"", text, re.M))
        rendered = md(body, p["slug"], hook)
        rendered = re.sub(r"(<li>Status:\s*)(đã duyệt|sửa|loại|đề xuất|thay bằng)",
                          lambda m: m.group(1) + f'<span class="chip st-{"ok" if m.group(2) in ("đã duyệt", "sửa") else "no" if m.group(2) == "loại" else "wait"}">{m.group(2)}</span>',
                          rendered)
        # thư viện ảnh theo từng lần
        gal = {}
        for im in imgs:
            gal.setdefault(im.parent.name, []).append(im)
        gallery = "".join(
            f'<div class="gal"><p class="eyebrow">{esc(k)}</p><div class="gal-row">' +
            "".join(f'<a href="{esc(rel(im))}" target="_blank"><img src="{esc(rel(im))}" alt="{esc(im.name)}" loading="lazy"><span>{esc(im.stem)}</span></a>' for im in v) +
            "</div></div>" for k, v in sorted(gal.items(), reverse=True))
        out.append(f'''
<section class="product" id="{p["slug"]}">
  <div class="card product-head">
    <div><p class="eyebrow">Research</p><h2 class="big">{esc(p["name"])}</h2></div>
    <div class="stats small"><div class="stat"><b>{proposals}</b><span>luật đã đề xuất</span></div>
      <div class="stat"><b>{pending}</b><span>còn chờ duyệt</span></div><div class="stat"><b>{len(imgs)}</b><span>ảnh tham chiếu</span></div></div>
  </div>
  <div class="card md research">{rendered if proposals or "Chưa có." not in text else '<p class="muted">Chưa research lần nào.</p>'}</div>
  {f'<div class="card"><h3>Ảnh tham chiếu</h3>{gallery}</div>' if gallery else ""}
</section>''')
        _ID_PREFIX.pop("research", None)
    return "\n".join(out)


def page_home(general, domains, products, outputs, ev):
    n_dom = sum(len(d["rules"]) for d in domains)
    n_prod = sum(len(p["rules"]["rules"]) for p in products if p["rules"])
    n_lock = sum(1 for r in general["rules"] if r["locked"])
    pending = 0
    for p in products:
        pending += sum(int(x) for x in re.findall(r"^\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*(\d+)\s*\|", p["files"]["research.md"], re.M))
    shared = len({o["slug"] for o in outputs if sum(1 for x in outputs if x["slug"] == o["slug"]) > 1})
    steps = [
        ("01", "Setup sản phẩm", "Setup sản phẩm mới: {tên}", "Agent phỏng vấn, ghi profile, giọng văn, thuật ngữ, catalog vào products/{x}/."),
        ("02", "Research luật", "Research luật cho {tên}", "Tùy chọn. Đề xuất luật có dẫn chứng từ app tham chiếu, bạn duyệt từng luật."),
        ("03", "Viết copy", "Viết copy hộp thoại xác nhận xóa … cho {tên}", "Song ngữ vi + en, theo đúng luật ba tầng, lưu vào outputs/{x}/."),
        ("04", "Thêm sản phẩm", "Setup sản phẩm mới: {tên khác}", "Mỗi sản phẩm một bộ giọng và luật riêng, dùng chung luật nền."),
    ]
    step_html = "".join(f'<div class="card step"><span class="num">{n}</span><h3>{t}</h3><p class="cmd">“{esc(c)}”</p><p class="muted">{esc(d)}</p></div>' for n, t, c, d in steps)
    prod_html = "".join(
        f'<a class="card prod" href="san-pham.html#{p["slug"]}"><p class="eyebrow">{esc(p["domain"])}</p><h3>{esc(p["name"])}</h3>'
        f'<p class="muted">{esc(p["type"])}</p><span class="more">Xem sản phẩm →</span></a>' for p in products)
    ev_html = ""
    if ev and ev.get("runs"):
        rows = "".join(f'<li><b>{esc(k)}</b> {esc(v)}</li>' for k, v in ev["lines"])
        ev_html = (f'<div class="card eval"><p class="eyebrow">Eval gần nhất · run {ev["last"]} · {esc(ev["date"])}</p>'
                   f'<h3>{esc(ev["label"])}</h3><ul>{rows}</ul><p class="muted">{ev["cases"]} màn mẫu trong evals.yaml, {ev["runs"]} lần chạy. Chạy lại sau mỗi lần sửa luật để so trước / sau.</p></div>')
    return f'''
<section class="hero home">
  <div class="blobs"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>
  <p class="eyebrow">UX Writing Platform</p>
  <h1>Dặn một lần.<br>Viết bao nhiêu màn cũng đúng giọng.</h1>
  <p class="lead">Repo chạy trên Claude Code. Agent đọc đúng luật của từng sản phẩm, viết song ngữ tiếng Việt và tiếng Anh, và nêu luật đã áp dụng. Trang này chỉ để xem — mọi thao tác diễn ra trong Claude Code.</p>
  <div class="cta"><a class="pill dark" href="ket-qua.html">Xem kết quả</a><a class="pill" href="nguyen-tac.html">Xem nguyên tắc</a></div>
</section>
<section class="stats">
  <div class="stat"><b>{len(products)}</b><span>sản phẩm</span></div>
  <div class="stat"><b>{len(general["rules"])}</b><span>luật chung · {n_lock} locked</span></div>
  <div class="stat"><b>{n_dom}</b><span>luật domain · {len(domains)} domain</span></div>
  <div class="stat"><b>{n_prod}</b><span>luật riêng sản phẩm</span></div>
  <div class="stat"><b>{len(outputs)}</b><span>màn đã viết · {shared} màn so sánh</span></div>
  <div class="stat"><b>{pending}</b><span>luật research chờ duyệt</span></div>
</section>
<p class="eyebrow center">Cách dùng</p>
<h2 class="center">Bốn câu chat trong Claude Code</h2>
<section class="steps">{step_html}</section>
<p class="eyebrow center">Sản phẩm</p>
<section class="prods">{prod_html}</section>
{ev_html}
<section class="card flow">
  <p class="eyebrow">Agent đọc gì khi viết copy cho sản phẩm X</p>
  <ol class="flow-list">
    <li><b>CLAUDE.md</b><span>nhận ra task, gọi skill write-microcopy</span></li>
    <li><b>Kiểm tra onboard</b><span>thiếu thông tin bắt buộc thì chuyển sang setup</span></li>
    <li><b>rules/general.md</b><span>luật chung, luôn đọc</span></li>
    <li><b>rules/domains/{{domain}}.md</b><span>nếu có</span></li>
    <li><b>products/X/</b><span>profile, voice, glossary, rules, catalog — không đọc research</span></li>
    <li><b>outputs/X/</b><span>viết vi + en, tự kiểm, lưu, nêu luật</span></li>
  </ol>
</section>'''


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
    built = datetime.now().strftime("%d/%m/%Y %H:%M")
    for fname, content in pages.items():
        title = dict(PAGES)[fname]
        nav = "".join(f'<a href="{f}"{" class=on" if f == fname else ""}>{t}</a>' for f, t in PAGES)
        page = (tpl.replace("{{title}}", esc(title)).replace("{{nav}}", nav)
                .replace("{{content}}", content).replace("{{built}}", built))
        (DIST / fname).write_text(page, encoding="utf-8")
    print(f"Đã build {len(pages)} trang vào {DIST.relative_to(ROOT)}/ — mở platform/dist/index.html")
    print(f"  {len(products)} sản phẩm, {len(general['rules'])} luật chung, {sum(len(d['rules']) for d in domains)} luật domain, {len(outputs)} màn đã viết")


if __name__ == "__main__":
    main()
