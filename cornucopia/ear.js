/* The ear: listens to a song on this device and describes it, and eases a song's pace or key so two can share a floor.
   Runs as a worker in the page and as a module in tests. Nothing here leaves the phone. */
'use strict';
const TAU = Math.PI * 2;

function fft(n) {
  const c = new Float32Array(n / 2), s = new Float32Array(n / 2), rev = new Uint32Array(n), b = Math.log2(n);
  for (let i = 0; i < n / 2; i++) { c[i] = Math.cos(TAU * i / n); s[i] = -Math.sin(TAU * i / n) }
  for (let i = 0; i < n; i++) { let r = 0; for (let j = 0; j < b; j++) r |= (i >> j & 1) << (b - 1 - j); rev[i] = r }
  return (re, im) => {
    for (let i = 0; i < n; i++) { const j = rev[i]; if (j > i) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t } }
    for (let size = 2; size <= n; size <<= 1) {
      const h = size >> 1, st = n / size;
      for (let i = 0; i < n; i += size) for (let j = 0, k = 0; j < h; j++, k += st) {
        const a = i + j, d = a + h, x = re[d] * c[k] - im[d] * s[k], y = re[d] * s[k] + im[d] * c[k];
        re[d] = re[a] - x; im[d] = im[a] - y; re[a] += x; im[a] += y;
      }
    }
  };
}
/* magnitudes of overlapping windows; two real windows share one transform */
function windows(x, size, hop, each) {
  const run = fft(size), w = new Float32Array(size), re = new Float32Array(size), im = new Float32Array(size), h = size / 2, A = new Float32Array(h), B = new Float32Array(h), n = Math.ceil(x.length / hop);
  for (let i = 0; i < size; i++) w[i] = .5 - .5 * Math.cos(TAU * i / size);
  for (let f = 0; f < n; f += 2) {
    const p = f * hop - h, q = p + hop;
    for (let i = 0; i < size; i++) { re[i] = (x[p + i] || 0) * w[i]; im[i] = (x[q + i] || 0) * w[i] }
    run(re, im);
    for (let k = 1; k < h; k++) {
      const m = size - k, ar = re[k] + re[m], ai = im[k] - im[m], br = im[k] + im[m], bi = re[m] - re[k];
      A[k] = .5 * Math.sqrt(ar * ar + ai * ai); B[k] = .5 * Math.sqrt(br * br + bi * bi);
    }
    each(f, A); if (f + 1 < n) each(f + 1, B);
  }
  return n;
}
const median = a => { const b = [...a].sort((p, q) => p - q); return b.length ? b[b.length >> 1] : 0 };
const mean = a => { let s = 0; for (const v of a) s += v; return a.length ? s / a.length : 0 };

/* Onsets: how much new sound arrives, in the floor (kicks, bass), the middle (snares, claps) and overall */
const HOP = 128;
function onsets(x, sr) {
  const size = 512, h = size / 2, hz = sr / size, n = Math.ceil(x.length / HOP), all = new Float32Array(n), low = new Float32Array(n), mid = new Float32Array(n),
    e = [new Float32Array(n), new Float32Array(n), new Float32Array(n)], hist = [new Float32Array(h), new Float32Array(h), new Float32Array(h)];
  windows(x, size, HOP, (f, m) => {
    const cur = hist[f % 3], old = hist[(f + 1) % 3]; let a = 0, l = 0, s = 0, el = 0, em = 0, eh = 0;
    for (let k = 1; k < h; k++) {
      const v = Math.log1p(m[k] * 12), d = v - old[k], p = m[k] * m[k], fz = k * hz; cur[k] = v;
      if (d > 0) { a += d; if (fz < 170) l += d; else if (fz > 1200 && fz < 7000) s += d }
      if (fz < 250) el += p; else if (fz < 2500) em += p; else eh += p;
    }
    if (f > 1) { all[f] = a / h; low[f] = l; mid[f] = s / h } e[0][f] = el; e[1][f] = em; e[2][f] = eh;
  });
  const lift = v => { const r = Math.round(sr / HOP * .18), o = new Float32Array(n); let s = 0; for (let i = 0; i < Math.min(r, n); i++) s += v[i]; let z = 0;
    for (let i = 0; i < n; i++) { if (i + r < n) s += v[i + r]; if (i - r - 1 >= 0) s -= v[i - r - 1]; o[i] = Math.max(0, v[i] - s / (2 * r + 1)); z += o[i] * o[i] } z = Math.sqrt(z / n) || 1; for (let i = 0; i < n; i++) o[i] /= z; return o };
  return { n, all: lift(all), low: lift(low), mid: lift(mid), e, fps: sr / HOP };
}

