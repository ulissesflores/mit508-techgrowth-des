# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``output/multi_seed.json`` (the committed per-seed results of the
burst scenario, seeds 42 to 51) and from ``src/config.py``; no number is typed by hand. Claim map ("no
picture without a claim"): the banner and card 1, the share of completed events that meet the 300 ms SLA
(mean of ten seeds); card 2 and the chart, the p99 latency of each seed against the 300 ms target; card 3,
the expected utilisation during the burst (above 1, so the queue grows); card 4, the spread of the p99
between the worst and the best seed.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/mit508-techgrowth-des
"""

# ruff: noqa: C408, ISC004

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>'
        )
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts)
    )
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(
        f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>'
    )
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang))
            if "vars" in spec
            else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(
        f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True)
    )
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [
        (r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]
    ]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get(
            "zero_stub", True
        )  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(
                text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end")
            )
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(
                text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start")
            )
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(
        f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows
    )
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.config import ExperimentConfig


def measure() -> dict:
    """Read every number the pictures show from the committed results and the configuration.

    Returns
    -------
    dict
        Mean SLA compliance and its range over seeds 42 to 51, the mean p99 and its range, the
        spread between the worst and the best seed, the utilisation during the burst and the
        capacity it is computed against, and the p99 of each seed; also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    res = json.loads((ROOT / "output" / "multi_seed.json").read_text(encoding="utf-8"))
    cfg = ExperimentConfig()
    sla, p99 = res["summary"]["sla_compliance_pct"], res["summary"]["p99_latency_ms"]
    servers = cfg.num_cells * cfg.consumers_per_cell
    return {
        "sla_mean": sla["mean"],
        "sla_min": sla["min"],
        "sla_max": sla["max"],
        "p99_mean_s": p99["mean"] / 1000,
        "p99_min_s": p99["min"] / 1000,
        "p99_max_s": p99["max"] / 1000,
        "p99_spread_x": p99["max"] / p99["min"],
        "target_s": res["sla_target_ms"] / 1000,
        "rho": cfg.utilization(cfg.burst_rate_eps),
        "burst_eps": cfg.burst_rate_eps,
        "capacity_eps": servers * 1000 / cfg.mean_service_ms(),
        "seeds": [r["seed"] for r in res["per_seed"]],
        "p99_by_seed_s": [r["p99_latency_ms"] / 1000 for r in res["per_seed"]],
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "sla": fmt(f["sla_mean"], lang, 1),
        "slo": fmt(f["sla_min"], lang, 1),
        "shi": fmt(f["sla_max"], lang, 1),
        "p99": fmt(f["p99_mean_s"], lang, 1),
        "lo": fmt(f["p99_min_s"], lang, 1),
        "hi": fmt(f["p99_max_s"], lang, 1),
        "rho": fmt(f["rho"], lang, 2),
        "rate": fmt(f["burst_eps"], lang, 0),
        "cap": fmt(f["capacity_eps"], lang, 0),
        "n": len(f["seeds"]),
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "mit508-techgrowth-des",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="A burst above capacity: most events miss the SLA",
            tag="The burst runs at {rho} utilisation; over the 60 s scenario {sla}% of events meet the SLA and the p99 averages {p99} s, from {lo} to {hi} s by seed.",
            chips="SimPy discrete-event simulation  ·  Kafka, Flink, Iceberg  ·  one command per result",
            cards=[
                "of completed events meet the 300 ms SLA over the 60 s scenario; mean of {n} seeds, {slo} to {shi}% per seed",
                "mean p99 latency of the scenario, against a 0.3 s event-level threshold; the seeds give {lo} to {hi} s",
                "expected utilisation in the burst: {rate} events/s arrive; capacity without partitions is about {cap}",
                "ratio of the largest to the smallest p99 among the {n} seeds; one seed is not a result",
            ],
            chart_title="p99 latency of each seed in the Black Friday scenario, against the 0.3 s event-level SLA threshold (s)",
            note="Events completed within 60 s, seeds 42 to 51; one simulation per seed, same configuration.",
        ),
        "pt-BR": dict(
            title="Pico acima da capacidade: a maioria dos eventos perde o SLA",
            tag="O pico roda com utilização de {rho}; em 60 s, {sla}% dos eventos cumprem o SLA e o p99 médio é {p99} s, de {lo} a {hi} s por semente.",
            chips="simulação de eventos discretos em SimPy  ·  Kafka, Flink, Iceberg  ·  um comando por resultado",
            cards=[
                "dos eventos concluídos cumprem o SLA de 300 ms no cenário de 60 s; média de {n} sementes, {slo} a {shi}% por semente",
                "de latência p99 média do cenário, contra um limiar de 0,3 s por evento; as sementes dão de {lo} a {hi} s",
                "de utilização esperada no pico: chegam {rate} eventos/s; a capacidade sem partições é cerca de {cap}",
                "razão entre o maior e o menor p99 das {n} sementes; uma semente não é um resultado",
            ],
            chart_title="Latência p99 de cada semente no cenário de Black Friday, contra o limiar de SLA de 0,3 s por evento (s)",
            note="Eventos concluídos em 60 s, sementes 42 a 51; uma simulação por semente, mesma configuração.",
        ),
        "es": dict(
            title="Pico sobre la capacidad: la mayoría de los eventos incumple el SLA",
            tag="El pico corre con utilización de {rho}; en 60 s, el {sla}% de los eventos cumple el SLA y el p99 medio es {p99} s, de {lo} a {hi} s por semilla.",
            chips="simulación de eventos discretos en SimPy  ·  Kafka, Flink, Iceberg  ·  un comando por resultado",
            cards=[
                "de los eventos completados cumple el SLA de 300 ms en 60 s; media de {n} semillas, de {slo} a {shi}% por semilla",
                "de latencia p99 media del escenario, frente a un umbral de 0,3 s por evento; las semillas dan de {lo} a {hi} s",
                "de utilización esperada en el pico: llegan {rate} eventos/s; la capacidad sin particiones es de unos {cap}",
                "razón entre el mayor y el menor p99 de las {n} semillas; una semilla no es un resultado",
            ],
            chart_title="Latencia p99 de cada semilla en el escenario de Black Friday, frente al umbral de SLA de 0,3 s por evento (s)",
            note="Eventos completados en 60 s, semillas 42 a 51; una simulación por semilla, misma configuración.",
        ),
        "it": dict(
            title="Picco oltre la capacità: la maggior parte degli eventi manca lo SLA",
            tag="Il picco gira con un utilizzo di {rho}; in 60 s, il {sla}% degli eventi rispetta lo SLA e il p99 medio è {p99} s, da {lo} a {hi} s per seme.",
            chips="simulazione a eventi discreti in SimPy  ·  Kafka, Flink, Iceberg  ·  un comando per risultato",
            cards=[
                "degli eventi completati rispetta lo SLA di 300 ms in 60 s; media di {n} semi, da {slo} a {shi}% per seme",
                "di latenza p99 media dello scenario, contro una soglia di 0,3 s per evento; i semi danno da {lo} a {hi} s",
                "di utilizzo atteso nel picco: arrivano {rate} eventi/s; la capacità senza partizioni è circa {cap}",
                "rapporto tra il p99 maggiore e il minore degli {n} semi; un seme non è un risultato",
            ],
            chart_title="Latenza p99 di ciascun seme nello scenario Black Friday, contro la soglia di SLA di 0,3 s per evento (s)",
            note="Eventi completati entro 60 s, semi da 42 a 51; una simulazione per seme, stessa configurazione.",
        ),
        "he": dict(
            title="פרץ מעל הקיבולת: רוב האירועים מחמיצים את ה-SLA",
            tag="הפרץ רץ בניצולת של {rho}; ב-60 שניות {sla}% מהאירועים עומדים ב-SLA וה-p99 הממוצע הוא {p99} שניות, בין {lo} ל-{hi} לפי זרע.",
            chips="סימולציית אירועים בדידים ב-SimPy  ·  Kafka, Flink, Iceberg  ·  פקודה אחת לכל תוצאה",
            cards=[
                "מהאירועים שהושלמו עומדים ב-SLA של ‎300 ms‎ ב-60 שניות; ממוצע של {n} זרעים, ‎{slo}–{shi}%‎ לכל זרע",
                "השהיית p99 ממוצעת של התרחיש, מול סף של ‎0.3 s‎ לאירוע; הזרעים נותנים ‎{lo}–{hi} s‎",
                "ניצולת צפויה בפרץ: מגיעים {rate} אירועים בשנייה; הקיבולת ללא חלוקות רשת היא כ-{cap}",
                "היחס בין ה-p99 הגדול לקטן מבין {n} זרעים; זרע אחד אינו תוצאה",
            ],
            chart_title="השהיית p99 של כל זרע בתרחיש Black Friday, מול סף ה-SLA של ‎0.3 s‎ לאירוע (שניות)",
            note="אירועים שהושלמו בתוך 60 שניות, זרעים 42 עד 51; סימולציה אחת לכל זרע, באותה תצורה.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["sla_mean"], lang, 1) + "%", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["p99_mean_s"], lang, 1) + " s", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["rho"], lang, 2), "tone": "neg"},
        {"value": lambda f, lang: fmt(f["p99_spread_x"], lang, 1) + "x", "tone": "ink"},
    ],
    "chart": {
        "decimals": 1,
        "rows": [
            {
                "label": _row(
                    "SLA threshold",
                    "Limiar do SLA",
                    "Umbral del SLA",
                    "Soglia dello SLA",
                    "סף ה-SLA",
                ),
                "value": lambda f: f["target_s"],
                "tone": "acc",
            },
        ]
        + [
            {
                "label": _row(
                    f"Seed {s}", f"Semente {s}", f"Semilla {s}", f"Seme {s}", f"זרע {s}"
                ),
                "value": (lambda f, i=i: f["p99_by_seed_s"][i]),
                "tone": "neg",
            }
            for i, s in enumerate(range(42, 52))
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def main() -> None:
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2) + "\n", encoding="utf-8"
    )
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
