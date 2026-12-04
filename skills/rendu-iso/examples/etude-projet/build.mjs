// Études de projet: a large electrical plan lies on the ground beside the building it describes,
// cut open from the workshop to the flats. The plan lights up (study), the tender sheet is priced
// line by line (soumission), then the building lights floor by floor along the same layout (chantier).
// node build.mjs [--out <dir>]
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import * as k from "../../kit/iso-kit.mjs";
import * as G from "../../kit/lathe.mjs";
import * as R from "../../kit/rendu.mjs";
import * as E from "../../kit/elec.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT = process.argv.includes("--out") ? resolve(process.argv[process.argv.indexOf("--out") + 1]) : HERE;
const ID = "etude-projet";
R.scope(ID);

const WIDTH = 1200, HEIGHT = 780;

// ---- world (1 unit ≈ 10 cm) ---------------------------------------------------
const PLINTH = { x: -118, y: -96, w: 248, d: 236, r: 3 };       // x -118..130, y -96..140
const B = { x0: -40, x1: 110, y0: -80, y1: 10 };                // building inner footprint
const T = 6;                                                     // back wall thickness
const SLAB = 4;
const LEVELS = [0, 54, 108];                                     // slab bottoms; floor top = +SLAB
const ROOF = 162;
const FT = LEVELS.map((z) => z + SLAB);
const RISER = [52, -78.6];
const STEPS = [
  { label: "Étudier", text: "Le plan électrique, phase par phase", hold: 3400 },
  { label: "Soumissionner", text: "Des quantités tirées du plan", hold: 3400 },
  { label: "Réaliser", text: "Le chantier suit l'étude", hold: 5600 },
];

const P = k.fitProjection(
  [...k.boxCorners(PLINTH, -5, 0), ...k.boxCorners({ x: B.x0 - T, y: B.y0 - T, w: B.x1 - B.x0 + T, d: B.y1 - B.y0 + T }, 0, ROOF + 8)],
  WIDTH, HEIGHT, { pad: 40, azimuth: 45 },
);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const D = (points, style) => k.dotsSvg(points, style);
const at = (p) => k.iso(p, P);
const poly = (pts, closed = true) => R.poly3(pts, P, closed);
const KS = k.cameraOf(P).k;

// ---- the typical floor layout (offices), shared by the plan and the building ---------
// Every route starts at the riser. Devices: [x, y, kind].
const LAYOUT = {
  routes: [
    [[RISER[0], RISER[1]], [100, RISER[1]], [100, -66]],
    [[60, RISER[1]], [60, -56], [77, -56]],
    [[RISER[0], RISER[1]], [RISER[0], -28], [15, -28]],
  ],
  devices: [[100, -66, "lamp"], [77, -56, "box"], [15, -28, "box"]],
  desks: [{ x: 62, y: -50, w: 30, d: 14 }, { x: 0, y: -24, w: 30, d: 14 }],
  partitions: [[[30, B.y0], [30, -52]], [[30, -52], [44, -52]]],
};

// ---- ground ----------------------------------------------------------------------
function ground() {
  const out = [];
  out.push(`<path class="iso-halo" d="${k.haloOf(k.insetPlan(PLINTH, -6), -5, 0.1, P)}" style="opacity:.2;filter:blur(18px)"/>`);
  out.push(S(k.slabOf(PLINTH, -5, 5, P, 3, 0.6), { tone: "mid" }));
  const j = [];
  for (let x = PLINTH.x + 25; x < PLINTH.x + PLINTH.w; x += 25) j.push(k.lineOnTop([x, B.y1 + 14], [x, PLINTH.y + PLINTH.d - 1], 0, P));
  out.push(L(j.join(""), { tone: "faint" }));
  return out.join("");
}

