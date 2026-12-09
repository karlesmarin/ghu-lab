/* torus_twist.mjs — one integer matrix A in SL(2,Z), read three ways: as an orbifold twist, as a
 * point of the moduli disc, and as a map of the torus with its fixed points.
 *
 * Copyright (c) 2026 Carles Marin. All rights reserved.
 * Author: Carles Marin <karlesmarin@gmail.com>  (with Claude, Anthropic, as assistant)
 *
 * WHY THIS EXISTS.  `orbifold_section.js` accepts a twist only if it has finite order, because only
 * then is T²/<A> an orbifold.  But the same SL(2,Z) also contains the hyperbolic matrices — the
 * "cat maps" — and the two families answer the same questions with the same arithmetic:
 *
 *   * WHERE A CAN ACT.  A finite-order A is a symmetry of the torus C/(Z+τZ) only for the τ it fixes
 *     as a Möbius map: Z₄ only at τ = i (the square torus), Z₃ and Z₆ only at τ = ρ = e^{2πi/3}
 *     (the hexagonal torus), Z₂ (= −I) at every τ.  A hyperbolic A fixes no τ inside the disc; it
 *     fixes two points of the boundary, the two roots of the binary quadratic form it preserves.
 *   * ITS FIXED POINTS ON THE TORUS.  #Fix(A) = |det(A − I)| = |2 − tr A| (Lefschetz), and the fixed
 *     points form the group Z²·(A − I)⁻¹ / Z², of Smith type (d₁, d₂).  For the orbifolds these are
 *     the branes: 4, 3, 2, 1 for Z₂, Z₃, Z₄, Z₆.  For −I they are the 2-torsion points, and in the
 *     same way, when A = A₀² with A₀ of determinant −1 and trace s, A − I = s·A₀ and the fixed
 *     points are exactly the s-torsion points (Z/s)² (Cayley–Hamilton: A₀² = s·A₀ + I).
 *   * THE FORM IT PRESERVES.  A = [[a,b],[c,d]] fixes Q = [c, d − a, −b] (Q∘A = Q), of discriminant
 *     t² − 4 up to a square; conjugacy classes of hyperbolic A of a given trace are classes of such
 *     forms (Latimer–MacDuffee — the theorem `rotations.mjs` cites for the finite-order case).
 *
 * NONE OF THE MATHEMATICS IS OURS: Lefschetz, Smith normal form, the elliptic points of SL(2,Z) and
 * Latimer–MacDuffee are classical.  The two routes to the fixed points — the formula |2 − tr A| and
 * an explicit enumeration of (A − I)⁻¹ Z² mod Z² — are independent, and `_test_torus_twist.mjs`
 * makes them agree.
 *
 * D3: pure functions, no DOM.  Exact integer arithmetic for everything that is certified; the τ of
 * an elliptic A is floating point and only used to NAME the point (i or ρ).
 */

const ttGcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };

/* Validate: a 2×2 integer matrix of determinant +1.  Returns {A} or {error}. */
export function ttCheck(A) {
  if (!Array.isArray(A) || A.length !== 2 || A.some((r) => !Array.isArray(r) || r.length !== 2))
    return { error: "A must be a 2×2 matrix" };
  if (A.flat().some((x) => !Number.isSafeInteger(x))) return { error: "entries must be integers" };
  const det = A[0][0] * A[1][1] - A[0][1] * A[1][0];
  if (det !== 1) return { error: "det A = " + det + "; a twist of the torus preserving orientation has det 1" };
  return { A };
}

/* Type and order.  t = tr A.  |t| < 2 elliptic (orders 4, 6, 3 for t = 0, 1, −1); t = ±2 parabolic
 * or ±I; |t| > 2 hyperbolic (infinite order). */
export function ttType(A) {
  const t = A[0][0] + A[1][1];
  const isI = A[0][0] === 1 && A[1][1] === 1 && A[0][1] === 0 && A[1][0] === 0;
  const isMinusI = A[0][0] === -1 && A[1][1] === -1 && A[0][1] === 0 && A[1][0] === 0;
  if (isI) return { trace: t, type: "identity", order: 1 };
  if (isMinusI) return { trace: t, type: "elliptic", order: 2 };
  if (t === 0) return { trace: t, type: "elliptic", order: 4 };
  if (t === 1) return { trace: t, type: "elliptic", order: 6 };
  if (t === -1) return { trace: t, type: "elliptic", order: 3 };
  if (Math.abs(t) === 2) return { trace: t, type: "parabolic", order: Infinity };
  return { trace: t, type: "hyperbolic", order: Infinity };
}