/* Pulse: the period that repeats, then a grid that follows the players if they push and pull */
function pulse(o) {
  const { n, fps } = o, env = new Float32Array(n); for (let i = 0; i < n; i++) env[i] = Math.min(6, o.all[i]) + .7 * Math.min(6, o.low[i]) + .5 * Math.min(6, o.mid[i]);
  const mx = Math.min(n >> 1, Math.round(fps * 4.2)), ac = new Float32Array(mx + 2); let z = 0; for (let i = 0; i < n; i++) z += env[i] * env[i];
  const mu = mean(env); for (let l = 1; l <= mx; l++) { let s = 0; for (let i = l; i < n; i += 2) s += (env[i] - mu) * (env[i - l] - mu); ac[l] = s * 2 / (z || 1) }
  const at = l => { const i = Math.floor(l), f = l - i; return i + 1 <= mx ? ac[i] * (1 - f) + ac[i + 1] * f : 0 };
  const cand = [], sc = []; for (let l = fps * .3; l <= fps * 1.02; l += .25) sc.push([l, (at(l) + .8 * at(2 * l) + .4 * at(3 * l) + .8 * at(4 * l)) * Math.exp(-.5 * (Math.log2(l / fps / .6) / .8) ** 2)]);
  for (let i = 1; i < sc.length - 1; i++) if (sc[i][1] > 0 && sc[i][1] >= sc[i - 1][1] && sc[i][1] > sc[i + 1][1]) cand.push(sc[i]); cand.sort((a, b) => b[1] - a[1]); if (!cand.length) cand.push([fps * .55, 1e-6]);
  /* phase of the pulse in short windows; the slope of that phase corrects the period */
  const win = Math.round(fps * 10), hop = Math.round(fps * 4), track = per => { const r = []; for (let a = 0; a + win / 2 < n; a += hop) { let c = 0, s = 0, e2 = 0; const b = Math.min(n, a + win); for (let i = a; i < b; i++) { const g = TAU * i / per, w = .5 - .5 * Math.cos(TAU * (i - a) / win), v = env[i] * w; c += v * Math.cos(g); s += v * Math.sin(g); e2 += v } r.push({ t: a + win / 2, p: Math.atan2(s, c) / TAU, w: Math.hypot(c, s) / (e2 || 1) }) } for (let i = 1; i < r.length; i++) { while (r[i].p - r[i - 1].p > .5) r[i].p--; while (r[i].p - r[i - 1].p < -.5) r[i].p++ } return r };
  const line = r => { let W = 0, X = 0, Y = 0, XX = 0, XY = 0; for (const q of r) { const w = q.w * q.w * (q.k ?? 1); W += w; X += w * q.t; Y += w * q.p; XX += w * q.t * q.t; XY += w * q.t * q.p } const d = W * XX - X * X, b = d ? (W * XY - X * Y) / d : 0; return [b, W ? (Y - b * X) / W : 0] };
  /* settle each likely pulse, then keep the one the whole song agrees with */
  let P = 0, tr = null, best = -1; for (const [l, v] of cand.slice(0, 7)) { let p = l, t = track(p); for (let i = 0; i < 4 && t.length > 2; i++) { const [b] = line(t), q = p / (1 - b * p); if (!(Math.abs(q / l - 1) < .04)) break; p = q; t = track(p) } const h = mean(t.map(q => q.w)), g = v * (.12 + h); if (g > best) { best = g; P = p; tr = t } }
  /* very quick pulses are usually the half-beat: step back to the one people nod to */
  if (P < fps * .4) { const t = track(P * 2); if (mean(t.map(q => q.w)) > .07) { P *= 2; tr = t } }
  /* a quiet intro or a lone hi-hat can lean off the grid; let the rest of the song outvote it */
  let a = tr[0] ? tr[0].p : 0, b = 0; if (tr.length > 2) for (let i = 0; i < 12; i++) { [b, a] = line(tr); for (const q of tr) { const e = Math.abs(q.p - a - b * q.t) / .035; q.k = 1 / (1 + e * e) } }
  let W = 0, R = 0, V = 0, all = 0; for (const q of tr) { const w = q.w * q.w; all += w; if (q.k === undefined || q.k > .3) { W += w; V += w; R += w * (q.p - a - b * q.t) ** 2 } }
  const sway = V > all * .55 ? Math.sqrt(R / (W || 1)) * P / fps : 1, steady = sway < .010, hold = mean(tr.map(q => q.w));
  if (!steady && tr.length > 4) { const base = tr.map(q => q.p); tr = tr.filter((q, i) => { const m = median(base.slice(Math.max(0, i - 2), i + 3)); return Math.abs(q.p - m) < .09 }) }
  /* where the beat falls: fold onsets by the pulse, trusting the floor most */
  const phase = steady ? t => a + b * t : t => { let i = 0; while (i < tr.length - 1 && tr[i + 1].t < t) i++; const p = tr[i], q = tr[Math.min(i + 1, tr.length - 1)], f = q.t > p.t ? clamp((t - p.t) / (q.t - p.t), 0, 1) : 0; return p.p + (q.p - p.p) * f };
  const NB = 96, fold = new Float32Array(NB), fl = new Float32Array(NB); for (let i = 0; i < n; i++) { const u = i / P - phase(i), k = Math.floor((u - Math.floor(u)) * NB) % NB; fold[k] += Math.min(5, o.all[i]) + .6 * Math.min(5, o.mid[i]); fl[k] += Math.min(5, o.low[i]) }
  let bi = 0, bv = -1; const sm = k => { let s = 0; for (let j = -5; j <= 5; j++) { const w = Math.exp(-.5 * (j / 2.2) ** 2), q = (k + j + NB) % NB; s += w * (fold[q] + 1.8 * fl[q]) } return s }; const sv = []; for (let k = 0; k < NB; k++) { sv[k] = sm(k); if (sv[k] > bv) { bv = sv[k]; bi = k } }
  const l1 = sv[(bi + NB - 1) % NB], r1 = sv[(bi + 1) % NB], off = (bi + .5 + .5 * (l1 - r1) / ((l1 - 2 * bv + r1) || -1)) / NB;
  const beats = []; { let k = Math.floor(0 / P - phase(0) - off) - 1; for (; ;) { let t = (k + off + phase(0)) * P; for (let i = 0; i < 4; i++) t = (k + off + phase(clamp(t, 0, n))) * P; if (t >= n) break; if (t >= -.02 * fps) beats.push(Math.max(0, t) / fps); k++; if (beats.length > 4000) break } }
  return { beats, period: P / fps, steady, hold, sway, agree: V / (all || 1) };
}
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

