#!/usr/bin/env python3
"""Пересобирает dashboard.html из agent_state.json."""
import json, html

def esc(s): return html.escape(str(s))

def build():
    s = json.load(open("agent_state.json", encoding="utf-8"))
    g = s["goal"]; p = s["pipeline"]
    pct = min(100, round(g["current_mrr_kzt"] / g["target_kzt_month"] * 100, 1))
    infra = "".join(
        f'<div class="row"><span class="dot ok"></span><b>{esc(i["name"])}</b>'
        f'{f" — <a href=\'{esc(i["url"])}\'>{esc(i["url"])}</a>" if i.get("url") else ""}'
        f'<span class="st">{esc(i["status"])}</span></div>' for i in s["infrastructure"])
    log = "".join(f'<li><span class="t">{esc(l["t"])}</span> {esc(l["action"])}</li>' for l in s["log"])
    nxt = "".join(f'<li>{esc(n)}</li>' for n in s["next_steps"])
    steps = [("Лиды", p["leads_total"]), ("Outreach", p["outreach_sent"]), ("Ответы", p["replies"]),
             ("Демо", p["demos"]), ("Оплата", p["paid"])]
    funnel = "".join(f'<div class="fstep"><div class="fnum">{v}</div><div class="flab">{esc(k)}</div></div>' for k, v in steps)
    page = f"""<!DOCTYPE html><html lang=ru><head><meta charset=utf-8>
<title>Панель AI Founder</title><style>
body{{background:#0d1117;color:#e6edf3;font:15px/1.5 system-ui;margin:0;padding:24px}}
h1{{font-size:22px}} .grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.card{{background:#161b22;border:1px solid #30363d;border-radius:10px;padding:16px;margin-bottom:16px}}
.bar{{height:14px;background:#21262d;border-radius:7px;overflow:hidden;margin:8px 0}}
.fill{{height:100%;width:{pct}%;background:linear-gradient(90deg,#238636,#2ea043)}}
.big{{font-size:30px;font-weight:700;color:#3fb950}} .muted{{color:#8b949e;font-size:13px}}
.row{{display:flex;gap:8px;align-items:center;padding:6px 0;border-bottom:1px solid #21262d}}
.dot{{width:9px;height:9px;border-radius:50%;background:#3fb950;flex:none}} .st{{margin-left:auto;color:#8b949e;font-size:13px}}
a{{color:#58a6ff}} ul{{margin:6px 0;padding-left:20px}} li{{margin:4px 0}}
.funnel{{display:flex;gap:10px}} .fstep{{flex:1;text-align:center;background:#21262d;border-radius:8px;padding:10px}}
.fnum{{font-size:24px;font-weight:700}} .flab{{color:#8b949e;font-size:12px}}
.t{{color:#8b949e;font-size:12px;margin-right:6px}}
</style></head><body>
<h1>🛰️ Панель AI Founder <span class=muted>обновлено {esc(s['updated'])}</span></h1>
<div class=grid>
<div><div class=card><div class=muted>Цель: стабильный доход</div>
<div class=big>{g['current_mrr_kzt']:,} / {g['target_kzt_month']:,} ₸/мес ({pct}%)</div>
<div class=bar><div class=fill></div></div>
<div class=muted>Прайс: лендинг 30к · бот 60к · пакет 80к ₸ → нужно 4–6 клиентов</div></div>
<div class=card><div class=muted>Воронка продаж</div><div class=funnel>{funnel}</div></div></div>
<div><div class=card><b>Инфраструктура (24/7)</b>{infra}</div>
<div class=card><b>Журнал действий</b><ul>{log}</ul></div></div>
</div>
<div class=card><b>Следующие шаги (автопилот)</b><ul>{nxt}</ul></div>
</body></html>"""
    open("dashboard.html", "w", encoding="utf-8").write(page)
    print("dashboard.html обновлён")

if __name__ == "__main__":
    build()
