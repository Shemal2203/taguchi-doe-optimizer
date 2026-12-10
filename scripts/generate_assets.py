"""Generate data-driven SVG chart for Taguchi DOE Main-Effects S/N and ANOVA breakdown."""

from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

from taguchi_doe.examples import run_promo_l9_case_study


def generate_taguchi_svg(output_path: Path) -> dict:
    study = run_promo_l9_case_study(seed=2203)
    res = study["result"]
    effects = res["factor_effects"]
    anova_rows = [r for r in res["anova"] if not r["pooled_into_error"]]
    # Order ANOVA bars: unpooled factors sorted by contribution desc, then Residual/Error
    sig_rows = sorted([r for r in anova_rows if "Residual" not in r["source"]], key=lambda x: x["contribution_pct"], reverse=True)
    err_rows = [r for r in anova_rows if "Residual" in r["source"]]
    ordered_anova = sig_rows + err_rows

    all_sn = [v for fe in effects for v in fe["mean_sn_by_level"].values()]
    sn_min = min(all_sn) - 0.18
    sn_max = max(all_sn) + 0.18

    lines: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 420" width="920" height="420" role="img" aria-label="Taguchi L9 Main Effects Signal-to-Noise and ANOVA Contribution">',
        "  <defs>",
        '    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">',
        '      <stop offset="0%" stop-color="#0B1628"/>',
        '      <stop offset="100%" stop-color="#0D1D35"/>',
        "    </linearGradient>",
        "  </defs>",
        '  <rect x="0" y="0" width="920" height="420" rx="12" fill="url(#bgGrad)" stroke="#1E3454" stroke-width="1.5"/>',
        # Header
        '  <rect x="24" y="20" width="4" height="36" rx="2" fill="#E5B45B"/>',
        '  <text x="38" y="36" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="17" font-weight="700">Taguchi L9 Experimental Design: S/N Main Effects &amp; ANOVA</text>',
        '  <text x="38" y="54" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="11.5">Commercial promo economy optimization · Larger-is-Better S/N (dB) · 4 noise regimes</text>',
        '  <rect x="652" y="22" width="244" height="28" rx="14" fill="#10203A" stroke="#E5B45B" stroke-width="1"/>',
        f'  <text x="774" y="40" text-anchor="middle" fill="#E5B45B" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="11" font-weight="700">{res["trial_count"]} trials vs. {res["full_factorial_trials"]} full-factorial (-{res["trial_reduction_pct"]:.1f}%)</text>',
        # Left panel: 4-factor S/N Main Effects plot
        '  <rect x="24" y="72" width="484" height="310" rx="8" fill="#10203A" stroke="#1D3251" stroke-width="1"/>',
        '  <text x="40" y="95" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="13" font-weight="700">Main-Effects Plot for Mean S/N Ratio (dB)</text>',
        '  <text x="40" y="112" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10.5">Gold nodes mark optimal level per factor; dashed line = grand mean S/N</text>',
    ]

    px0, py0, pw, ph = 64, 130, 426, 200

    def sy(val: float) -> float:
        return py0 + ph - ((val - sn_min) / (sn_max - sn_min)) * ph

    # Horizontal gridlines
    for frac in (0.0, 0.33, 0.67, 1.0):
        gy = py0 + ph - frac * ph
        gval = sn_min + frac * (sn_max - sn_min)
        lines.extend([
            f'  <line x1="{px0}" y1="{gy:.1f}" x2="{px0 + pw}" y2="{gy:.1f}" stroke="#1D3251" stroke-width="1"/>',
            f'  <text x="{px0 - 6}" y="{gy + 3:.1f}" text-anchor="end" fill="#6F86A6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="9.5">{gval:.2f}</text>',
        ])

    # Grand mean S/N line
    mean_y = sy(res["overall_mean_sn"])
    lines.extend([
        f'  <line x1="{px0}" y1="{mean_y:.1f}" x2="{px0 + pw}" y2="{mean_y:.1f}" stroke="#8FA6C6" stroke-width="1" stroke-dasharray="4,3" opacity="0.85"/>',
        f'  <text x="{px0 + pw}" y="{mean_y - 4:.1f}" text-anchor="end" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="9.5">Mean {res["overall_mean_sn"]:.2f} dB</text>',
    ])

    # 4 factor sub-panels across px0..px0+pw
    sub_w = pw / 4.0
    short_names = {
        "Offer_Mechanic": "Offer",
        "Reward_Tier": "Reward",
        "Cadence": "Cadence",
        "Delivery_Channel": "Channel",
    }
    short_lvls = {
        "Flat Credit": "Flat",
        "Tiered Multiplier": "Mult",
        "Loss-Back Rebate": "Reb",
        "$15": "$15",
        "$30": "$30",
        "$50": "$50",
        "Weekly": "Wkly",
        "Biweekly": "Biwk",
        "Weekend-Only": "Wknd",
        "SMS + App": "SMS",
        "On-Site Kiosk": "Kiosk",
        "Email": "Mail",
    }

    for f_idx, fe in enumerate(effects):
        bx = px0 + f_idx * sub_w
        if f_idx > 0:
            lines.append(f'  <line x1="{bx:.1f}" y1="{py0}" x2="{bx:.1f}" y2="{py0 + ph}" stroke="#1A2D49" stroke-width="1"/>')

        pts: list[tuple[float, float, str, bool]] = []
        for l_idx, lvl in enumerate(fe["levels"]):
            cx = bx + 18 + l_idx * ((sub_w - 36) / 2.0)
            val = fe["mean_sn_by_level"][lvl]
            cy = sy(val)
            is_opt = lvl == fe["optimal_level"]
            pts.append((cx, cy, lvl, is_opt))

        poly_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)
        lines.append(f'  <polyline fill="none" stroke="#22C1C3" stroke-width="2.2" points="{poly_pts}"/>')
        lines.append(
            f'  <text x="{bx + sub_w / 2:.1f}" y="{py0 + ph + 16}" text-anchor="middle" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10.5" font-weight="700">{escape(short_names.get(fe["factor"], fe["factor"]))}</text>'
        )

        for cx, cy, lvl, is_opt in pts:
            col = "#E5B45B" if is_opt else "#22C1C3"
            rad = 4.6 if is_opt else 3.4
            lines.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad}" fill="{col}" stroke="#0B1628" stroke-width="1.2"/>')
            lbl = short_lvls.get(lvl, lvl[:4])
            lbl_col = "#E5B45B" if is_opt else "#8FA6C6"
            lines.append(
                f'  <text x="{cx:.1f}" y="{py0 + ph + 30}" text-anchor="middle" fill="{lbl_col}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="9" font-weight="{"700" if is_opt else "400"}">{escape(lbl)}</text>'
            )

    # Optimal confirmation strip inside bottom of left panel
    opt_str = " · ".join(f"{short_names.get(k, k)}={v}" for k, v in res["optimal_combination"].items())
    lines.append(
        f'  <text x="40" y="374" fill="#38D39F" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10.5" font-weight="600">Optimal: {escape(opt_str)}</text>'
    )

    # Right panel: ANOVA % Contribution & Confirmation Gain
    lines.extend([
        '  <rect x="524" y="72" width="372" height="310" rx="8" fill="#10203A" stroke="#1D3251" stroke-width="1"/>',
        '  <text x="540" y="95" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="13" font-weight="700">ANOVA Factor Contribution (P%)</text>',
        '  <text x="540" y="112" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10.5">Delivery_Channel pooled into residual error (df=2)</text>',
    ])

    bar_colors = ["#22C1C3", "#E5B45B", "#38D39F", "#6F86A6"]
    for idx, row in enumerate(ordered_anova):
        y = 132 + idx * 42
        name = "Error (Pooled Ch.)" if "Residual" in row["source"] else row["source"].replace("_", " ")
        bar_w = max(4, round(190 * (row["contribution_pct"] / 100.0)))
        col = bar_colors[idx % len(bar_colors)]
        f_txt = f"F={row['f_ratio']:.1f}" if row["f_ratio"] is not None else "pooled"
        lines.extend([
            f'  <text x="540" y="{y + 12}" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="11" font-weight="600">{escape(name)}</text>',
            f'  <text x="540" y="{y + 26}" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="9.5">SS={row["ss"]:.3f} · df={row["df"]} · {escape(f_txt)}</text>',
            f'  <rect x="656" y="{y + 6}" width="170" height="12" rx="3" fill="#0B1628"/>',
            f'  <rect x="656" y="{y + 6}" width="{round(bar_w * 170 / 190)}" height="12" rx="3" fill="{col}"/>',
            f'  <text x="880" y="{y + 16}" text-anchor="end" fill="{col}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="11.5" font-weight="700">{row["contribution_pct"]:.2f}%</text>',
        ])

    # Confirmation card at bottom right
    lines.extend([
        '  <rect x="540" y="304" width="340" height="62" rx="6" fill="#0B1628" stroke="#1D3251" stroke-width="1"/>',
        '  <text x="554" y="324" fill="#8FA6C6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10" font-weight="700">CONFIRMATION S/N PREDICTION</text>',
        f'  <text x="554" y="348" fill="#F4F7FB" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="15" font-weight="700">{res["overall_mean_sn"]:.2f} dB → {res["predicted_opt_sn"]:.2f} dB</text>',
        f'  <text x="866" y="348" text-anchor="end" fill="#38D39F" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="14" font-weight="700">+{res["predicted_gain_db"]:.2f} dB</text>',
        # Footer
        '  <text x="24" y="403" fill="#6F86A6" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10">Pure Python 3.12 Taguchi Orthogonal Array Engine (L4/L8/L9/L16/L18) · Seed 2203 · Shemal Dave, PhD, PMP</text>',
        '  <text x="896" y="403" text-anchor="end" fill="#E5B45B" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, Helvetica, Arial, sans-serif" font-size="10" font-weight="600">dr-danalytics.com/about</text>',
        "</svg>",
    ])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return res


if __name__ == "__main__":
    out_file = Path(__file__).resolve().parents[1] / "assets" / "taguchi_main_effects_anova.svg"
    res = generate_taguchi_svg(out_file)
    print(json.dumps(res, indent=2))
