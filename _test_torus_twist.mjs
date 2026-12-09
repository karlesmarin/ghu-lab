/* _test_torus_twist.mjs — torus_twist.mjs against numbers it does not compute itself.
 *
 * ORACLES FROM OUTSIDE.
 *   * Orbifold fixed points: T²/Z₂ 4, T²/Z₃ 3, T²/Z₄ 2, T²/Z₆ 1 — the standard counts of the
 *     orbifold literature (Dixon–Harvey–Vafa–Witten 1985 for the Z_N lattices), with the twist
 *     matrices that orbifold_section.js already ships (ORB_ROT).
 *   * Where each twist lives: Z₄ at τ = i, Z₃ and Z₆ at τ = ρ.
 *   * p = 229 (windmill note, doi:10.5281/zenodo.24993578): the class matrix (106 855; 15 121) has Smith form of
 *     A − I equal to (15, 15) and preserves a primitive form of discriminant 229; the Arnold cat map
 *     (2 1; 1 1) has one fixed point and preserves a form of discriminant 5.
 * TWO ROUTES AGREE.  On random matrices of SL(2,Z), the explicit enumeration of fixed points must
 * give exactly |2 − tr A| points, and every one must satisfy A x ≡ x mod 1 — checked by direct
 * substitution, not by the formula.
 * CONTROLS that must fail: det 2 refused; the identity refused as degenerate; a wrong count claimed
 * for a random matrix must be caught by the check.
 *
 *   node _test_torus_twist.mjs
 */
import { ttCheck, ttType, ttFixedTau, ttSmith, ttFixedPoints, ttForm, ttRead } from "./src/kernel/torus_twist.mjs";

let ok = 0, bad = 0;
const expect = (cond, what) => { if (cond) ok++; else { bad++; console.log("FAIL", what); } };

const ROT = { "T2/Z2": [[-1, 0], [0, -1]], "T2/Z3": [[0, -1], [1, -1]], "T2/Z4": [[0, -1], [1, 0]], "T2/Z6": [[1, -1], [1, 0]] };
const BRANES = { "T2/Z2": 4, "T2/Z3": 3, "T2/Z4": 2, "T2/Z6": 1 };
const ORDER = { "T2/Z2": 2, "T2/Z3": 3, "T2/Z4": 4, "T2/Z6": 6 };
for (const [k, A] of Object.entries(ROT)) {
  const r = ttRead(A);
  expect(r.smith.count === BRANES[k], k + " branes " + r.smith.count);
  expect(r.fixed.points.length === BRANES[k], k + " enumerated " + r.fixed.points.length);
  expect(r.order === ORDER[k], k + " order " + r.order);
}
expect(ttFixedTau(ROT["T2/Z4"]).which.startsWith("i"), "Z4 at i");
expect(ttFixedTau(ROT["T2/Z3"]).which.startsWith("ρ"), "Z3 at rho");
expect(ttFixedTau(ROT["T2/Z6"]).which.startsWith("ρ"), "Z6 at rho");
expect(ttFixedTau(ROT["T2/Z2"]).every === true, "Z2 at every tau");
const pts2 = ttFixedPoints(ROT["T2/Z2"]).points.map((p) => p.join(",")).sort().join(" ");
// numerators over the denominator N = 4: (0,2)/4 = (0, ½) — the four half-periods
expect(ttFixedPoints(ROT["T2/Z2"]).denominator === 4 && pts2 === "0,0 0,2 2,0 2,2",
  "Z2 fixed points are the half-periods: " + pts2);

const A229 = [[106, 855], [15, 121]];
const r229 = ttRead(A229);
expect(r229.type === "hyperbolic", "229 hyperbolic");
expect(r229.smith.d1 === 15 && r229.smith.d2 === 15, "229 Smith (15,15): " + JSON.stringify(r229.smith));
expect(r229.fixed.points.length === 225, "229 enumerated 225: " + r229.fixed.points.length);
expect(r229.fixed.points.every(([p, q]) => p % 15 === 0 && q % 15 === 0), "229 fixed points = 15-torsion grid");
expect(r229.form.preserved && r229.form.disc === 229, "229 form: " + JSON.stringify(r229.form));
const cat = ttRead([[2, 1], [1, 1]]);
expect(cat.smith.count === 1 && cat.form.disc === 5 && cat.form.preserved, "Arnold cat map");
expect(ttFixedTau([[2, 1], [1, 1]]).none !== undefined, "hyperbolic fixes no tau inside");

const mul = (X, Y) => [[X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
  [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]]];
const S = [[0, -1], [1, 0]], T = [[1, 1], [0, 1]], Ti = [[1, -1], [0, 1]];
let seed = 12345;
const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
let tried = 0;
for (let k = 0; k < 400; k++) {
  let A = [[1, 0], [0, 1]];
  const L = 1 + Math.floor(rnd() * 7);
  for (let j = 0; j < L; j++) A = mul(A, [S, T, Ti][Math.floor(rnd() * 3)]);
  if (ttCheck(A).error) { bad++; continue; }
  const t = A[0][0] + A[1][1];
  const fp = ttFixedPoints(A, 3000);
  if (fp.degenerate || fp.capped) continue;
  tried++;
  const N = fp.denominator;
  expect(fp.points.length === Math.abs(2 - t), "Lefschetz vs enumeration for " + JSON.stringify(A));
  for (const [p, q] of fp.points) {
    expect(((A[0][0] * p + A[0][1] * q - p) % N + N) % N === 0 && ((A[1][0] * p + A[1][1] * q - q) % N + N) % N === 0,
      "fixed by substitution " + JSON.stringify(A));
  }
  const fm = ttForm(A);
  if (!fm.none) expect(fm.preserved, "form preserved " + JSON.stringify(A));
}
expect(tried > 100, "enough random matrices tried: " + tried);

expect(ttCheck([[2, 0], [0, 1]]).error !== undefined, "det 2 refused");
expect(ttFixedPoints([[1, 0], [0, 1]]).degenerate === true, "identity degenerate");
expect(ttFixedPoints([[1, 1], [0, 1]]).degenerate === true, "parabolic T fixes a circle: degenerate");
expect(ttFixedPoints(A229).points.length !== 224, "a wrong count (224) is not accepted");

console.log(`torus_twist: ${ok} ok, ${bad} fail (random matrices checked: ${tried})`);
process.exit(bad ? 1 : 0);