// ---- building shell -----------------------------------------------------------------
function backWalls() {
  const out = [];
  out.push(`<path class="iso-halo" d="${k.haloOf({ x: B.x0 - T, y: B.y0 - T, w: B.x1 - B.x0 + T, d: B.y1 - B.y0 + T, r: 1 }, 0, 2, P)}"/>`);
  out.push(S(k.slabOf({ x: B.x0 - T, y: B.y0 - T, w: T, d: B.y1 - B.y0 + T, r: 0.3 }, 0, ROOF + SLAB, P, 1), { tone: "mid" }));
  out.push(S(k.slabOf({ x: B.x0 - T, y: B.y0 - T, w: B.x1 - B.x0 + T, d: T, r: 0.3 }, 0, ROOF + SLAB, P, 1), { tone: "mid" }));
  // windows on the inner faces, one per level on each wall
  LEVELS.forEach((z, i) => {
    out.push(R.windowSvg("x", B.x0, -40, -2, FT[i] + 16, FT[i] + 42, P, { depth: 3, mullions: [-21], sill: false, tone: "lo" }));
    if (i > 0) out.push(R.windowSvg("y", B.y0, 70, 102, FT[i] + 18, FT[i] + 42, P, { depth: 3, mullions: [86], sill: false, tone: "lo" }));
  });
  // cut tops of the walls, hatched
  const hatch = [];
  for (let y = B.y0 - T + 5; y < B.y1; y += 5) hatch.push(k.lineOnTop([B.x0 - T + 0.5, y], [B.x0 - 0.5, y - 3.5], ROOF + SLAB, P));
  for (let x = B.x0 + 3; x < B.x1; x += 5) hatch.push(k.lineOnTop([x, B.y0 - 0.5], [x + 3.5, B.y0 - T + 0.5], ROOF + SLAB, P));
  return out.join("");
}

function slab(z, { roof = false } = {}) {
  const out = [];
  const plan = { x: B.x0, y: B.y0, w: B.x1 - B.x0, d: B.y1 - B.y0, r: 0.3 };
  out.push(S(k.slabOf(plan, z, SLAB, P, 1, 0.4), { tone: "mid" }));
  // section hatch on the cut edges (front x and y faces)
  const h = [];
  for (let y = B.y0 + 3; y < B.y1; y += 4) h.push(poly([[B.x1, y, z + 0.4], [B.x1, y - 2.4, z + SLAB - 0.4]], false));
  for (let x = B.x0 + 3; x < B.x1; x += 4) h.push(poly([[x, B.y1, z + 0.4], [x - 2.4, B.y1, z + SLAB - 0.4]], false));
  if (roof) {
    out.push(S(k.slabOf({ x: B.x1 - 3, y: B.y0, w: 3, d: B.y1 - B.y0, r: 0.2 }, z + SLAB, 5, P, 1), { tone: "mid" }));
    out.push(S(k.slabOf({ x: B.x0, y: B.y1 - 3, w: B.x1 - B.x0 - 3, d: 3, r: 0.2 }, z + SLAB, 5, P, 1), { tone: "mid" }));
    out.push(S(k.slabOf({ x: 60, y: -66, w: 30, d: 22, r: 1 }, z + SLAB, 12, P, 2, 0.5), { tone: "mid" }));
    const grille = [];
    for (let x = 64; x < 88; x += 3) grille.push(k.lineOnTop([x, -62], [x, -48], z + SLAB + 12, P));
    out.push(L(grille.join(""), { tone: "lo" }));
  } else {
    // floor finish lines

  }
  return out.join("");
}

// chunky furniture for the "icone" look: solid blocks, no legs
const block = (x, y, z, w, d, h) => S(k.slabOf({ x, y, w, d, r: 1.2 }, z, h, P, 3, 0.6), { tone: "hi" });
const tableB = (x, y, z, w, d, h) => block(x, y, z, w, d, h);
// small helpers for furniture
const floorBox = (x, y, z, step, delay) =>
  S(k.slabOf({ x: x - 3, y: y - 3, w: 6, d: 6, r: 0.6 }, z, 1.4, P, 2), { tone: "hi" }) + R.ledSvg([x + 1.4, y + 1.4, z + 1.4], P, { step, delay, size: 0.55 });
