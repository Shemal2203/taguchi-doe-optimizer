# Taguchi Orthogonal Array DOE Optimizer

[![CI](https://github.com/Shemal2203/taguchi-doe-optimizer/actions/workflows/ci.yml/badge.svg)](https://github.com/Shemal2203/taguchi-doe-optimizer/actions/workflows/ci.yml)
[![Live Web Lab](https://img.shields.io/badge/Live%20Web%20Lab-shemal2203.github.io-38D39F?style=flat-square)](https://shemal2203.github.io/taguchi-doe-optimizer/)
![Python 3.12](https://img.shields.io/badge/Python-3.12%20Stdlib-306998?style=flat-square&logo=python&logoColor=white)
![Arrays L4 L8 L9 L16 L18](https://img.shields.io/badge/Arrays-L4%20%C2%B7%20L8%20%C2%B7%20L9%20%C2%B7%20L16%20%C2%B7%20L18-176A73?style=flat-square)
![License MIT](https://img.shields.io/badge/License-MIT-E5B45B?style=flat-square)

> **Live Interactive Browser Lab:** [**Launch Taguchi DOE & ANOVA Studio →**](https://shemal2203.github.io/taguchi-doe-optimizer/) *(interactive L8, L9, and L18 optimizer hosted on GitHub Pages)*

> **Statistical Foundation:** Rooted in doctoral Taguchi-method optimization (PhD, Marwadi University) and applied to both engineering tolerances and commercial promotional experimentation — replacing costly one-factor-at-a-time trials with balanced orthogonal designs.

Pure-Python 3.12 engine supporting **`L4`, `L8`, `L9`, `L16`, and `L18` mixed-level orthogonal arrays**, mathematical pairwise orthogonality validation, all three Signal-to-Noise ($S/N$) objectives, **ANOVA contribution breakdown with automatic error pooling**, and **additive confirmation prediction**.

<p align="center">
  <a href="https://shemal2203.github.io/taguchi-doe-optimizer/">
    <img src="./assets/taguchi_main_effects_anova.svg" alt="Taguchi L9 Main Effects Signal-to-Noise and ANOVA Contribution" width="100%" />
  </a>
</p>

## Signal-to-Noise Formulations (dB)

- **Larger-is-Better** (revenue lift, throughput, strength): $\eta = -10 \log_{10}\!\left(\frac{1}{n}\sum_{i=1}^n \frac{1}{y_i^2}\right)$
- **Smaller-is-Better** (defects, variance, latency): $\eta = -10 \log_{10}\!\left(\frac{1}{n}\sum_{i=1}^n y_i^2\right)$
- **Nominal-is-Best** (target tolerances): $\eta = 10 \log_{10}\!\left(\frac{\bar{y}^2}{s^2}\right)$
- **Additive Confirmation Model:** $\hat{\eta}_{\text{opt}} = \bar{T} + \sum_{k \in \text{significant}} (\bar{\eta}_{k,\text{opt}} - \bar{T})$

## Benchmark Case Study: L9 Promotional Economy Design (Seed `2203`)

Generated directly from [`scripts/generate_assets.py`](scripts/generate_assets.py): **9 orthogonal trials** replace an **81-cell full factorial** ($3^4 = 81$, **-88.9% test budget**) across 4 operating noise regimes:

### Main-Effects S/N Response Table

| Factor | Level 1 S/N | Level 2 S/N | Level 3 S/N | $\Delta$ S/N | Rank | Optimal Setting |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Offer Mechanic** | 69.6244 | **70.9860** | 70.1194 | 1.3616 | **1** | **Tiered Multiplier** |
| **Reward Tier** | 69.8887 | **70.7641** | 70.0771 | 0.8754 | **2** | **$30** |
| **Cadence** | 70.0298 | 70.1426 | **70.5575** | 0.5277 | **3** | **Weekend-Only** |
| **Delivery Channel** | **70.3123** | 70.2669 | 70.1507 | 0.1616 | **4** | **SMS + App** *(pooled)* |

### ANOVA Decomposition ($SS_{\text{total}} = 4.6290$, $df_{\text{total}} = 8$)

| Source | $SS$ | $df$ | $MS$ | $F$-Ratio | Gross $P\%$ | Pure $P'\%$ | Status |
| :--- | ---: | :---: | ---: | ---: | ---: | ---: | :--- |
| **Offer Mechanic** | 2.8502 | 2 | 1.4251 | 68.353 | **61.57%** | 60.67% | Significant |
| **Reward Tier** | 1.2738 | 2 | 0.6369 | 30.549 | **27.52%** | 26.62% | Significant |
| **Cadence** | 0.4633 | 2 | 0.2316 | 11.110 | **10.01%** | 9.11% | Significant |
| *Delivery Channel (Pooled Error)* | 0.0417 | 2 | 0.0208 | — | **0.90%** | 3.60% | Pooled |

- **Grand Mean S/N:** `70.2433 dB` → **Confirmation Optimal S/N:** `71.8210 dB` (**+1.5777 dB** gain)

## Quick Start

```bash
git clone https://github.com/Shemal2203/taguchi-doe-optimizer.git
cd taguchi-doe-optimizer

# 1. Run all 18 orthogonality, S/N, ANOVA, and optimization tests
PYTHONPATH=src python3 -m unittest discover -s tests -v

# 2. Run both L9 Commercial Promo & L8 Engineering Process case studies
PYTHONPATH=src python3 -m taguchi_doe.examples --study all

# 3. Regenerate the Main-Effects & ANOVA SVG asset
PYTHONPATH=src python3 scripts/generate_assets.py
```

---
Built by **Dr. Shemal Dave, PhD, PMP** · [Dr.D-Analytics Services](https://dr-danalytics.com/about)
