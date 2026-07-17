#!/usr/bin/env python3
"""Render a value-chain scorecard.json into a dark investor-panel HTML dashboard.

Usage:  python scripts/render.py <scorecard.json> [output.html]

Code is dumb on purpose: it only visualizes the JSON the LLM filled. All scoring
and judgment live in SKILL.md. Missing optional fields degrade gracefully.
"""
import sys, json, html, io

# Windows consoles default to gbk; force utf-8 so prints don't crash.
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
except Exception:
    pass

Q = [("q1_size", "Q1 规模/增速"), ("q2_structure", "Q2 竞争结构"),
     ("q3_profit", "Q3 利润池"), ("q4_power", "Q4 话语权/护城河")]
POS_ORDER = {"upstream": 0, "midstream": 1, "downstream": 2, "end": 3}
POS_LABEL = {"upstream": "上游", "midstream": "中游", "downstream": "下游", "end": "终端"}
ROLE_LABEL = {"core": "核心", "offense": "进攻", "satellite": "卫星"}


def esc(x):
    return html.escape(str(x)) if x is not None else ""


def score_cls(s):
    try:
        s = int(s)
    except (TypeError, ValueError):
        return ""
    return {5: "s5", 4: "s4", 3: "s3", 2: "s2", 1: "s2"}.get(s, "")


def conf_badge(c):
    c = (c or "").lower()
    label = {"high": "高", "med": "中", "low": "低"}.get(c, c or "?")
    return f'<span class="conf {esc(c)}">{esc(label)}</span>'