function monitor(x, y, z, step, delay) {
  const out = [S(k.slabOf({ x: x - 3, y: y - 2, w: 6, d: 4, r: 0.6 }, z, 0.8, P, 2), { tone: "mid" })];
  out.push(S(k.slabOf({ x: x - 0.6, y: y - 0.6, w: 1.2, d: 1.2, r: 0.2 }, z + 0.8, 4, P, 1), { tone: "mid", crease: "none" }));
  out.push(S(k.slabOf({ x: x - 9, y: y - 0.8, w: 18, d: 1.4, r: 0.3 }, z + 4, 11, P, 1), { tone: "hi" }));
  out.push(`<path d="${poly(R.quad("y", y + 0.62, x - 8, x + 8, z + 5, z + 14))}" fill="var(--anatomy-shade-1)"/>`);
  out.push(R.litSvg(`<path d="${poly(R.quad("y", y + 0.64, x - 7.6, x + 7.6, z + 5.4, z + 13.6))}" fill="var(--r-a100)"/>` + L(poly([[x - 6, y + 0.66, z + 8], [x - 2, y + 0.66, z + 10.5], [x + 1, y + 0.66, z + 9], [x + 6, y + 0.66, z + 12]], false), { tone: "blue" }), step, { delay }));
  return out.join("");
}
function sofa(x, y, z, w) {
  const out = [];
  out.push(S(k.slabOf({ x, y, w, d: 15, r: 1.5 }, z, 7, P, 3, 0.5), { tone: "mid" }));
  out.push(S(k.slabOf({ x, y, w, d: 4, r: 1.2 }, z + 7, 9, P, 3, 0.5), { tone: "mid" }));
  out.push(S(k.slabOf({ x, y: y + 4, w: 4, d: 11, r: 1.2 }, z + 7, 5, P, 3), { tone: "mid" }));
  out.push(S(k.slabOf({ x: x + w / 2 - 0.4, y: y + 4, w: 0.8, d: 11, r: 0.2 }, z + 7, 0.2, P, 1), { tone: "mid", crease: "none" }));
  out.push(S(k.slabOf({ x: x + w - 4, y: y + 4, w: 4, d: 11, r: 1.2 }, z + 7, 5, P, 3), { tone: "mid" }));
  return out.join("");
}
const route3 = (pts, z) => pts.map(([x, y]) => [x, y, z]);