/* The τ in the upper half-plane fixed by τ ↦ (aτ + b)/(cτ + d), for elliptic A ≠ ±I:
 * cτ² + (d − a)τ − b = 0, τ = ((a − d) ± i·sqrt(4 − t²)) / (2c), the root with Im τ > 0; then its
 * SL(2,Z)-reduction to the standard fundamental domain, which must be i or ρ. */
export function ttFixedTau(A) {
  const { type, order, trace: t } = ttType(A);
  if (type !== "elliptic") return { none: type === "identity" ? "every τ" : "no τ inside the disc" };
  if (order === 2) return { every: true, note: "−I fixes every τ: T²/Z₂ exists for every torus shape" };
  const a = A[0][0], c = A[1][0], d = A[1][1];
  const re = (a - d) / (2 * c), im = Math.sqrt(4 - t * t) / (2 * Math.abs(c));
  let x = re, y = im;
  for (let k = 0; k < 200; k++) {
    x -= Math.round(x);
    const r2 = x * x + y * y;
    if (r2 < 1 - 1e-12) { x = -x / r2; y = y / r2; } else break;
  }
  const which = Math.abs(x) < 1e-9 && Math.abs(y - 1) < 1e-9 ? "i (square torus)"
    : Math.abs(Math.abs(x) - 0.5) < 1e-9 && Math.abs(y - Math.sqrt(3) / 2) < 1e-9 ? "ρ (hexagonal torus)" : "?";
  return { tau: [re, im], reduced: [x, y], which };
}

/* Smith normal form of A − I: (d₁, d₂) with d₁ | d₂ and d₁d₂ = |det(A − I)| = |2 − t|. */
export function ttSmith(A) {
  const m = [A[0][0] - 1, A[0][1], A[1][0], A[1][1] - 1];
  const det = Math.abs(m[0] * m[3] - m[1] * m[2]);
  if (det === 0) return { degenerate: true };
  const d1 = ttGcd(ttGcd(m[0], m[1]), ttGcd(m[2], m[3]));
  return { d1, d2: det / d1, count: det };
}

/* Explicit fixed points: x ∈ [0,1)² with A x ≡ x mod Z², i.e. x = (A − I)⁻¹ n.  With D = det(A − I)
 * and adj the adjugate, x = adj·n / D, so every fixed point is (p/N, q/N), N = |D|, enumerated by n
 * over the box [0, N)² — independently of the Smith form.  Capped: refuses N > cap. */
export function ttFixedPoints(A, cap = 2000) {
  const m = [A[0][0] - 1, A[0][1], A[1][0], A[1][1] - 1];
  const D = m[0] * m[3] - m[1] * m[2];
  if (D === 0) return { degenerate: true, note: "A − I is singular: a whole subtorus is fixed" };
  const N = Math.abs(D), s = Math.sign(D);
  if (N > cap) return { capped: true, count: N };
  const adj = [m[3], -m[1], -m[2], m[0]];
  const mod = (v) => ((v % N) + N) % N;
  const seen = new Map();
  for (let n1 = 0; n1 < N && seen.size < N; n1++) for (let n2 = 0; n2 < N && seen.size < N; n2++) {
    const p = mod(s * (adj[0] * n1 + adj[1] * n2)), q = mod(s * (adj[2] * n1 + adj[3] * n2));
    seen.set(p + "," + q, [p, q]);
  }
  return { denominator: N, points: [...seen.values()] };
}

/* The binary quadratic form preserved by A: Q = [c, d − a, −b] made primitive, with Q∘A = Q verified
 * by substitution, and its discriminant. */
export function ttForm(A) {
  const [[a, b], [c, d]] = A;
  let Q = [c, d - a, -b];
  const g = ttGcd(ttGcd(Q[0], Q[1]), Q[2]);
  if (g === 0) return { none: "A = ±I preserves every form" };
  Q = Q.map((x) => x / g);
  if (Q[0] < 0 || (Q[0] === 0 && Q[1] < 0)) Q = Q.map((x) => -x);
  const f = (x, y) => Q[0] * x * x + Q[1] * x * y + Q[2] * y * y;
  const A2 = f(a, c), C2 = f(b, d), B2 = f(a + b, c + d) - A2 - C2;
  return { Q, disc: Q[1] * Q[1] - 4 * Q[0] * Q[2], preserved: A2 === Q[0] && B2 === Q[1] && C2 === Q[2] };
}

/* Everything at once, for a section. */
export function ttRead(A, cap = 2000) {
  const chk = ttCheck(A);
  if (chk.error) return chk;
  return { A, ...ttType(A), tau: ttFixedTau(A), smith: ttSmith(A), fixed: ttFixedPoints(A, cap), form: ttForm(A) };
}