def render(d):
    chain = esc(d.get("chain", "产业链分析"))
    parts = [HEAD.replace("{{TITLE}}", chain)]
    parts.append(f'<div class="kicker">产业链投资 · 评分卡</div>')
    parts.append(f"<h1>{chain}</h1>")
    sub = []
    if d.get("scope_note"): sub.append(esc(d["scope_note"]))
    meta = []
    if d.get("archetype"): meta.append("原型: " + esc(d["archetype"]))
    if d.get("as_of"): meta.append("数据截至 " + esc(d["as_of"]))
    if d.get("lenses_used"): meta.append("透镜: " + esc(", ".join(d["lenses_used"])))
    parts.append(f'<div class="sub">{" · ".join(sub)}</div>')
    if meta:
        parts.append(f'<div class="meta">{" &nbsp;|&nbsp; ".join(meta)}</div>')

    # ---- chain map ----
    nodes = sorted(d.get("nodes", []), key=lambda n: POS_ORDER.get(n.get("position"), 9))
    parts.append('<h2><span class="tag">S1</span>产业链地图 &amp; 价值量分布</h2>')
    parts.append('<div class="map">')
    for n in nodes:
        vc = " vc" if n.get("value_capture") else (" veto" if n.get("veto") else "")
        parts.append(f'<div class="mnode{vc}"><div class="pos">{esc(POS_LABEL.get(n.get("position",""), n.get("position","")))}</div>'
                     f'<b>{esc(n.get("name",""))}</b>'
                     f'<small>{esc(n.get("dollar_share_note",""))}</small></div>')
    parts.append('</div>')

    # ---- scorecard table ----
    parts.append('<h2><span class="tag">S2</span>四问评分卡</h2>')
    parts.append('<table><thead><tr><th>环节</th>'
                 + "".join(f"<th>{lbl}</th>" for _, lbl in Q)
                 + '<th>结论</th></tr></thead><tbody>')
    for n in nodes:
        sc = n.get("scores", {})
        row = [f'<td><b>{esc(n.get("name",""))}</b></td>']
        for key, _ in Q:
            cell = sc.get(key, {})
            v = cell.get("score", "")
            row.append(f'<td class="score {score_cls(v)}">{esc(v)}</td>')
        if n.get("veto"):
            verdict = '<span class="no">短板否决</span>'
        elif n.get("value_capture"):
            verdict = '<span class="ok">价值捕获</span>'
        else:
            verdict = '<span class="mid">—</span>'
        row.append(f"<td>{verdict}</td>")
        cls = ' class="demoted"' if n.get("veto") else ""
        parts.append(f"<tr{cls}>" + "".join(row) + "</tr>")
    parts.append("</tbody></table>")

    # evidence + notes per node
    for n in nodes:
        sc = n.get("scores", {})
        ev = []
        for key, lbl in Q:
            c = sc.get(key, {})
            if not c:
                continue
            extra = ""
            if key == "q3_profit" and (c.get("current") or c.get("midcycle")):
                extra = f' <i>(当前: {esc(c.get("current",""))} / 中周期: {esc(c.get("midcycle",""))})</i>'
            if key == "q4_power":
                if c.get("moat_type"):
                    extra += f' <i>护城河: {esc(", ".join(c["moat_type"]))}</i>'
                if c.get("erosion"):
                    extra += f' <i>侵蚀: {esc(c["erosion"])}</i>'
            ev.append(f'<li><b>{lbl} = {esc(c.get("score",""))}</b> {conf_badge(c.get("confidence"))} '
                      f'{esc(c.get("evidence",""))}{extra} <span class="src">{esc(c.get("source",""))}</span></li>')
        if ev or n.get("method_note"):
            parts.append(f'<details><summary>{esc(n.get("name",""))} — 证据</summary>')
            if ev:
                parts.append("<ul>" + "".join(ev) + "</ul>")
            if n.get("method_note"):
                parts.append(f'<div class="note"><span class="lbl">方法笔记</span>{esc(n["method_note"])}</div>')
            parts.append("</details>")

    # ---- value capture verdict ----
    vcn = d.get("value_capture_nodes", [])
    if vcn:
        parts.append('<h2><span class="tag">S3</span>价值捕获环节</h2>')
        parts.append('<div class="verdict">' +
                     "".join(f'<span class="chip">{esc(x)}</span>' for x in vcn) + "</div>")

    # ---- companies ----
    comps = d.get("companies", [])
    if comps:
        parts.append('<h2><span class="tag">S5–S6</span>公司清单</h2>')
        parts.append('<table><thead><tr><th>公司</th><th>环节</th><th>角色</th>'
                     '<th>份额 / 毛利 / 增速</th><th>逻辑</th><th>买入纪律</th>'
                     '<th>风险</th></tr></thead><tbody>')
        for c in comps:
            m = c.get("metrics", {})
            mtxt = " / ".join(filter(None, [esc(m.get("share","")), esc(m.get("margin","")), esc(m.get("growth",""))]))
            tk = f' <span class="tk">{esc(c.get("ticker",""))}</span>' if c.get("ticker") else ""
            risks = "<br>".join("• " + esc(r) for r in c.get("risks", []))
            parts.append(f'<tr><td><b>{esc(c.get("name",""))}</b>{tk}</td>'
                         f'<td>{esc(c.get("node",""))}</td>'
                         f'<td><span class="role {esc(c.get("role",""))}">{esc(ROLE_LABEL.get(c.get("role",""), c.get("role","")))}</span></td>'
                         f'<td>{mtxt}</td><td>{esc(c.get("thesis",""))}</td>'
                         f'<td>{esc(c.get("buy_discipline",""))}</td><td>{risks}</td></tr>')
        parts.append("</tbody></table>")

    if d.get("chain_risk"):
        parts.append(f'<div class="note crit"><span class="lbl">全链共担风险</span>{esc(d["chain_risk"])}</div>')

    # ---- sources ----
    if d.get("sources"):
        parts.append('<hr><div class="sources"><b>信息来源</b><ul>')
        for s in d["sources"]:
            url, lbl = esc(s.get("url", "")), esc(s.get("label", s.get("url", "")))
            parts.append(f'<li><a href="{url}">{lbl}</a></li>' if url else f"<li>{lbl}</li>")
        parts.append("</ul></div>")

    parts.append(f'<div class="foot">value-chain-investing · {chain}</div>')
    parts.append("</div></body></html>")
    return "\n".join(parts)