// ---- the three levels -------------------------------------------------------------
// riser segment of a level: from its floor to the next slab
function riser(i, delay) {
  return R.energySvg([[RISER[0], RISER[1], FT[i] - (i === 0 ? 0 : 0)], [RISER[0], RISER[1], LEVELS[i + 1] ?? ROOF]], P, { step: 2, delay, dur: 0.6, width: 1.6, radius: 0, ends: "none" });
}
function level0() {
  const z = FT[0], d0 = 0.2;
  const out = [];
  // TGBT on the back wall
  const tg = E.wallBox(B.y0, 58, 30, z + 12, 36, P, { face: "y", depth: 9, step: 2, delay: d0, vents: true, label: "" });
  out.push(tg.svg);
  out.push(R.energySvg([[58, B.y0 + 4.5, z + 30], [RISER[0], RISER[1], z + 30]], P, { step: 2, delay: d0 + 0.2, dur: 0.3, width: 1.6, radius: 0, ends: "none" }));
  out.push(R.energySvg([[RISER[0], RISER[1], z + 30], [RISER[0], RISER[1], LEVELS[1]]], P, { step: 2, delay: d0 + 0.5, dur: 0.5, width: 1.6, radius: 0, ends: "none" }));
  // circuits on the floor: to the machine and the workbench
  out.push(R.energySvg([[80, B.y0 + 4.5, z + 12], [80, RISER[1], z + 0.6], [96, RISER[1], z + 0.6], [96, -49, z + 0.6]], P, { step: 2, delay: d0 + 0.5, dur: 0.8, width: 1.2, radius: 3, ends: "to" }));
  out.push(R.energySvg([[66, B.y0 + 4.5, z + 12], [66, RISER[1] + 2, z + 0.6], [RISER[0] - 4, RISER[1] + 2, z + 0.6], [RISER[0] - 4, -22, z + 0.6], [36, -22, z + 0.6]], P, { step: 2, delay: d0 + 0.6, dur: 1.0, width: 1.2, radius: 3, ends: "to" }));
  // machine (a press / CNC cabinet) with its screen
  const M = { x: 74, y: -48, w: 32, d: 22, r: 1.2 };
  out.push(`<path class="iso-halo" d="${k.haloOf(M, z, 0.1, P)}"/>`);
  out.push(S(k.slabOf(M, z, 8, P, 3, 0.5), { tone: "mid" }));
  out.push(S(k.slabOf(k.insetPlan(M, 1.5), z + 8, 22, P, 3, 0.5), { tone: "hi", crease: "lo" }));
  out.push(E.faceRect("y", M.y + M.d - 1.5, M.x + 4, M.x + 18, z + 14, z + 27, P, { fill: "var(--anatomy-shade-1)", tone: "lo" }));
  out.push(R.litSvg(`<path d="${poly(R.quad("y", M.y + M.d - 1.48, M.x + 4.6, M.x + 17.4, z + 14.6, z + 26.4))}" fill="var(--r-a100)"/>` + L(poly([[M.x + 6, M.y + M.d - 1.46, z + 17], [M.x + 10, M.y + M.d - 1.46, z + 22], [M.x + 13, M.y + M.d - 1.46, z + 19], [M.x + 16, M.y + M.d - 1.46, z + 24]], false), { tone: "blue" }), 2, { delay: d0 + 1.2 }));
  out.push(R.ledSvg([M.x + 24, M.y + M.d - 1.5, z + 24], P, { step: 2, delay: d0 + 1.3, size: 0.8 }));
  out.push(D([[M.x + 22, M.y + M.d - 1.5, z + 18], [M.x + 26, M.y + M.d - 1.5, z + 18]].map(at), { size: 0.9, tone: "mid" }));
  out.push(L([0, 1, 2, 3].map((i) => poly([[M.x + M.w - 1.5, M.y + 5 + i * 1.8, z + 12], [M.x + M.w - 1.5, M.y + 5 + i * 1.8, z + 22]], false)).join(""), { tone: "lo" }));
  // workbench with a toolbox, a pallet of cable drums
  out.push(tableB(4, -30, z, 32, 14, 20, P));
  out.push(S(k.slabOf({ x: 10, y: -27, w: 12, d: 6, r: 0.6 }, z + 20, 5, P, 2), { tone: "hi" }));
  out.push(S(k.slabOf({ x: 74, y: -16, w: 26, d: 18, r: 0.4 }, z, 3, P, 2), { tone: "mid" }));
  for (const [cx, cy] of [[80, -10], [94, -10]]) {
    const F = G.frameOf([cx, cy - 5, z + 3 + 7], [0, 1, 0], [1, 0, 0], [0, 0, 1]);
    out.push(S(G.disc(0, 1, 7, F, P), { tone: "mid" }));
    out.push(S(G.disc(1, 9, 5, F, P), { tone: "mid", crease: "none" }));
    out.push(L([2, 3.6, 5.2, 6.8, 8.4].map((s) => G.arcOf(F, s, 5, P)).join(""), { tone: "lo" }));
    out.push(S(G.disc(9, 10, 7, F, P), { tone: "mid" }));
  }
  out.push(R.poolSvg([90, -37, z], 26, P, { step: 2, delay: d0 + 1.2 }));
  return out.join("");
}
function level1() {
  const z = FT[1], d0 = 1.2;
  const out = [];
  out.push(riser(1, d0));
  LAYOUT.routes.forEach((r, i) => out.push(R.energySvg(route3(r, z + 0.6), P, { step: 2, delay: d0 + 0.4 + i * 0.15, dur: 0.8, width: 1.2, radius: 3, ends: "to" })));
  // partition
  out.push(S(k.slabOf({ x: 30, y: B.y0, w: 2, d: 28, r: 0.2 }, z, 34, P, 1), { tone: "mid" }));
  out.push(floorBox(77, -56, z, 2, d0 + 1.1), floorBox(15, -28, z, 2, d0 + 1.2));
  for (const d of LAYOUT.desks) {
    out.push(tableB(d.x, d.y, z, d.w, d.d, 18, P));
    out.push(monitor(d.x + d.w / 2, d.y + 4, z + 18, 2, d0 + 1.2));
  }
  out.push(E.floorLamp(100, -66, z, P, { step: 2, delay: d0 + 1.0, height: 38, reach: 26 }));
  return out.join("");
}
function level2() {
  const z = FT[2], d0 = 2.2;
  const out = [];
  out.push(riser(2, d0));
  out.push(R.energySvg(route3([[RISER[0], RISER[1]], [104, RISER[1]], [104, -50]], z + 0.6), P, { step: 2, delay: d0 + 0.4, dur: 0.8, width: 1.2, radius: 3, ends: "to" }));
  out.push(R.energySvg(route3([[RISER[0], RISER[1]], [RISER[0], -36], [38, -36]], z + 0.6), P, { step: 2, delay: d0 + 0.5, dur: 0.8, width: 1.2, radius: 3, ends: "to" }));
  out.push(E.socket("y", B.y0, 84, z + 10, P, { step: 2, delay: d0 + 1.0, double: true }));
  out.push(R.energySvg([[RISER[0] + 2, RISER[1], z + 10], [78, RISER[1], z + 10]], P, { step: 2, delay: d0 + 0.6, dur: 0.5, width: 1.1, radius: 0, ends: "to" }));
  out.push(sofa(60, -74, z, 40));
  out.push(tableB(68, -48, z, 22, 10, 7, P));
  out.push(tableB(4, -32, z, 26, 16, 18, P));
  out.push(E.floorLamp(104, -50, z, P, { step: 2, delay: d0 + 1.0, height: 38, reach: 26 }));
  out.push(E.floorLamp(38, -36, z, P, { step: 2, delay: d0 + 1.1, height: 38, reach: 24 }));
  return out.join("");
}

