/* Focused contract test for the visual section. The browser shoot/drive tests the mounted page. */
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { ttRead } from "./src/kernel/torus_twist.mjs";

const src = readFileSync(new URL("./src/sections/torus_twist_section.js", import.meta.url), "utf8");
const checks = [
  ["three panels", ["ttWhat", "ttFixed", "ttDisc"].every((id) => src.includes(id))],
  ["presets", ["z2", "z3", "z4", "z6", "arnold", "p229"].every((id) => src.includes(id))],
  ["scope wording", src.includes("not an orbifold") && src.includes("no physical claim")],
  ["2D and 3D canvases", src.includes("ttPlan") && src.includes("ttTorus")],
  ["explicit agreement wording", src.includes("listed by explicit enumeration") && src.includes("the two agree")],
  ["elliptic reference", ttRead([[0, -1], [1, -1]]).fixed.points.length === 3 && ttRead([[0, -1], [1, -1]]).tau.which.includes("hexagonal")],
  ["hyperbolic reference", ttRead([[2, 1], [1, 1]]).type === "hyperbolic" && ttRead([[2, 1], [1, 1]]).fixed.points.length === 1],
  ["p229 reference", ttRead([[106, 855], [15, 121]]).smith.count === 225],
];
/* Disc geometry: the section's own drawing helpers, checked against the UHG point of the preserved
 * form, [A, B, C] ↦ ((A − C)/(A + C), B/(A + C)), which is interior (B² − 4AC < 0) for an elliptic twist
 * and exterior for a hyperbolic one, whose polar chord must join the two boundary fixed points. */
const H = new Function(src + "; return { ttKlein, ttBoundaryRoots, ttRandom };")();
let seed = 12345;
const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const near = (x, y) => Math.abs(x - y) < 1e-9;
const discOk = (A) => {
  const R = ttRead(A), Q = R.form.Q;
  if (!Q) return true;
  const [a, b, c] = Q;
  if (R.tau && R.tau.tau) {
    const k = H.ttKlein(R.tau.tau[0], R.tau.tau[1]);
    return Math.hypot(k[0], k[1]) < 1 && near(k[0], (a - c) / (a + c)) && near(k[1], b / (a + c));
  }
  const ends = H.ttBoundaryRoots(A);
  return ends.every((k) => near(Math.hypot(k[0], k[1]), 1) && near((a - c) * k[0] + b * k[1] - (a + c), 0));
};
const randoms = Array.from({ length: 400 }, () => H.ttRandom(rnd));
checks.push(
  ["disc: Z3 τ interior at the UHG point (0, −1/2)", (() => { const k = H.ttKlein(0.5, Math.sqrt(3) / 2); return near(k[0], 0) && near(k[1], -0.5); })()],
  ["disc: presets agree with the UHG point / polar chord", [[[0, -1], [1, -1]], [[0, -1], [1, 0]], [[1, -1], [1, 0]], [[2, 1], [1, 1]], [[106, 855], [15, 121]]].every(discOk)],
  ["disc: hyperbolic chord ends on the boundary", H.ttBoundaryRoots([[2, 1], [1, 1]]).length === 2],
  ["random: 400 draws in SL2(Z), entries ≤ 60", randoms.every((M) => M[0][0] * M[1][1] - M[0][1] * M[1][0] === 1 && M.flat().every((e) => Number.isSafeInteger(e) && Math.abs(e) <= 60))],
  ["random: every draw passes the disc check", randoms.every(discOk)],
  ["random: all three types appear", new Set(randoms.map((M) => ttRead(M).type)).size >= 3],
);
for (const [name, ok] of checks) { assert.ok(ok, name); console.log("ok", name); }
console.log(`${checks.length} checks passed, 0 failed (torus-twist section contract)`);