/* Notes: how strongly each of the twelve sounds, per beat */
function notes(x, sr, beats) {
  const size = 8192, hop = 2048, hz = sr / size, h = size / 2, lo = Math.ceil(65 / hz), hi = Math.min(h - 2, Math.floor(1700 / hz)), fr = [], tune = new Float32Array(100);
  windows(x, size, hop, (f, m) => {
    const c = new Float32Array(12), pk = []; let top = 0; for (let k = lo; k < hi; k++) if (m[k] > top) top = m[k];
    if (top > 1e-3) for (let k = lo; k < hi; k++) if (m[k] > m[k - 1] && m[k] >= m[k + 1] && m[k] > top * .02) {
      const a = m[k - 1], b = m[k], d = m[k + 1], q = k + .5 * (a - d) / ((a - 2 * b + d) || -1), n = 69 + 12 * Math.log2(q * hz / 440), g = Math.sqrt(b) * (q * hz < 180 ? 1.25 : 1); pk.push(n, g); tune[Math.floor((n - Math.floor(n)) * 100) % 100] += g }
    fr.push(pk);
  });
  let cs = 0, sn = 0; for (let i = 0; i < 100; i++) { cs += tune[i] * Math.cos(TAU * i / 100); sn += tune[i] * Math.sin(TAU * i / 100) } const cents = Math.atan2(sn, cs) / TAU;
  const chroma = fr.map(pk => { const c = new Float32Array(12); for (let i = 0; i < pk.length; i += 2) { const n = pk[i] - cents, r = Math.round(n), w = Math.max(0, 1 - Math.abs(n - r) * 2.2); c[((r % 12) + 12) % 12] += pk[i + 1] * w } return c });
  const per = beats.map((t, i) => { const a = Math.floor(t * sr / hop + .5), b = Math.max(a + 1, Math.floor((beats[i + 1] ?? t + .5) * sr / hop + .5)), c = new Float32Array(12); for (let f = a; f < b && f < chroma.length; f++) for (let k = 0; k < 12; k++) c[k] += chroma[f][k]; return c });
  return { chroma, per, cents };
}
const MAJ = [6.6, 2, 3.5, 2.3, 4.6, 4, 2.5, 5.2, 2.4, 3.7, 2.3, 3.4], MIN = [6.5, 2.7, 3.5, 5.4, 2.6, 3.5, 2.5, 5.2, 4, 2.7, 4.3, 3.2];
const corr = (a, b, s) => { const ma = mean(a), mb = mean(b); let n = 0, x = 0, y = 0; for (let i = 0; i < 12; i++) { const p = a[(i + s) % 12] - ma, q = b[i] - mb; n += p * q; x += p * p; y += q * q } return n / (Math.sqrt(x * y) || 1) };
function keyOf(ch) { const t = new Float32Array(12); for (const c of ch) { let m = 0; for (const v of c) m = Math.max(m, v); if (m) for (let k = 0; k < 12; k++) t[k] += c[k] / m } const r = []; for (let s = 0; s < 12; s++) r.push({ tonic: s, minor: false, v: corr(t, MAJ, s) }, { tonic: s, minor: true, v: corr(t, MIN, s) }); r.sort((a, b) => b.v - a.v);
  /* sure when the runner-up that isn't a close relative is well behind */
  const rival = r.find(q => apart(q, r[0]) > 1) || r[1]; return { tonic: r[0].tonic, minor: r[0].minor, sure: clamp((r[0].v - rival.v) * 5, 0, 1) * clamp(r[0].v * 1.6 - .3, 0, 1) } }