// ---- the plan sheet on the ground ------------------------------------------------------
const SHEET = { x: -108, y: 24, w: 230, d: 108 };
const SZ = 0.5;                                                   // sheet top
const SC = 0.9, SX0 = -98, SY0 = 32;
const M = ([x, y]) => [SX0 + (x - B.x0) * SC, SY0 + (y - B.y0) * SC, SZ + 0.05];
function sheet() {
  const out = [];
  const s = SHEET;
  out.push(`<path class="iso-halo" d="${k.haloOf(s, 0, 0.1, P)}" style="opacity:.16;filter:blur(8px)"/>`);
  out.push(S(k.slabOf({ ...s, r: 0.2 }, 0, SZ, P, 1), { tone: "lo", crease: "none" }));
  // a rolled plan resting against the far edge, and its tube
  const F = G.frameOf([s.x + 14, s.y - 7, 4], [1, 0, 0], [0, 1, 0], [0, 0, 1]);
  out.push(S(G.disc(0, 70, 4, F, P), { tone: "mid", crease: "none" }));
  out.push(L(G.arcOf(F, 6, 4, P) + G.arcOf(F, 64, 4, P), { tone: "faint" }));
  out.push(S(G.disc(70, 70.6, 4.4, F, P), { tone: "mid" }));
  // border and title block
  out.push(L(k.planOutline({ x: s.x + 3, y: s.y + 3, w: s.w - 6, d: s.d - 6, r: 0 }, SZ, P, 1), { tone: "lo" }));
  const tb = { x: s.x + 186, y: s.y + 82, w: 38, d: 20 };
  out.push(L(k.planOutline({ ...tb, r: 0 }, SZ, P, 1) + k.lineOnTop([tb.x, tb.y + 7], [tb.x + tb.w, tb.y + 7], SZ, P) + k.lineOnTop([tb.x + 20, tb.y + 7], [tb.x + 20, tb.y + tb.d], SZ, P), { tone: "lo" }));
  out.push(L([3, 5].map((dy) => k.lineOnTop([tb.x + 3, tb.y + dy], [tb.x + 26, tb.y + dy], SZ, P)).join("") + [11, 14].map((dy) => k.lineOnTop([tb.x + 3, tb.y + dy], [tb.x + 15, tb.y + dy], SZ, P)).join(""), { tone: "mid", free: true }));
  // SIA phases strip in the title block: 6 cells, the study ones light
  for (let i = 0; i < 6; i++) {
    const c = { x: tb.x + 22 + i * 2.6, y: tb.y + 10, w: 2, d: 5 };
    out.push(`<path class="r-bar" data-step="0" style="--r-delay:${(1.6 + i * 0.12).toFixed(2)}s;transition-delay:var(--r-delay)" d="${poly([[c.x, c.y, SZ + 0.05], [c.x + c.w, c.y, SZ + 0.05], [c.x + c.w, c.y + c.d, SZ + 0.05], [c.x, c.y + c.d, SZ + 0.05]])}"/>`);
  }
  // the floor plan: walls (double line), partition, desks, axes and dimensions
  const wallsOut = [[B.x0, B.y1], [B.x0, B.y0], [B.x1, B.y0]];
  const inset = [[B.x0 + T * 0.6, B.y1], [B.x0 + T * 0.6, B.y0 + T * 0.6], [B.x1, B.y0 + T * 0.6]];
  out.push(L(poly(wallsOut.map(M), false) + poly(inset.map(M), false), { tone: "hi" }));
  out.push(L(poly([[B.x1, B.y0], [B.x1, B.y1], [B.x0, B.y1]].map(M), false), { tone: "lo", dashed: true }));
  out.push(L(LAYOUT.partitions.map((p) => poly(p.map(M), false)).join(""), { tone: "hi" }));
  out.push(L(LAYOUT.desks.map((d) => poly([[d.x, d.y], [d.x + d.w, d.y], [d.x + d.w, d.y + d.d], [d.x, d.y + d.d]].map(M))).join(""), { tone: "mid" }));
  // axes with bubbles
  const ax = [];
  const bubbles = [];
  for (const x of [B.x0, 35, B.x1]) {
    ax.push(poly([M([x, B.y0]), M([x, B.y1 + 2.4])], false));
    bubbles.push(k.ring(...M([x, B.y1 + 5]).slice(0, 2), 2.2, SZ + 0.05, P, 16));
  }
  out.push(L(ax.join(""), { tone: "faint" }), L(bubbles.join(""), { tone: "lo" }));
  // dimension line along the front
  const dy = B.y1 + 10.5;
  const dim = [poly([M([B.x0, dy]), M([B.x1, dy])], false)];
  for (const x of [B.x0, 35, B.x1]) dim.push(poly([M([x - 1.6, dy + 1.6]), M([x + 1.6, dy - 1.6])], false));
  out.push(L(dim.join(""), { tone: "lo" }));
  out.push(L(poly([M([B.x0 + 20, dy - 2.5]), M([B.x0 + 40, dy - 2.5])], false) + poly([M([60, dy - 2.5]), M([80, dy - 2.5])], false), { tone: "mid", free: true }));
  // riser symbol
  const rs = M(RISER);
  out.push(L(poly([[rs[0] - 1.6, rs[1] - 1.6, rs[2]], [rs[0] + 1.6, rs[1] - 1.6, rs[2]], [rs[0] + 1.6, rs[1] + 1.6, rs[2]], [rs[0] - 1.6, rs[1] + 1.6, rs[2]]]) + poly([[rs[0] - 1.6, rs[1] - 1.6, rs[2]], [rs[0] + 1.6, rs[1] + 1.6, rs[2]]], false), { tone: "hi" }));
  // circuits: the study, drawn in blue
  LAYOUT.routes.forEach((r, i) => out.push(R.energySvg(r.map(M), P, { step: 0, delay: 0.3 + i * 0.25, dur: 1.0, width: 0.8, radius: 1.2, ends: "to", bed: false, speed: 1.3 })));
  // device symbols
  for (const [x, y, kind] of LAYOUT.devices) {
    const [px, py] = M([x, y]);
    if (kind === "lamp") out.push(L(k.ring(px, py, 2.2, SZ + 0.05, P, 16) + k.lineOnTop([px - 1.5, py - 1.5], [px + 1.5, py + 1.5], SZ + 0.05, P) + k.lineOnTop([px - 1.5, py + 1.5], [px + 1.5, py - 1.5], SZ + 0.05, P), { tone: "hi" }));
    else out.push(L(k.planOutline({ x: px - 1.8, y: py - 1.8, w: 3.6, d: 3.6, r: 0 }, SZ + 0.05, P, 1), { tone: "hi" }));
    out.push(R.ledSvg([px, py, SZ + 0.05], P, { step: 0, delay: 1.2, size: 0.5 }));
  }
  return out.join("");
}