HEAD = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{TITLE}}</title><style>
:root{--bg:#0f1419;--panel:#1a2129;--panel2:#212b35;--ink:#e6edf3;--muted:#9aa7b4;
--line:#2d3a47;--accent:#4ea1ff;--green:#3fb950;--amber:#d29922;--red:#f85149;}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",sans-serif;line-height:1.7}
.wrap{max-width:1040px;margin:0 auto;padding:44px 24px 80px}
.kicker{color:var(--accent);font-weight:600;letter-spacing:.08em;font-size:13px;text-transform:uppercase}
h1{font-size:28px;margin:8px 0 6px}.sub{color:var(--muted);font-size:15px}
.meta{color:var(--muted);font-size:13px;margin-top:6px}
h2{font-size:21px;margin:42px 0 10px}h2 .tag{display:inline-block;background:var(--accent);
color:#04121f;font-size:13px;font-weight:700;padding:2px 9px;border-radius:6px;margin-right:10px;vertical-align:middle}
.map{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0}
.mnode{flex:1;min-width:170px;background:var(--panel2);border:1px solid var(--line);
border-radius:10px;padding:12px}.mnode.vc{border-color:var(--green);box-shadow:0 0 0 1px var(--green) inset}
.mnode.veto{opacity:.6}.mnode .pos{color:var(--accent);font-size:11px;text-transform:uppercase;letter-spacing:.06em}
.mnode b{display:block;margin:4px 0}.mnode small{color:var(--muted);font-size:12px}
table{width:100%;border-collapse:collapse;margin:14px 0;font-size:14px}
th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top}
th{background:var(--panel2);color:#cdd9e5}td.score{text-align:center;font-weight:700;font-size:16px}
.s5{background:rgba(63,185,80,.16);color:#6fdc82}.s4{background:rgba(63,185,80,.09);color:#8fd99c}
.s3{background:rgba(210,153,34,.14);color:#e3b341}.s2{background:rgba(248,81,73,.15);color:#ff7b72}
tr.demoted td{opacity:.78}.ok{color:var(--green);font-weight:700}.no{color:var(--red);font-weight:700}.mid{color:var(--muted)}
details{background:var(--panel);border:1px solid var(--line);border-radius:8px;margin:8px 0;padding:6px 14px}
summary{cursor:pointer;color:#cdd9e5;font-size:14px;font-weight:600}
details ul{font-size:13.5px;color:var(--ink)}.src{color:var(--muted);font-size:12px}
.conf{font-size:11px;padding:1px 7px;border-radius:20px;margin-right:4px}
.conf.high{background:rgba(63,185,80,.2);color:#6fdc82}.conf.med{background:rgba(210,153,34,.2);color:#e3b341}
.conf.low{background:rgba(248,81,73,.2);color:#ff7b72}
.verdict{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}
.chip{background:rgba(63,185,80,.16);color:#6fdc82;border:1px solid var(--green);
border-radius:20px;padding:6px 16px;font-weight:600}
.role{font-size:12px;padding:2px 9px;border-radius:20px}
.role.core{background:rgba(78,161,255,.2);color:#7cc0ff}.role.offense{background:rgba(210,153,34,.2);color:#e3b341}
.role.satellite{background:rgba(154,167,180,.2);color:#cdd9e5}
.tk{color:var(--muted);font-size:12px}
.note{background:#1f2d3d;border-left:4px solid var(--accent);border-radius:0 8px 8px 0;padding:12px 16px;margin:12px 0;font-size:14px}
.note .lbl{color:var(--accent);font-weight:700;font-size:12px;display:block;margin-bottom:3px;text-transform:uppercase;letter-spacing:.04em}
.note.crit{background:#2a1719;border-left-color:var(--red)}.note.crit .lbl{color:var(--red)}
.sources{font-size:13px;color:var(--muted)}.sources a{color:var(--accent);text-decoration:none}
hr{border:0;border-top:1px solid var(--line);margin:34px 0}
.foot{color:var(--muted);font-size:13px;margin-top:40px;text-align:center}
</style></head><body><div class="wrap">
"""


def main():
    if len(sys.argv) < 2:
        print("usage: python render.py <scorecard.json> [output.html]")
        sys.exit(1)
    src = sys.argv[1]
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    out = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0].replace("_scorecard", "") + "_report.html"
    with open(out, "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote", out)


if __name__ == "__main__":
    main()