/* steps apart around the circle of fifths, relatives counted as one place */
function apart(a, b, lean = 0) { const pos = k => ((k.tonic + (k.minor ? 3 : 0)) * 7 % 12 + 12) % 12, d = Math.abs(pos(a) - pos({ ...b, tonic: b.tonic + lean + 24 })) % 12; return Math.min(d, 12 - d) }

function listen(x, sr) {
  const o = onsets(x, sr), p = pulse(o), dur = x.length / sr, N = p.beats.length;
  if (N < 16) return { dur, beats: [], bars: [], key: { tonic: 0, minor: false, sure: 0 }, hold: 0, steady: false, period: 0, w: [], first: 0, last: dur };
  const nt = notes(x, sr, p.beats), fps = o.fps, near = (v, t) => { let m = 0; const c = Math.round(t * fps); for (let i = c - 5; i <= c + 7; i++) if (v[i] > m) m = v[i]; return Math.min(6, m) };
  const lowAt = p.beats.map(t => near(o.low, t)), midAt = p.beats.map(t => near(o.mid, t)), turn = nt.per.map((c, i) => { if (!i) return 0; const q = nt.per[i - 1]; let d = 0, a = 0, b = 0; for (let k = 0; k < 12; k++) { d += c[k] * q[k]; a += c[k] * c[k]; b += q[k] * q[k] } return 1 - d / (Math.sqrt(a * b) || 1) });
  const el = i => { const a = Math.floor(p.beats[i] * fps), b = Math.floor((p.beats[i + 1] ?? dur) * fps), r = [0, 0, 0]; for (let j = 0; j < 3; j++) { let s = 0; for (let f = a; f < b && f < o.n; f++) s += o.e[j][f]; r[j] = Math.sqrt(s / Math.max(1, b - a)) } return r }, eb = p.beats.map((_, i) => el(i));
  /* the one: where the floor lands, the chord turns, and the backbeat is not */
  const sc = [0, 1, 2, 3].map(q => { let L = 0, S = 0, T = 0, c = 0; for (let i = q; i + 3 < N; i += 4) { L += lowAt[i] + .35 * lowAt[i + 2] - .3 * lowAt[i + 1] - .3 * lowAt[i + 3]; S += midAt[i + 1] + midAt[i + 3] - midAt[i] - midAt[i + 2]; T += turn[i] * 1.0 - (turn[i + 1] + turn[i + 2] + turn[i + 3]) / 3; c++ } return (L * .5 + S * .35 + T * 9) / (c || 1) });
  const one = sc.indexOf(Math.max(...sc)), rest = [...sc].sort((a, b) => b - a), bars = []; for (let i = one; i < N; i += 4) bars.push(i);
  /* weight of each bar in the floor, the voice's range and the air */
  const w = bars.map(i => [0, 1, 2].map(j => { let s = 0, c = 0; for (let k = i; k < i + 4 && k < N; k++) { s += eb[k][j] ** 2; c++ } return Math.sqrt(s / (c || 1)) })), tot = w.map(v => Math.hypot(...v)), ref = [...tot].sort((a, b) => a - b)[Math.floor(tot.length * .7)] || 1;
  const lf = [...w.map(v => v[0])].sort((a, b) => a - b)[Math.floor(w.length * .7)] || 1, rel = w.map((v, i) => ({ all: tot[i] / ref, low: v[0] / lf, mid: v[1] / ref, high: v[2] / ref }));
  let first = rel.findIndex(r => r.all > .12); if (first < 0) first = 0; let last = rel.length - 1; while (last > first && rel[last].all < .3) last--;
  let drop = first; for (let i = first; i < rel.length; i++) if (rel[i].low > .6 && rel[i].all > .55) { drop = i; break }
  /* how different each bar is from the ones before it: section edges */
  const edge = bars.map((_, i) => { if (i < 2 || i > bars.length - 3) return 0; const f = (a, b) => { const r = [0, 0, 0, 0]; for (let k = a; k < b; k++) { const q = rel[k]; if (q) { r[0] += q.low; r[1] += q.mid; r[2] += q.high * 2; r[3] += q.all } } return r.map(v => v / (b - a)) }, a = f(Math.max(0, i - 4), i), b = f(i, Math.min(bars.length, i + 4)); return Math.hypot(...a.map((v, j) => v - b[j])) });
  /* phrases usually run in fours: which bar of four do the edges sit on */
  let four = 0, fv = -1; for (let q = 0; q < 4; q++) { let s = 0, c = 0; for (let i = q; i < edge.length; i += 4) { s += edge[i] ** 3; c++ } if (s / (c || 1) > fv) { fv = s / (c || 1); four = q } }
  return { dur, period: p.period, steady: p.steady, hold: p.hold, sway: p.sway, agree: p.agree, beats: p.beats.map(t => +t.toFixed(4)), bars, oneSure: clamp((rest[0] - rest[1]) / (Math.abs(rest[0]) + .3), 0, 1), key: keyOf(nt.per), cents: nt.cents, w: rel.map(r => [r.low, r.mid, r.high, r.all].map(v => +v.toFixed(3))), edge: edge.map(v => +v.toFixed(3)), four, first, last, drop, loud: ref };
}