// ---- the tender (soumission) on the sheet's corner: a clipped stack of pages -------------
function tender() {
  const out = [];
  const p = { x: 58, y: 38, w: 36, d: 30 };
  for (let i = 0; i < 3; i++) out.push(S(k.slabOf({ x: p.x + i * 0.8, y: p.y - i * 0.8, w: p.w, d: p.d, r: 0.2 }, SZ + i * 0.5, 0.5, P, 1), { tone: "lo", crease: "none" }));
  const z = SZ + 1.5;
  const x0 = p.x + 1.6, y0 = p.y - 1.6;
  // header and clip
  out.push(L(k.lineOnTop([x0 + 3, y0 + 4], [x0 + 18, y0 + 4], z, P), { tone: "hi", free: true }));
  out.push(S(k.slabOf({ x: x0 + 12, y: y0 - 1, w: 10, d: 3, r: 0.6 }, z, 1.2, P, 2), { tone: "mid" }));
  // eight lines: item, then a quantity bar that fills
  for (let i = 0; i < 7; i++) {
    const y = y0 + 8 + i * 2.6;
    out.push(L(k.lineOnTop([x0 + 3, y], [x0 + 12 + ((i * 5) % 7), y], z, P), { tone: "lo", free: true }));
    const w = 4 + ((i * 3) % 6);
    out.push(`<path class="r-bar" data-step="1" style="--r-delay:${(0.2 + i * 0.22).toFixed(2)}s;transition-delay:var(--r-delay)" d="${poly([[x0 + 30 - w, y - 0.7, z], [x0 + 30, y - 0.7, z], [x0 + 30, y + 0.7, z], [x0 + 30 - w, y + 0.7, z]])}"/>`);
  }
  out.push(L(k.lineOnTop([x0 + 3, y0 + 27], [x0 + 30, y0 + 27], z, P), { tone: "mid" }));
  out.push(R.ledSvg([x0 + 29, y0 + 29, z], P, { step: 1, delay: 1.9, size: 0.7 }));
  // a pencil and a triangular scale on the sheet
  const Fp = G.frameOf([62, 100, SZ + 0.9], [1, -0.3, 0].map((v) => v / Math.hypot(1, 0.3)), [0.3 / Math.hypot(1, 0.3), 1 / Math.hypot(1, 0.3), 0], [0, 0, 1]);
  out.push(S(G.solidOf([[0, 0.9], [22, 0.9], [25, 0.2]], Fp, P), { tone: "hi" }));
  const sc = { x: 58, y: 84, w: 50, d: 4 };
  out.push(S(k.slabOf({ ...sc, r: 0.2 }, SZ, 1.6, P, 1), { tone: "hi", crease: "lo" }));
  out.push(L(k.topTicks(sc.x + 2, sc.x + sc.w - 2, 2, 5, sc.y + sc.d, SZ + 1.6, [0.8, 1.6], P).minor, { tone: "lo" }));
  return out.join("");
}

// ---- assemble -----------------------------------------------------------------------
const svg = k.figureSvg({
  width: WIDTH,
  height: HEIGHT,
  label: "Un grand plan électrique posé au sol à côté du bâtiment qu'il décrit, ouvert en coupe de l'atelier aux logements. Le plan s'allume, la soumission se chiffre ligne par ligne, puis le bâtiment s'allume étage par étage en suivant exactement le tracé du plan.",
  body: [
    R.defsSvg(),
    backWalls(),
    slab(LEVELS[0]),
    level0(),
    slab(LEVELS[1]),
    level1(),
    slab(LEVELS[2]),
    level2(),
    slab(ROOF, { roof: true }),
    sheet(),
    tender(),
  ],
});

const render = R.renderHtml({ id: ID, svg, steps: STEPS, title: "Des soumissions qui collent au chantier.", bg: "none", look: "icone" });
mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, `${ID}.embed.html`), render);
writeFileSync(join(OUT, `${ID}.html`), R.pageHtml({ title: "Études de projet", render }));
console.log("wrote", join(OUT, `${ID}.html`), `(${(render.length / 1024).toFixed(0)} KB)`);
void KS;
