(() => {
  "use strict";

  const STUDIES = {"promo_l9": {"id": "promo_l9", "title": "L9 (3^4) Commercial Promotion Optimization", "subtitle": "Maximizes incremental promo Cash NGR across 4 operating noise windows (replaces 81 trials with 9).", "array_name": "L9", "objective": "larger_is_better", "pool_error_factors": 1, "response_unit": "$", "factor_names": ["Offer_Mechanic", "Reward_Tier", "Cadence", "Delivery_Channel"], "level_labels": {"Offer_Mechanic": ["Flat Credit", "Tiered Multiplier", "Loss-Back Rebate"], "Reward_Tier": ["$15", "$30", "$50"], "Cadence": ["Weekly", "Biweekly", "Weekend-Only"], "Delivery_Channel": ["SMS + App", "On-Site Kiosk", "Email"]}, "responses": [[3233.18, 2899.17, 2806.02, 2602.79], [3596.46, 3258.83, 3126.93, 2886.51], [3483.54, 3111.18, 2948.1, 2775.22], [3793.7, 3333.47, 3254.12, 3047.1], [4480.89, 3999.16, 3823.81, 3577.53], [3860.08, 3428.19, 3290.07, 3140.27], [3650.67, 3217.09, 3103.91, 2946.24], [3750.97, 3346.74, 3171.65, 3006.69], [3579.89, 3184.59, 3055.75, 2844.83]], "expected": {"overall_mean_sn": 70.2433, "predicted_opt_sn": 71.821, "predicted_gain_db": 1.5777, "trial_reduction_pct": 88.9}}, "process_l8": {"id": "process_l8", "title": "L8 (2^7) Engineering Defect Minimization", "subtitle": "Minimizes structural roughness/defect variance across 7 process controls (128 full factorial reduced to 8).", "array_name": "L8", "objective": "smaller_is_better", "pool_error_factors": 2, "response_unit": "idx", "factor_names": ["Batch_Size", "Cure_Temp", "Pressure_Bar", "Cycle_Time", "Cool_Rate", "Feed_Blend", "Sensor_Filter"], "level_labels": {"Batch_Size": ["Standard", "Compact"], "Cure_Temp": ["175C", "195C"], "Pressure_Bar": ["4.0 bar", "5.5 bar"], "Cycle_Time": ["18 min", "24 min"], "Cool_Rate": ["Slow", "Rapid"], "Feed_Blend": ["Grade A", "Grade B"], "Sensor_Filter": ["5 Hz", "12 Hz"]}, "responses": [[10.631, 10.911, 10.789], [14.251, 13.986, 13.979], [6.345, 6.14, 6.147], [5.799, 5.596, 5.478], [6.905, 7.05, 6.831], [11.375, 11.181, 11.405], [7.961, 7.984, 7.602], [7.898, 7.414, 7.603]], "expected": {"overall_mean_sn": -18.4923, "predicted_opt_sn": -13.338, "predicted_gain_db": 5.1542, "trial_reduction_pct": 93.8}}, "floor_l18": {"id": "floor_l18", "title": "L18 (2^1 x 3^7) Slot Floor Merchandising DOE", "subtitle": "Screens 8 cabinet/zone/promo factors simultaneously (replaces 4,374 full-factorial runs with 18 trials).", "array_name": "L18", "objective": "larger_is_better", "pool_error_factors": 2, "response_unit": "$", "factor_names": ["Cabinet_Tier", "Bank_Layout", "Denom_Spread", "Promo_Rule", "Signage_Pack", "Endcap_Anchor", "Wait_Service", "Lighting_Scene"], "level_labels": {"Cabinet_Tier": ["Flagship", "Refreshed"], "Bank_Layout": ["Linear", "Pod Circle", "Back-to-Back"], "Denom_Spread": ["Low ($0.01-$0.05)", "Multi-Denom", "High-Limit"], "Promo_Rule": ["No Match", "10% Replay", "20% Tiered"], "Signage_Pack": ["Static", "Digital Topper", "Synced LED"], "Endcap_Anchor": ["Standard", "Crosswalk", "Bar-Adjacent"], "Wait_Service": ["Regular", "Priority", "Dedicated"], "Lighting_Scene": ["Warm", "Neutral", "Adaptive"]}, "responses": [[3434.07, 3218.94, 3057.89], [4577.5, 4340.94, 4102.23], [4157.68, 3931.62, 3707.39], [4208.21, 3993.57, 3745.92], [5108.35, 4775.49, 4534.13], [4224.44, 4012.97, 3785.74], [3976.57, 3770.93, 3503.09], [4378.85, 4164.28, 3926.84], [4254.27, 4014.33, 3767.79], [3841.8, 3613.49, 3433.49], [3888.47, 3690.94, 3447.89], [3840.1, 3612.14, 3425.8], [4309.64, 4031.54, 3818.84], [4566.02, 4273.79, 4028.35], [4145.49, 3917.06, 3688.26], [3738.4, 3568.33, 3339.71], [4241.75, 4042.95, 3794.71], [4055.39, 3810.94, 3573.31]], "expected": {"overall_mean_sn": 71.834, "predicted_opt_sn": 73.9267, "predicted_gain_db": 2.0928, "trial_reduction_pct": 99.6}}, "tolerance_l9": {"id": "tolerance_l9", "title": "L9 (3^4) Payout Target Stability (92.4% RTP)", "subtitle": "Nominal-is-Best variance reduction study maximizing signal-to-noise precision around 92.4% target hold.", "array_name": "L9", "objective": "nominal_is_best", "pool_error_factors": 1, "response_unit": "%", "factor_names": ["Reel_Strip_Weight", "Wild_Clamp", "Scatter_Step", "Bonus_Trigger"], "level_labels": {"Reel_Strip_Weight": ["Tight", "Nominal", "Loose"], "Wild_Clamp": ["0.8x", "1.0x", "1.2x"], "Scatter_Step": ["Step-1", "Step-2", "Step-3"], "Bonus_Trigger": ["Low-Freq", "Balanced", "High-Freq"]}, "responses": [[91.303, 90.12, 90.451, 91.511], [91.51, 91.976, 91.815, 91.931], [92.928, 92.155, 92.012, 93.569], [91.925, 92.489, 91.874, 91.928], [92.866, 92.29, 92.512, 92.853], [92.51, 92.693, 93.288, 92.598], [92.776, 93.326, 93.257, 92.627], [92.935, 92.885, 92.593, 93.618], [93.156, 93.735, 92.774, 94.065]], "expected": {"overall_mean_sn": 47.3131, "predicted_opt_sn": 54.8571, "predicted_gain_db": 7.544, "trial_reduction_pct": 88.9}}};

  const ARRAYS = {
    L4: {
      name: "L4",
      runs: 4,
      columnLevels: [2, 2, 2],
      matrix: [
        [1, 1, 1],
        [1, 2, 2],
        [2, 1, 2],
        [2, 2, 1],
      ],
    },
    L8: {
      name: "L8",
      runs: 8,
      columnLevels: [2, 2, 2, 2, 2, 2, 2],
      matrix: [
        [1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 2, 2, 2, 2],
        [1, 2, 2, 1, 1, 2, 2],
        [1, 2, 2, 2, 2, 1, 1],
        [2, 1, 2, 1, 2, 1, 2],
        [2, 1, 2, 2, 1, 2, 1],
        [2, 2, 1, 1, 2, 2, 1],
        [2, 2, 1, 2, 1, 1, 2],
      ],
    },
    L9: {
      name: "L9",
      runs: 9,
      columnLevels: [3, 3, 3, 3],
      matrix: [
        [1, 1, 1, 1],
        [1, 2, 2, 2],
        [1, 3, 3, 3],
        [2, 1, 2, 3],
        [2, 2, 3, 1],
        [2, 3, 1, 2],
        [3, 1, 3, 2],
        [3, 2, 1, 3],
        [3, 3, 2, 1],
      ],
    },
    L18: {
      name: "L18",
      runs: 18,
      columnLevels: [2, 3, 3, 3, 3, 3, 3, 3],
      matrix: [
        [1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 2, 2, 2, 2, 2, 2],
        [1, 1, 3, 3, 3, 3, 3, 3],
        [1, 2, 1, 1, 2, 2, 3, 3],
        [1, 2, 2, 2, 3, 3, 1, 1],
        [1, 2, 3, 3, 1, 1, 2, 2],
        [1, 3, 1, 2, 1, 3, 2, 3],
        [1, 3, 2, 3, 2, 1, 3, 1],
        [1, 3, 3, 1, 3, 2, 1, 2],
        [2, 1, 1, 3, 3, 2, 2, 1],
        [2, 1, 2, 1, 1, 3, 3, 2],
        [2, 1, 3, 2, 2, 1, 1, 3],
        [2, 2, 1, 2, 3, 1, 3, 2],
        [2, 2, 2, 3, 1, 2, 1, 3],
        [2, 2, 3, 1, 2, 3, 2, 1],
        [2, 3, 1, 3, 2, 3, 1, 2],
        [2, 3, 2, 1, 3, 1, 2, 3],
        [2, 3, 3, 2, 1, 2, 3, 1],
      ],
    },
  };

  const OBJECTIVE_META = {
    larger_is_better: {
      badge: "Larger",
      formula: "Maximizes η = -10·log10(mean(1 / y²))",
    },
    smaller_is_better: {
      badge: "Smaller",
      formula: "Minimizes loss η = -10·log10(mean(y²))",
    },
    nominal_is_best: {
      badge: "Nominal",
      formula: "Maximizes precision η = 10·log10(μ² / s²)",
    },
  };

  const state = {
    studyId: "promo_l9",
    objective: "larger_is_better",
    noisePct: 0,
    poolCount: 1,
    seed: 2203,
    customResponses: null,
  };

  function mulberry32(seed) {
    let t = seed >>> 0;
    return function () {
      t += 0x6d2b79f5;
      let r = Math.imul(t ^ (t >>> 15), 1 | t);
      r ^= r + Math.imul(r ^ (r >>> 7), 61 | r);
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }

  function gaussian(rng) {
    const u1 = Math.max(1e-12, rng());
    const u2 = rng();
    return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
  }

  function verifyOrthogonality(matrix) {
    if (!matrix || !matrix.length) return false;
    const nCols = matrix[0].length;
    const colLevels = [];
    for (let c = 0; c < nCols; c++) {
      const counts = new Map();
      for (const row of matrix) {
        counts.set(row[c], (counts.get(row[c]) || 0) + 1);
      }
      if (new Set(counts.values()).size !== 1) return false;
      colLevels.push(counts.size);
    }
    for (let c1 = 0; c1 < nCols; c1++) {
      for (let c2 = c1 + 1; c2 < nCols; c2++) {
        const pairCounts = new Map();
        for (const row of matrix) {
          const key = `${row[c1]}:${row[c2]}`;
          pairCounts.set(key, (pairCounts.get(key) || 0) + 1);
        }
        if (pairCounts.size !== colLevels[c1] * colLevels[c2]) return false;
        if (new Set(pairCounts.values()).size !== 1) return false;
      }
    }
    return true;
  }

  function signalToNoise(obs, objective) {
    const vals = obs.map(Number);
    const n = vals.length;
    if (objective === "larger_is_better") {
      if (vals.some((v) => v <= 0)) {
        const clamped = vals.map((v) => Math.max(1e-4, v));
        const msd = clamped.reduce((s, v) => s + 1 / (v * v), 0) / n;
        return -10 * Math.log10(msd);
      }
      const msd = vals.reduce((s, v) => s + 1 / (v * v), 0) / n;
      return -10 * Math.log10(msd);
    }
    if (objective === "smaller_is_better") {
      const msd = vals.reduce((s, v) => s + v * v, 0) / n;
      if (msd <= 0) return 120.0;
      return -10 * Math.log10(msd);
    }
    // nominal_is_best
    const mean = vals.reduce((a, b) => a + b, 0) / n;
    const variance = vals.reduce((s, v) => s + (v - mean) ** 2, 0) / Math.max(1, n - 1);
    if (variance <= 1e-18) return 120.0;
    const ratio = (mean * mean) / variance;
    if (ratio <= 1e-18) return -120.0;
    return 10 * Math.log10(ratio);
  }

  function activeResponses(study) {
    if (state.customResponses) {
      return state.customResponses;
    }
    if (state.noisePct === 0 && state.seed === 2203) {
      return study.responses.map((row) => [...row]);
    }
    const rng = mulberry32(state.seed + state.studyId.length * 31 + state.noisePct);
    const allVals = study.responses.flat();
    const meanMag = allVals.reduce((a, b) => a + Math.abs(b), 0) / allVals.length;
    // Scale zero-mean replicate noise cleanly without distorting mean scale too aggressively
    const baseSd = study.objective === "nominal_is_best" ? 0.18 : meanMag * 0.015;
    const mult = state.noisePct === 0 ? 0.6 : state.noisePct / 100;
    return study.responses.map((row) =>
      row.map((val) => {
        const shifted = val + gaussian(rng) * baseSd * mult;
        const decimals = study.objective === "larger_is_better" ? 2 : 3;
        return Number((study.objective === "larger_is_better" ? Math.max(10, shifted) : Math.max(0.2, shifted)).toFixed(decimals));
      })
    );
  }

  function analyzeExperiment(study, responses) {
    const spec = ARRAYS[study.array_name];
    const isOrtho = verifyOrthogonality(spec.matrix);
    const factors = study.factor_names;
    const nFactors = factors.length;

    const trialSn = responses.map((obs) => signalToNoise(obs, state.objective));
    const trialMeans = responses.map((obs) => obs.reduce((a, b) => a + b, 0) / obs.length);
    const overallMeanSn = trialSn.reduce((a, b) => a + b, 0) / spec.runs;
    const ssTotal = trialSn.reduce((s, sn) => s + (sn - overallMeanSn) ** 2, 0);

    const rawEffects = [];
    const ssByFactor = {};

    factors.forEach((fname, colIdx) => {
      const labels = study.level_labels[fname];
      const nLvls = spec.columnLevels[colIdx];
      const snByLvl = {};
      let factorSs = 0;

      for (let lvl = 1; lvl <= nLvls; lvl++) {
        const idxs = [];
        for (let r = 0; r < spec.runs; r++) {
          if (spec.matrix[r][colIdx] === lvl) idxs.push(r);
        }
        const meanSn = idxs.reduce((s, r) => s + trialSn[r], 0) / idxs.length;
        snByLvl[labels[lvl - 1]] = Number(meanSn.toFixed(4));
        factorSs += idxs.length * (meanSn - overallMeanSn) ** 2;
      }

      const vals = Object.values(snByLvl);
      const delta = Math.max(...vals) - Math.min(...vals);
      let bestIdx = 0;
      for (let i = 1; i < nLvls; i++) {
        if (snByLvl[labels[i]] > snByLvl[labels[bestIdx]]) bestIdx = i;
      }

      rawEffects.push({
        factor: fname,
        colIdx,
        levels: labels,
        snByLvl,
        deltaSn: Number(delta.toFixed(4)),
        optimalLevel: labels[bestIdx],
        optimalLevelIdx: bestIdx + 1,
      });
      ssByFactor[fname] = [factorSs, nLvls - 1];
    });

    const rankedNames = [...rawEffects].sort((a, b) => b.deltaSn - a.deltaSn).map((x) => x.factor);
    const rankMap = Object.fromEntries(rankedNames.map((n, i) => [n, i + 1]));
    const factorEffects = rawEffects.map((item) => ({ ...item, rank: rankMap[item.factor] }));

    // Unassigned columns in orthogonal array
    let unassignedSs = 0;
    let unassignedDf = 0;
    for (let colIdx = nFactors; colIdx < spec.columnLevels.length; colIdx++) {
      const nLvls = spec.columnLevels[colIdx];
      unassignedDf += nLvls - 1;
      for (let lvl = 1; lvl <= nLvls; lvl++) {
        const idxs = [];
        for (let r = 0; r < spec.runs; r++) {
          if (spec.matrix[r][colIdx] === lvl) idxs.push(r);
        }
        const meanSn = idxs.reduce((s, r) => s + trialSn[r], 0) / idxs.length;
        unassignedSs += idxs.length * (meanSn - overallMeanSn) ** 2;
      }
    }

    const factorsBySs = [...factors].sort((a, b) => ssByFactor[a][0] - ssByFactor[b][0]);
    const numToPool = Math.min(Math.max(state.poolCount, unassignedDf === 0 ? 1 : 0), Math.max(0, nFactors - 1));
    const pooledSet = new Set(factorsBySs.slice(0, numToPool));

    let errorSs = unassignedSs;
    let errorDf = unassignedDf;
    for (const f of pooledSet) {
      errorSs += ssByFactor[f][0];
      errorDf += ssByFactor[f][1];
    }
    const msError = errorDf > 0 ? errorSs / errorDf : 0;

    const anova = factors.map((fname) => {
      const [fss, fdf] = ssByFactor[fname];
      const fms = fss / fdf;
      const isPooled = pooledSet.has(fname);
      const fRatio = isPooled || msError <= 1e-12 ? null : fms / msError;
      const grossPct = ssTotal > 1e-12 ? (100 * fss) / ssTotal : 0;
      const pureSs = !isPooled ? Math.max(0, fss - fdf * msError) : 0;
      const purePct = ssTotal > 1e-12 ? (100 * pureSs) / ssTotal : 0;
      return {
        source: fname,
        ss: fss,
        df: fdf,
        ms: fms,
        fRatio,
        grossPct,
        purePct,
        pooled: isPooled,
      };
    });

    const sumPureSig = anova.filter((r) => !r.pooled).reduce((s, r) => s + Number(r.purePct.toFixed(2)), 0);
    const errGross = ssTotal > 1e-12 ? (100 * errorSs) / ssTotal : 0;
    anova.push({
      source: pooledSet.size ? "Residual / Error (Pooled)" : "Residual / Error",
      ss: errorSs,
      df: errorDf,
      ms: msError,
      fRatio: null,
      grossPct: errGross,
      purePct: Math.max(0, 100 - sumPureSig),
      pooled: false,
      isErrorRow: true,
    });

    const sigTerms = factorEffects
      .filter((fe) => !pooledSet.has(fe.factor))
      .map((fe) => ({
        factor: fe.factor,
        optimalLevel: fe.optimalLevel,
        levelMeanSn: fe.snByLvl[fe.optimalLevel],
        delta: fe.snByLvl[fe.optimalLevel] - overallMeanSn,
      }));
    const predictedOptSn = overallMeanSn + sigTerms.reduce((s, t) => s + t.delta, 0);
    const predictedGainDb = predictedOptSn - overallMeanSn;

    let fullFactorial = 1;
    for (let c = 0; c < nFactors; c++) fullFactorial *= spec.columnLevels[c];
    const reductionPct = 100 * (1 - spec.runs / fullFactorial);

    return {
      spec,
      isOrtho,
      trialSn,
      trialMeans,
      overallMeanSn,
      ssTotal,
      factorEffects,
      anova,
      sigTerms,
      pooledSet,
      predictedOptSn,
      predictedGainDb,
      fullFactorial,
      reductionPct,
      rankedFactors: [...factorEffects].sort((a, b) => a.rank - b.rank),
    };
  }

  function elSvg(tag, attrs = {}, text = null) {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, val] of Object.entries(attrs)) {
      node.setAttribute(k, String(val));
    }
    if (text !== null) node.textContent = text;
    return node;
  }

  function renderMainEffectsSvg(res) {
    const wrap = document.getElementById("main-effects-svg-wrap");
    const readout = document.getElementById("main-effects-readout");
    wrap.innerHTML = "";

    const factors = res.factorEffects;
    const cols = factors.length <= 4 ? 2 : 4;
    const rows = Math.ceil(factors.length / cols);
    const W = 580;
    const cellH = rows === 2 ? 156 : 156;
    const H = rows * cellH + 14;
    const padX = 18;
    const padTop = 10;
    const cellW = (W - padX * 2) / cols;

    const allSns = factors.flatMap((fe) => Object.values(fe.snByLvl));
    const snMin = Math.min(...allSns, res.overallMeanSn);
    const snMax = Math.max(...allSns, res.overallMeanSn);
    const span = Math.max(0.4, snMax - snMin);
    const yLo = snMin - span * 0.16;
    const yHi = snMax + span * 0.18;

    const svg = elSvg("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Taguchi Main Effects S/N Plot" });

    factors.forEach((fe, idx) => {
      const r = Math.floor(idx / cols);
      const c = idx % cols;
      const x0 = padX + c * cellW + 6;
      const y0 = padTop + r * cellH + 4;
      const boxW = cellW - 12;
      const boxH = cellH - 12;
      const innerL = x0 + (cols === 2 ? 44 : 28);
      const innerR = x0 + boxW - 14;
      const innerT = y0 + 28;
      const innerB = y0 + boxH - 26;

      svg.appendChild(elSvg("rect", {
        x: x0,
        y: y0,
        width: boxW,
        height: boxH,
        rx: 6,
        fill: "#0c182c",
        stroke: res.pooledSet.has(fe.factor) ? "rgba(148,175,211,0.12)" : "rgba(34,193,195,0.28)",
      }));

      const titleLabel = fe.factor.replace(/_/g, " ");
      svg.appendChild(elSvg("text", {
        x: x0 + 10,
        y: y0 + 17,
        fill: "#f4f7fb",
        "font-size": cols === 2 ? 11 : 9.5,
        "font-weight": 700,
      }, `#${fe.rank} ${titleLabel}`));

      svg.appendChild(elSvg("text", {
        x: x0 + boxW - 8,
        y: y0 + 17,
        fill: res.pooledSet.has(fe.factor) ? "#7188a8" : "#e5b45b",
        "font-size": 9.5,
        "font-family": "JetBrains Mono, monospace",
        "text-anchor": "end",
      }, res.pooledSet.has(fe.factor) ? "POOLED" : `Δ ${fe.deltaSn.toFixed(2)}dB`));

      const py = (val) => innerT + ((yHi - val) / (yHi - yLo)) * (innerB - innerT);
      const meanY = py(res.overallMeanSn);
      svg.appendChild(elSvg("line", {
        x1: innerL,
        y1: meanY,
        x2: innerR,
        y2: meanY,
        stroke: "#e5b45b",
        "stroke-dasharray": "3 3",
        opacity: 0.7,
      }));

      if (c === 0) {
        svg.appendChild(elSvg("text", { x: innerL - 5, y: innerT + 4, fill: "#7188a8", "font-size": 8.5, "font-family": "JetBrains Mono, monospace", "text-anchor": "end" }, yHi.toFixed(1)));
        svg.appendChild(elSvg("text", { x: innerL - 5, y: innerB, fill: "#7188a8", "font-size": 8.5, "font-family": "JetBrains Mono, monospace", "text-anchor": "end" }, yLo.toFixed(1)));
      }

      const pts = fe.levels.map((lvl, li) => {
        const px = fe.levels.length === 1
          ? (innerL + innerR) / 2
          : innerL + (li / (fe.levels.length - 1)) * (innerR - innerL);
        const snVal = fe.snByLvl[lvl];
        return { lvl, px, py: py(snVal), snVal, isOpt: lvl === fe.optimalLevel };
      });

      const dAttr = pts.map((p, i) => `${i === 0 ? "M" : "L"}${p.px.toFixed(1)},${p.py.toFixed(1)}`).join(" ");
      svg.appendChild(elSvg("path", {
        d: dAttr,
        fill: "none",
        stroke: res.pooledSet.has(fe.factor) ? "#7188a8" : "#22c1c3",
        "stroke-width": 2.2,
      }));

      pts.forEach((p, li) => {
        const maxChars = cols === 2 ? 10 : 7;
        const shortLvl = p.lvl.length > maxChars ? `${p.lvl.slice(0, maxChars - 1)}…` : p.lvl;
        svg.appendChild(elSvg("text", {
          x: p.px,
          y: y0 + boxH - 8,
          fill: p.isOpt ? "#38d39f" : "#9fb3cf",
          "font-size": cols === 2 ? 9 : 8,
          "text-anchor": li === 0 ? "start" : li === pts.length - 1 ? "end" : "middle",
        }, shortLvl));

        const circle = elSvg("circle", {
          cx: p.px,
          cy: p.py,
          r: p.isOpt ? 5 : 3.8,
          fill: p.isOpt ? "#38d39f" : "#22c1c3",
          stroke: "#0a1424",
          "stroke-width": 1.4,
          style: "cursor:pointer",
        });
        circle.addEventListener("mouseenter", () => {
          readout.innerHTML = `<span>${titleLabel} = ${p.lvl} (Level ${li + 1})</span><span>S/N = ${p.snVal.toFixed(4)} dB · Factor Δ = ${fe.deltaSn.toFixed(3)} dB${p.isOpt ? " · OPTIMAL" : ""}</span>`;
        });
        svg.appendChild(circle);
      });
    });

    wrap.appendChild(svg);
  }

  function renderAnovaSvg(res) {
    const wrap = document.getElementById("anova-svg-wrap");
    const readout = document.getElementById("anova-readout");
    wrap.innerHTML = "";

    const rows = [...res.anova].sort((a, b) => (a.isErrorRow ? 1 : b.isErrorRow ? -1 : b.grossPct - a.grossPct));
    const W = 580;
    const rowH = Math.min(38, Math.floor(290 / rows.length));
    const H = Math.max(240, rows.length * rowH + 54);
    const pad = { l: 150, r: 108, t: 20, b: 30 };
    const barMaxW = W - pad.l - pad.r;

    const svg = elSvg("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "ANOVA Contribution Percentage Bars" });

    [0, 25, 50, 75, 100].forEach((pct) => {
      const x = pad.l + (pct / 100) * barMaxW;
      svg.appendChild(elSvg("line", { x1: x, y1: pad.t, x2: x, y2: H - pad.b, stroke: "rgba(148,175,211,0.12)" }));
      svg.appendChild(elSvg("text", { x, y: H - 10, fill: "#7188a8", "font-size": 9.5, "font-family": "JetBrains Mono, monospace", "text-anchor": "middle" }, `${pct}%`));
    });

    rows.forEach((row, idx) => {
      const y = pad.t + idx * rowH + 6;
      const bh = Math.max(12, rowH - 12);
      const label = row.source.replace(/_/g, " ");
      const color = row.isErrorRow || row.pooled
        ? "#7188a8"
        : row.fRatio !== null && row.fRatio >= 4
        ? "#38d39f"
        : "#e5b45b";

      const wGross = (Math.min(100, row.grossPct) / 100) * barMaxW;
      const wPure = (Math.min(100, row.purePct) / 100) * barMaxW;

      svg.appendChild(elSvg("text", {
        x: pad.l - 10,
        y: y + bh / 2 + 3.5,
        fill: row.isErrorRow || row.pooled ? "#7188a8" : "#f4f7fb",
        "font-size": 10.5,
        "text-anchor": "end",
      }, label.length > 22 ? `${label.slice(0, 21)}…` : label));

      svg.appendChild(elSvg("rect", {
        x: pad.l,
        y,
        width: barMaxW,
        height: bh,
        rx: 4,
        fill: "rgba(12, 24, 44, 0.9)",
      }));

      // Gross vs pure overlay
      if (wGross > 0) {
        svg.appendChild(elSvg("rect", {
          x: pad.l,
          y,
          width: Math.max(2, wGross),
          height: bh,
          rx: 4,
          fill: color,
          opacity: row.isErrorRow ? 0.45 : 0.32,
        }));
      }
      if (wPure > 0 && !row.pooled) {
        svg.appendChild(elSvg("rect", {
          x: pad.l,
          y,
          width: Math.max(2, wPure),
          height: bh,
          rx: 4,
          fill: color,
          opacity: 0.92,
        }));
      }

      const valText = row.isErrorRow
        ? `${row.grossPct.toFixed(1)}% err`
        : row.pooled
        ? `${row.grossPct.toFixed(1)}% (pool)`
        : `${row.purePct.toFixed(1)}% (F=${row.fRatio ? row.fRatio.toFixed(1) : "—"})`;

      svg.appendChild(elSvg("text", {
        x: pad.l + barMaxW + 8,
        y: y + bh / 2 + 3.5,
        fill: color,
        "font-size": 9.5,
        "font-family": "JetBrains Mono, monospace",
      }, valText));

      const hit = elSvg("rect", { x: 0, y, width: W, height: bh + 4, fill: "transparent", style: "cursor:pointer" });
      hit.addEventListener("mouseenter", () => {
        readout.innerHTML = `<span>${label} (df=${row.df})</span><span>SS=${row.ss.toFixed(3)} · Gross ${row.grossPct.toFixed(2)}% · Pure ${row.purePct.toFixed(2)}%${row.fRatio !== null ? ` · F=${row.fRatio.toFixed(2)}` : ""}</span>`;
      });
      svg.appendChild(hit);
    });

    wrap.appendChild(svg);
  }

  function renderAll() {
    const study = STUDIES[state.studyId];
    const responses = activeResponses(study);
    const res = analyzeExperiment(study, responses);

    document.getElementById("seed-label").textContent = String(state.seed);
    document.getElementById("study-subtitle").textContent = study.subtitle;

    const objSelect = document.getElementById("objective-select");
    objSelect.value = state.objective;
    document.getElementById("objective-badge").textContent = OBJECTIVE_META[state.objective].badge;
    document.getElementById("objective-meta").textContent = OBJECTIVE_META[state.objective].formula;

    document.getElementById("noise-slider").value = String(state.noisePct);
    document.getElementById("noise-value").textContent = `${state.noisePct}%`;
    document.getElementById("noise-meta").textContent =
      state.customResponses
        ? "Custom manual edits active in trial table below"
        : state.noisePct === 0 && state.seed === 2203
        ? "0% = Exact Python seed 2203 replicate values"
        : `${state.noisePct}% perturbation (seed ${state.seed})`;

    document.getElementById("pool-slider").value = String(state.poolCount);
    document.getElementById("pool-value").textContent = `${state.poolCount} factor${state.poolCount > 1 ? "s" : ""}`;

    // KPI Cards
    document.getElementById("kpi-efficiency").textContent = `-${res.reductionPct.toFixed(1)}%`;
    document.getElementById("kpi-efficiency-sub").textContent = `${res.spec.runs} ${res.spec.name} trials vs ${res.fullFactorial.toLocaleString()} full factorial`;

    document.getElementById("kpi-opt-sn").textContent = `${res.predictedOptSn.toFixed(2)} dB`;
    document.getElementById("kpi-opt-sn-sub").textContent = `${res.predictedGainDb >= 0 ? "+" : ""}${res.predictedGainDb.toFixed(2)} dB over ${res.overallMeanSn.toFixed(2)} dB grand mean`;

    const topFe = res.rankedFactors[0];
    const topAnova = res.anova.find((a) => a.source === topFe.factor);
    document.getElementById("kpi-top-driver").textContent = topFe.factor.replace(/_/g, " ");
    document.getElementById("kpi-top-driver-sub").textContent = `${topAnova ? topAnova.purePct.toFixed(1) : "—"}% Pure P' · Δ ${topFe.deltaSn.toFixed(2)} dB`;

    document.getElementById("kpi-ortho").textContent = res.isOrtho ? "VERIFIED" : "FAILED";
    document.getElementById("kpi-ortho-sub").textContent = `${res.spec.name} pairwise combinatorial balance exact`;

    const top2 = res.rankedFactors.slice(0, 2).map((f) => f.optimalLevel).join(" · ");
    const rest2 = res.rankedFactors.slice(2, 4).map((f) => f.optimalLevel).join(" · ");
    document.getElementById("kpi-recipe").textContent = top2;
    document.getElementById("kpi-recipe-sub").textContent = rest2 || `${res.factorEffects.length} optimal factor settings`;

    renderMainEffectsSvg(res);
    renderAnovaSvg(res);

    // ANOVA Table
    document.getElementById("anova-subtitle").textContent = `SS_total = ${res.ssTotal.toFixed(4)} · df_total = ${res.spec.runs - 1} · ${res.pooledSet.size} factor(s) pooled`;
    const anovaBody = document.getElementById("anova-tbody");
    anovaBody.innerHTML = "";
    for (const row of res.anova) {
      const pillClass = row.isErrorRow
        ? "status-pill--err"
        : row.pooled
        ? "status-pill--pooled"
        : "status-pill--sig";
      const statusText = row.isErrorRow ? "Error" : row.pooled ? "Pooled" : "Significant";
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td class="source-name">${row.source.replace(/_/g, " ")}</td>
        <td class="num">${row.ss.toFixed(4)}</td>
        <td class="num">${row.df}</td>
        <td class="num">${row.ms.toFixed(4)}</td>
        <td class="num">${row.fRatio !== null ? row.fRatio.toFixed(3) : "—"}</td>
        <td class="num">${row.grossPct.toFixed(2)}%</td>
        <td class="num">${row.purePct.toFixed(2)}%</td>
        <td><span class="status-pill ${pillClass}">${statusText}</span></td>
      `;
      anovaBody.appendChild(tr);
    }

    // Editable Trials Table
    const nReps = responses[0].length;
    const trialsHead = document.getElementById("trials-thead");
    const factorCols = study.factor_names.slice(0, 4);
    trialsHead.innerHTML = `<tr>
      <th>Run</th>
      ${factorCols.map((f) => `<th>${f.replace(/_/g, " ").slice(0, 12)}</th>`).join("")}
      ${Array.from({ length: nReps }, (_, i) => `<th class="num">Rep ${i + 1}</th>`).join("")}
      <th class="num">Mean</th>
      <th class="num">S/N (dB)</th>
    </tr>`;

    const trialsBody = document.getElementById("trials-tbody");
    trialsBody.innerHTML = "";
    responses.forEach((reps, rIdx) => {
      const tr = document.createElement("tr");
      const factorCells = factorCols.map((fname, cIdx) => {
        const lvl = res.spec.matrix[rIdx][cIdx];
        const lbl = study.level_labels[fname][lvl - 1];
        return `<td>${lbl}</td>`;
      }).join("");

      const repCells = reps
        .map(
          (val, repIdx) =>
            `<td class="num"><input type="number" step="any" class="rep-input" data-run="${rIdx}" data-rep="${repIdx}" value="${val}" aria-label="Run ${rIdx + 1} Replicate ${repIdx + 1}" /></td>`
        )
        .join("");

      tr.innerHTML = `
        <td class="source-name">#${rIdx + 1}</td>
        ${factorCells}
        ${repCells}
        <td class="num">${res.trialMeans[rIdx].toFixed(2)}</td>
        <td class="num">${res.trialSn[rIdx].toFixed(3)}</td>
      `;
      trialsBody.appendChild(tr);
    });

    trialsBody.querySelectorAll(".rep-input").forEach((inp) => {
      inp.addEventListener("change", () => {
        const rIdx = Number(inp.dataset.run);
        const repIdx = Number(inp.dataset.rep);
        const parsed = Number(inp.value);
        if (!Number.isFinite(parsed)) return;
        const base = activeResponses(study).map((row) => [...row]);
        base[rIdx][repIdx] = parsed;
        state.customResponses = base;
        renderAll();
      });
    });

    // Confirmation & Diagnosis
    document.getElementById("diagnosis-title").textContent = `${study.title}: +${res.predictedGainDb.toFixed(2)} dB S/N Gain`;
    const pooledNames = [...res.pooledSet].map((f) => f.replace(/_/g, " ")).join(", ");
    document.getElementById("diagnosis-body").textContent = `Testing ${res.spec.runs} orthogonally balanced runs shrinks experimental spend by ${res.reductionPct.toFixed(1)}% versus ${res.fullFactorial.toLocaleString()} full-factorial cells. ${topFe.factor.replace(/_/g, " ")} accounts for ${topAnova ? topAnova.purePct.toFixed(1) : "0"}% of total pure variance (F=${topAnova && topAnova.fRatio ? topAnova.fRatio.toFixed(1) : "—"}), while weaker noise-level factors (${pooledNames || "none"}) pool cleanly into error variance to prevent overfitting.`;

    const termStr = res.sigTerms
      .map((t) => `  + (${t.levelMeanSn.toFixed(4)} - ${res.overallMeanSn.toFixed(4)})  [${t.factor.replace(/_/g, " ")} = ${t.optimalLevel}]`)
      .join("\n");
    document.getElementById("confirmation-formula").innerText = `η̂_opt = T̄ + Σ(η̄_k,opt - T̄)\nη̂_opt = ${res.overallMeanSn.toFixed(4)}\n${termStr}\n     = ${res.predictedOptSn.toFixed(4)} dB (+${res.predictedGainDb.toFixed(4)} dB gain)`;

    document.getElementById("diagnosis-facts").innerHTML = res.rankedFactors
      .slice(0, 6)
      .map(
        (fe) => `
      <div class="fact-item">
        <div class="fact-label">#${fe.rank} ${fe.factor.replace(/_/g, " ")}</div>
        <div class="fact-val">${fe.optimalLevel} (${res.pooledSet.has(fe.factor) ? "Pooled" : `Δ ${fe.deltaSn.toFixed(2)} dB`})</div>
      </div>`
      )
      .join("");
  }

  function exportCsv() {
    const study = STUDIES[state.studyId];
    const responses = activeResponses(study);
    const res = analyzeExperiment(study, responses);
    let csv = `Study,${study.title}\nObjective,${state.objective}\nPredicted_Opt_SN,${res.predictedOptSn.toFixed(4)}\nGrand_Mean_SN,${res.overallMeanSn.toFixed(4)}\n\n`;
    csv += "Source,SS,df,MS,F_Ratio,Gross_Pct,Pure_Pct,Pooled\n";
    for (const row of res.anova) {
      csv += `${row.source},${row.ss.toFixed(4)},${row.df},${row.ms.toFixed(4)},${row.fRatio !== null ? row.fRatio.toFixed(3) : ""},${row.grossPct.toFixed(2)},${row.purePct.toFixed(2)},${row.pooled}\n`;
    }
    const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `taguchi_${state.studyId}_seed_${state.seed}.csv`;
    a.click();
    URL.revokeObjectURL(url);
  }

  function init() {
    document.querySelectorAll(".profile-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".profile-btn").forEach((b) => {
          b.classList.remove("is-active");
          b.setAttribute("aria-selected", "false");
        });
        btn.classList.add("is-active");
        btn.setAttribute("aria-selected", "true");
        state.studyId = btn.dataset.study;
        const st = STUDIES[state.studyId];
        state.objective = st.objective;
        state.poolCount = st.pool_error_factors;
        state.noisePct = 0;
        state.seed = 2203;
        state.customResponses = null;
        renderAll();
      });
    });

    document.getElementById("reset-study-btn").addEventListener("click", () => {
      const st = STUDIES[state.studyId];
      state.objective = st.objective;
      state.poolCount = st.pool_error_factors;
      state.noisePct = 0;
      state.seed = 2203;
      state.customResponses = null;
      renderAll();
    });

    document.getElementById("reseed-btn").addEventListener("click", () => {
      state.seed = state.seed === 2203 ? 4107 : state.seed + 137;
      if (state.noisePct === 0) state.noisePct = 50;
      state.customResponses = null;
      renderAll();
    });

    document.getElementById("export-csv-btn").addEventListener("click", exportCsv);

    document.getElementById("objective-select").addEventListener("change", (e) => {
      state.objective = e.target.value;
      renderAll();
    });
    document.getElementById("noise-slider").addEventListener("input", (e) => {
      state.noisePct = Number(e.target.value);
      state.customResponses = null;
      renderAll();
    });
    document.getElementById("pool-slider").addEventListener("input", (e) => {
      state.poolCount = Number(e.target.value);
      renderAll();
    });

    renderAll();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