/* Ease a song's pace without moving its key, and lean its key without moving its pace.
   rate > 1 plays faster. semis moves the pitch. Overlapping pieces are laid where the waves agree. */
function ease(chs, sr, rate, semis) {
  const up = 2 ** (semis / 12), st = rate / up; let out = chs;
  if (Math.abs(st - 1) > 1e-4) {
    const seq = Math.round(sr * .072), ov = Math.round(sr * .012), seek = Math.round(sr * .015), L = chs[0].length, step = seq - ov, n = Math.floor(L / st), mono = new Float32Array(L);
    for (const c of chs) for (let i = 0; i < L; i++) mono[i] += c[i];
    out = chs.map(() => new Float32Array(n + seq * 2)); const tail = new Float32Array(ov); let o = 0, pos = 0;
    for (const [c, d] of chs.map((c, i) => [c, out[i]])) d.set(c.subarray(0, seq)); let src = 0; o = step;
    while (o < n) {
      const want = Math.round((o + seq / 2) * st - seq / 2), nat = src + step; /* what would have come next, to match against */
      const sc = p => { let c = 0, e = 1e-9; for (let i = 0; i < ov; i += 3) { const v = mono[p + i] || 0; c += v * (mono[nat + i] || 0); e += v * v } return c / Math.sqrt(e) };
      let b = want, bv = -Infinity; for (let p = Math.max(0, want - seek); p <= want + seek; p += 6) { const v = sc(p); if (v > bv) { bv = v; b = p } } for (let p = b - 5; p <= b + 5; p++) if (p >= 0) { const v = sc(p); if (v > bv) { bv = v; b = p } }
      for (let k = 0; k < chs.length; k++) { const c = chs[k], d = out[k]; for (let i = 0; i < ov; i++) { const f = i / ov; d[o + i] = d[o + i] * (1 - f) + (c[b + i] || 0) * f } for (let i = ov; i < seq; i++) d[o + i] = c[b + i] || 0 }
      src = b; o += step;
    }
    out = out.map(d => d.slice(0, n));
  }
  if (Math.abs(up - 1) > 1e-5) {
    const n = Math.floor(out[0].length / up), T = 12, cut = Math.min(1, 1 / up) * .96, R = 256, tab = new Float32Array((2 * T) * (R + 1));
    for (let r = 0; r <= R; r++) for (let j = 0; j < 2 * T; j++) { const d = j - T + 1 - r / R, a = d * cut * Math.PI; tab[r * 2 * T + j] = (Math.abs(a) < 1e-6 ? 1 : Math.sin(a) / a) * cut * (.5 + .5 * Math.cos(Math.PI * clamp(d / T, -1, 1))) }
    out = out.map(c => { const d = new Float32Array(n); for (let i = 0; i < n; i++) { const p = i * up, q = Math.floor(p), r = Math.round((p - q) * R) * 2 * T; let s = 0; for (let j = 0; j < 2 * T; j++) s += (c[q + j - T + 1] || 0) * tab[r + j]; d[i] = s } return d });
  }
  return out;
}

if (typeof module !== 'undefined') module.exports = { listen, ease, apart, onsets, pulse, keyOf };
else self.onmessage = e => { const { id, op, a } = e.data; try { if (op === 'listen') self.postMessage({ id, r: listen(a.x, a.sr) }); else { const r = ease(a.chs, a.sr, a.rate, a.semis); self.postMessage({ id, r }, r.map(c => c.buffer)) } } catch (x) { self.postMessage({ id, err: String(x) }) } };
