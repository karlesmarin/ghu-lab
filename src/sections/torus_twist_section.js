/* torus_twist_section.js — one SL2(Z) matrix, three geometric readings.
 * A cat map is shown only as a torus automorphism with fixed points; no physical claim is made.
 */
const TT_S = { A: [[0, -1], [1, -1]], cache: null };
const TT_PRESETS = {
  z2: ["Z₂", [[-1, 0], [0, -1]]], z3: ["Z₃", [[0, -1], [1, -1]]],
  z4: ["Z₄", [[0, -1], [1, 0]]], z6: ["Z₆", [[1, -1], [1, 0]]],
  arnold: ["Arnold cat map", [[2, 1], [1, 1]]], p229: ["p = 229", [[106, 855], [15, 121]]],
};
function ttParse(text) {
  const rows = String(text).replace(/[\[\]]/g, " ").trim().split(/[;\n]+/).filter(Boolean)
    .map((s) => s.trim().split(/[\s,]+/).filter(Boolean).map(Number));
  if (rows.length !== 2 || rows.some((r) => r.length !== 2 || r.some((x) => !Number.isSafeInteger(x))))
    return { error: "enter a 2×2 integer matrix, e.g. 0 -1; 1 -1" };
  return { A: rows };
}
function ttState() { return TT_S.cache || (TT_S.cache = ttRead(TT_S.A, 2000)); }
function ttCanvas(c, h) { const d = (typeof devicePixelRatio === "number" ? devicePixelRatio : 1), w = c.clientWidth || 520; c.width = w*d; c.height = h*d; const g = c.getContext("2d"); g.setTransform(d,0,0,d,0,0); g.clearRect(0,0,w,h); return [g,w,h]; }
function ttPlan(c, f) {
  const z = ttCanvas(c,300), g=z[0], w=z[1], h=z[2], L=32, T=18, s=Math.min(w-56,h-52);
  g.fillStyle="#f7fafb"; g.fillRect(L,T,s,s); g.strokeStyle="#8ba0ad"; g.strokeRect(L,T,s,s);
  g.strokeStyle="#d8e2e7"; for(let i=1;i<4;i++){g.beginPath();g.moveTo(L+i*s/4,T);g.lineTo(L+i*s/4,T+s);g.moveTo(L,T+i*s/4);g.lineTo(L+s,T+i*s/4);g.stroke();}
  if(f.points) for(const p of f.points){g.fillStyle="#b5530f";g.beginPath();g.arc(L+p[0]/f.denominator*s,T+(1-p[1]/f.denominator)*s,3.2,0,7);g.fill();}
  g.fillStyle="#5f7480";g.font="12px var(--mono)";g.fillText("x",L+s+8,T+s+2);g.fillText("y",L-14,T-6);
}
/* The torus in 3D: a shaded surface drawn on a canvas without libraries (the same approach as the
 * blueprint labs' lab3d), turned by dragging.  The square [0,1)² is wrapped as
 * (u, v) ↦ ((R + r cos 2πv) cos 2πu, (R + r cos 2πv) sin 2πu, r sin 2πv).  On it: the fixed points of A,
 * and, for a hyperbolic A, its stretching (solid) and shrinking (dashed) directions through (0, 0), which wind
 * densely; for a parabolic A, its closed shear line; for an elliptic A, the orbit of one sample point. */
const TT_VIEW = { yaw: -0.6, pitch: 0.75, zoom: 1, last: null, canvas: null };
function ttTorusPoint(u, v) {
  const R = 1, r = 0.42, a = 2 * Math.PI * u, b = 2 * Math.PI * v;
  return [(R + r * Math.cos(b)) * Math.cos(a), (R + r * Math.cos(b)) * Math.sin(a), r * Math.sin(b)];
}
function ttTorusExtras(C) {
  const A = C && C.A, out = { curves: [], orbit: [] };
  if (!A || C.error) return out;
  const a = A[0][0], b = A[0][1], c = A[1][0], d = A[1][1], t = a + d;
  const line = function(vec, span, dash, color) {
    const m = Math.max(Math.abs(vec[0]), Math.abs(vec[1])) || 1, e = [vec[0] / m, vec[1] / m], pts = [];
    for (let k = 0; k <= 1400; k++) { const s = -span + 2 * span * k / 1400; pts.push([s * e[0], s * e[1]]); }
    out.curves.push({ pts: pts, dash: dash, color: color });
  };
  const eig = function(lam) { const v1 = [b, lam - a], v2 = [lam - d, c]; return Math.hypot(v1[0], v1[1]) > 1e-12 ? v1 : v2; };
  if (Math.abs(t) > 2) {
    const s = Math.sqrt(t * t - 4), big = (t + Math.sign(t) * s) / 2, small = 1 / big;
    line(eig(big), 3.2, false, "#b5530f"); line(eig(small), 3.2, true, "#3d6f8c");
  } else if (Math.abs(t) === 2 && !(b === 0 && c === 0)) {
    line(eig(t / 2), 4, false, "#b5530f");
  } else if (C.order > 1 && C.order !== Infinity) {
    let x = [0.137, 0.291];
    for (let k = 0; k < C.order; k++) { out.orbit.push(x.slice()); x = [a * x[0] + b * x[1], c * x[0] + d * x[1]]; }
  }
  return out;
}
function ttTorus(c, f, C) {
  if (c) { TT_VIEW.canvas = c; TT_VIEW.last = { f: f, extras: ttTorusExtras(C) }; ttTorusMount(c); }
  c = TT_VIEW.canvas; if (!c || !TT_VIEW.last) return;
  f = TT_VIEW.last.f; const ex = TT_VIEW.last.extras;
  const z = ttCanvas(c, 300), g = z[0], w = z[1], h = z[2], sc = Math.min(w, h) * 0.3 * TT_VIEW.zoom;
  const cy = Math.cos(TT_VIEW.yaw), sy = Math.sin(TT_VIEW.yaw), cp = Math.cos(TT_VIEW.pitch), sp = Math.sin(TT_VIEW.pitch);
  const P = function(q) { const x1 = q[0] * cy - q[1] * sy, y1 = q[0] * sy + q[1] * cy, depth = y1 * cp - q[2] * sp, k = 1 / (1 + 0.12 * depth);
    return [w / 2 + x1 * k * sc, h / 2 - (q[2] * cp + y1 * sp) * k * sc, depth]; };
  const prims = [], NU = 48, NV = 22, frac = function(x) { return x - Math.floor(x); };
  for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
    const q = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]].map(function(p) { return ttTorusPoint(p[0] / NU, p[1] / NV); });
    const u = [0, 1, 2].map(function(m) { return q[1][m] - q[0][m]; }), v = [0, 1, 2].map(function(m) { return q[3][m] - q[0][m]; });
    const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    const nv = [n[0] * cy - n[1] * sy, n[0] * sy + n[1] * cy, n[2]], ny = nv[1] * cp - nv[2] * sp, nz = nv[2] * cp + nv[1] * sp, len = Math.hypot(n[0], n[1], n[2]) || 1;
    const light = 0.35 + 0.5 * Math.max(0, (-0.55 * ny + 0.8 * nz) / len);
    const pts = q.map(P);
    prims.push({ k: "quad", pts: pts, depth: (pts[0][2] + pts[1][2] + pts[2][2] + pts[3][2]) / 4, light: light });
  }
  ex.curves.forEach(function(cv) {
    const p = cv.pts.map(function(s) { return P(ttTorusPoint(frac(s[0]), frac(s[1]))); });
    for (let s = 0; s + 1 < p.length; s++) prims.push({ k: "seg", a: p[s], b: p[s + 1], depth: (p[s][2] + p[s + 1][2]) / 2 - 0.02, color: cv.color, dash: cv.dash });
  });
  ex.orbit.forEach(function(s) { const p = P(ttTorusPoint(frac(s[0]), frac(s[1]))); prims.push({ k: "orb", at: p, depth: p[2] - 0.04 }); });
  if (f && f.points) f.points.forEach(function(s) { const p = P(ttTorusPoint(s[0] / f.denominator, s[1] / f.denominator)); prims.push({ k: "fix", at: p, depth: p[2] - 0.05 }); });
  prims.sort(function(x, y) { return y.depth - x.depth; });
  prims.forEach(function(o) {
    if (o.k === "quad") {
      const L = o.light, col = "rgb(" + Math.round(60 + 150 * L) + "," + Math.round(95 + 135 * L) + "," + Math.round(115 + 130 * L) + ")";
      g.beginPath(); o.pts.forEach(function(p, i) { g[i ? "lineTo" : "moveTo"](p[0], p[1]); }); g.closePath();
      g.fillStyle = col; g.fill(); g.strokeStyle = "rgba(40,60,70,.18)"; g.lineWidth = 0.6; g.stroke();
    } else if (o.k === "seg") {
      if (Math.hypot(o.a[0] - o.b[0], o.a[1] - o.b[1]) > 40) return;
      g.strokeStyle = o.color; g.lineWidth = 1.8; g.setLineDash(o.dash ? [4, 3] : []);
      g.beginPath(); g.moveTo(o.a[0], o.a[1]); g.lineTo(o.b[0], o.b[1]); g.stroke(); g.setLineDash([]);
    } else if (o.k === "orb") {
      g.strokeStyle = "#3d6f8c"; g.lineWidth = 2; g.beginPath(); g.arc(o.at[0], o.at[1], 4.5, 0, 7); g.stroke();
    } else {
      g.fillStyle = "#b5530f"; g.strokeStyle = "#fff"; g.lineWidth = 1.5; g.beginPath(); g.arc(o.at[0], o.at[1], 5, 0, 7); g.fill(); g.stroke();
    }
  });
  g.fillStyle = "#5f7480"; g.font = "12px var(--mono)";
  g.fillText(ttL("3D torus; same fixed points · drag to turn", "toro en 3D; los mismos puntos fijos · arrastra para girar"), 12, 20);
  const legend = ex.curves.length === 2 ? ttL("solid: stretching direction · dashed: shrinking direction", "continua: dirección de estiramiento · discontinua: de encogimiento")
    : ex.curves.length === 1 ? ttL("line: the shear direction (a closed curve)", "línea: la dirección de la cizalla (una curva cerrada)")
    : ex.orbit.length ? ttL("blue rings: the orbit of one point under A", "anillos azules: la órbita de un punto bajo A") : "";
  if (legend) g.fillText(legend, 12, h - 10);
}
function ttTorusMount(c) {
  if (c.__ttMounted) return; c.__ttMounted = true;
  c.style.cursor = "grab"; c.style.touchAction = "none";
  let drag = null;
  c.addEventListener("pointerdown", function(e) { drag = [e.clientX, e.clientY]; c.setPointerCapture(e.pointerId); c.style.cursor = "grabbing"; });
  c.addEventListener("pointermove", function(e) {
    if (!drag) return;
    TT_VIEW.yaw += (e.clientX - drag[0]) * 0.01; TT_VIEW.pitch = Math.max(-1.5, Math.min(1.5, TT_VIEW.pitch + (e.clientY - drag[1]) * 0.01));
    drag = [e.clientX, e.clientY]; ttTorus();
  });
  const up = function() { drag = null; c.style.cursor = "grab"; };
  c.addEventListener("pointerup", up); c.addEventListener("pointercancel", up);
  c.addEventListener("wheel", function(e) { e.preventDefault(); TT_VIEW.zoom = Math.max(0.6, Math.min(2.2, TT_VIEW.zoom * (e.deltaY < 0 ? 1.08 : 1 / 1.08))); ttTorus(); }, { passive: false });
}
function ttDisc(c,C) {
  const z=ttCanvas(c,300),g=z[0],w=z[1],h=z[2],cx=w/2,cy=h/2,r=Math.min(w,h)*.38;
  g.strokeStyle="#6d8d9b";g.lineWidth=2;g.beginPath();g.arc(cx,cy,r,0,7);g.stroke();g.strokeStyle="#d8e2e7";g.lineWidth=1;g.beginPath();g.moveTo(cx-r,cy);g.lineTo(cx+r,cy);g.stroke();
  const P=function(k){return [cx+k[0]*r,cy-k[1]*r];},dot=function(k,rad,fill){const p=P(k);g.beginPath();g.arc(p[0],p[1],rad,0,7);if(fill){g.fillStyle="#b5530f";g.fill();}else{g.strokeStyle="#b5530f";g.lineWidth=2;g.stroke();}};
  const roots=ttBoundaryRoots(C.A);
  if(C.tau&&C.tau.tau){dot(ttKlein(C.tau.tau[0],C.tau.tau[1]),6,true);dot(ttKlein(C.tau.reduced[0],C.tau.reduced[1]),9,false);}
  else if(roots.length===2){const a=P(roots[0]),b=P(roots[1]);g.strokeStyle="#b5530f";g.lineWidth=3;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();dot(roots[0],4,true);dot(roots[1],4,true);}
  else if(roots.length===1)dot(roots[0],6,true);
  g.fillStyle="#5f7480";g.font="12px var(--mono)";g.fillText(ttL("Klein disc","disco de Klein"),12,20);
}
/* Upper half-plane → Klein disc in the UHG convention: the form [A, B, C] with root τ is the point
 * ((A − C)/(A + C), B/(A + C)).  Equivalently Cayley w = (τ − i)/(τ + i) (i ↦ centre), k = 2w/(1 + |w|²),
 * then the reflection x ↦ −x.  A real root x goes to ((1 − x²)/(1 + x²), −2x/(1 + x²)); ∞ to (−1, 0).
 * Geodesics are chords; the chord of a hyperbolic twist is the polar of its exterior form point. */
function ttKlein(x, y) {
  const den = x*x + (y+1)*(y+1), wr = (x*x + y*y - 1)/den, wi = -2*x/den, s = 2/(1 + wr*wr + wi*wi);
  return [-s*wr, s*wi];
}
/* Boundary fixed points of τ ↦ (aτ + b)/(cτ + d): real roots of cτ² + (d − a)τ − b = 0 (∞ when c = 0). */
function ttBoundaryRoots(A) {
  const a=A[0][0], b=A[0][1], c=A[1][0], d=A[1][1], t=a+d, D=t*t-4;
  if (D < 0 || (a===d && b===0 && c===0)) return [];
  if (c === 0) return b === 0 ? [] : [[-1, 0]].concat(a===d ? [] : [ttKlein(b/(d-a), 0)]);
  const s = Math.sqrt(D), x1 = (a-d-s)/(2*c), x2 = (a-d+s)/(2*c);
  return D === 0 ? [ttKlein(x1, 0)] : [ttKlein(x1, 0), ttKlein(x2, 0)];
}
/* A random matrix in SL2(Z): a base twist of each type, conjugated by a random P in SL2(Z).
 * Conjugation keeps the trace, so type, order and the Lefschetz count are the base's; τ and the
 * invariant chord move around the disc, and the fixed points move on the torus. */
const TT_RANDOM_BASES = [[[0,-1],[1,-1]],[[0,-1],[1,0]],[[1,-1],[1,0]],[[-1,0],[0,-1]],[[2,1],[1,1]],[[1,1],[0,1]],[[3,1],[2,1]],[[0,-1],[1,3]],[[1,2],[2,5]]];
function ttRandom(rnd) {
  rnd = rnd || Math.random;
  const ri = function(lo, hi){ return lo + Math.floor(rnd()*(hi-lo+1)); };
  const mul = function(X, Y){ return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]], [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]; };
  for (let tries = 0; tries < 500; tries++) {
    const B = TT_RANDOM_BASES[ri(0, TT_RANDOM_BASES.length-1)], a = ri(-3,3), c = ri(-3,3);
    let x0 = Math.abs(a), y0 = Math.abs(c), u = [1,0], v = [0,1];
    while (y0) { const q = Math.floor(x0/y0); [x0, y0] = [y0, x0 - q*y0]; [u, v] = [v, [u[0]-q*v[0], u[1]-q*v[1]]]; }
    if (x0 !== 1) continue;
    let d = u[0]*Math.sign(a || 1), bb = -u[1]*Math.sign(c || 1);
    if (a === 0) { d = 0; bb = -Math.sign(c); } else if (c === 0) { d = 1/a; bb = 0; }
    const k = ri(-2,2); bb += k*a; d += k*c;
    if (a*d - bb*c !== 1) continue;
    const M = mul(mul([[a,bb],[c,d]], B), [[d,-bb],[-c,a]]);
    if (M.flat().every(function(e){ return Math.abs(e) <= 60; })) return M;
  }
  return TT_RANDOM_BASES[0].map(function(r){ return r.slice(); });
}
/* Language of the cards: the same switch as the help (GUIDE_LANGUAGE); English when it is absent. */
function ttL(en, es) { return (typeof GUIDE_LANGUAGE !== "undefined" && GUIDE_LANGUAGE === "es") ? es : en; }
const TT_BTN = 'style="border:1px solid #c9a27f;border-radius:14px;padding:4px 12px;background:#fff;color:#7a3a0b;cursor:pointer"';
const TT_TYPE_ES = { elliptic: "elíptica", hyperbolic: "hiperbólica", parabolic: "parabólica", identity: "identidad" };

/* Plain-language reading of each result, computed for the matrix on screen (not a fixed caption). */
function ttExplain(c) {
  const L = ttL;
  const box = function(t){ return '<div class="note" style="margin-top:10px;padding:8px 11px;border-left:3px solid #c9a27f;background:#fffaf3"><b>' + L("What this means.", "Qué significa.") + '</b> ' + t + '</div>'; };
  const t = c.trace, n = c.order, f = c.fixed, N = Math.abs(2 - t), out = {};
  const sup = n === 2 ? "²" : n === 3 ? "³" : n === 4 ? "⁴" : "⁶";
  const shape = n === 4 ? L("the square torus (τ = i), whose lattice has a quarter-turn symmetry", "el toro cuadrado (τ = i), cuya red tiene simetría de cuarto de vuelta")
    : (n === 3 || n === 6) ? L("the hexagonal torus (τ = ρ), whose lattice has a sixth-turn symmetry", "el toro hexagonal (τ = ρ), cuya red tiene simetría de sexto de vuelta")
    : L("every torus", "todo toro");
  if (c.type === "identity") {
    out.what = box(L("A = I moves nothing: every point of every torus is fixed, so there is nothing to fold and nothing to read.",
      "A = I no mueve nada: todo punto de todo toro queda fijo, así que no hay nada que plegar ni que leer."));
    out.disc = box(L("The identity fixes every point of the disc; there is no distinguished point or chord.",
      "La identidad fija todos los puntos del disco; no hay ningún punto ni cuerda destacados."));
    out.fixed = box(L("Every point of the torus is fixed (A − I = 0), so the fixed set is the whole torus, not a finite list.",
      "Todo punto del toro queda fijo (A − I = 0): el conjunto fijo es el toro entero, no una lista finita."));
    return out;
  }
  if (c.type === "elliptic") {
    out.what = box(L("A has finite order: applying it " + n + " times gives back the identity (A" + sup + " = I). ",
        "A tiene orden finito: aplicarla " + n + " veces devuelve la identidad (A" + sup + " = I). ")
      + (n === 2
        ? L("It is the half-turn x ↦ −x, which every lattice has, so T²/Z₂ exists for every torus: the torus folds into a “pillowcase” with four corners.",
            "Es el medio giro x ↦ −x, que tiene toda red, así que T²/Z₂ existe para todo toro: el toro se pliega en una «funda de almohada» con cuatro esquinas.")
        : L("Turning the lattice by A maps it to itself only for " + shape + ". For that shape, folding the torus by A gives the orbifold T²/Z" + n + ", a sphere with cone points." + (n === 3 ? " Its three cone points (order 3) are the fixed points listed below." : n === 4 ? " The two fixed points below are cone points of order 4; the points fixed only by A² give one more cone point, of order 2." : " The fixed point below is the cone point of order 6; the points fixed only by A² or A³ give cone points of orders 3 and 2."),
            "Girar la red con A la lleva en sí misma solo para " + shape + ". Para esa forma, plegar el toro con A da el orbifold T²/Z" + n + ", una esfera con puntos cónicos." + (n === 3 ? " Sus tres puntos cónicos (de orden 3) son los puntos fijos de abajo." : n === 4 ? " Los dos puntos fijos de abajo son puntos cónicos de orden 4; los puntos fijados solo por A² dan otro punto cónico, de orden 2." : " El punto fijo de abajo es el punto cónico de orden 6; los puntos fijados solo por A² o por A³ dan puntos cónicos de órdenes 3 y 2."))));
    out.disc = n === 2
      ? box(L("−I fixes every torus shape, so no single point of the disc is singled out.",
          "−I fija todas las formas de toro, así que ningún punto del disco queda destacado."))
      : box(L("Each point of the disc is one shape of torus. A moves shapes around, and the filled dot is the only shape it leaves unchanged: the torus on which A is a symmetry. The ring is that same shape written in the standard window of shapes (" + (n === 4 ? "i" : "ρ") + "); dot and ring differ only by a change of basis of the lattice.",
          "Cada punto del disco es una forma de toro. A mueve las formas, y el punto relleno es la única que deja igual: el toro del que A es una simetría. El anillo es esa misma forma escrita en la ventana estándar de formas (" + (n === 4 ? "i" : "ρ") + "); punto y anillo solo difieren en un cambio de base de la red."));
  } else if (c.type === "hyperbolic") {
    const lam = (Math.abs(t) + Math.sqrt(t * t - 4)) / 2, len = 2 * Math.log(lam);
    out.what = box(L("|trace| = " + Math.abs(t) + " > 2, so A stretches one direction of the plane by λ = " + lam.toFixed(4) + " and shrinks the other by 1/λ = " + (1 / lam).toFixed(4) + ". Repeating it smears every region of the torus across the whole torus (a cat map). No torus shape is a symmetry of it, so there is no orbifold; gluing the two ends of T² × [0,1] by A gives a 3-manifold instead.",
      "|traza| = " + Math.abs(t) + " > 2, así que A estira una dirección del plano por λ = " + lam.toFixed(4) + " y encoge la otra por 1/λ = " + (1 / lam).toFixed(4) + ". Al repetirla, cada región del toro acaba repartida por todo el toro (una aplicación del gato). Ninguna forma de toro es simétrica para ella, así que no hay orbifold; pegando los dos extremos de T² × [0,1] con A se obtiene en cambio una variedad de dimensión 3."));
    out.disc = box(L("A fixes no torus shape, so no point inside the disc stays put. Instead A slides the disc along the drawn chord, its axis, by a hyperbolic distance 2·ln λ = " + len.toFixed(4) + ". The two ends of the chord are the stretching and shrinking directions of A. The chord is the polar line of the invariant form Q.",
      "A no fija ninguna forma de toro, así que ningún punto interior del disco se queda quieto. En cambio, A desliza el disco a lo largo de la cuerda dibujada, su eje, una distancia hiperbólica 2·ln λ = " + len.toFixed(4) + ". Los dos extremos de la cuerda son las direcciones de estiramiento y de encogimiento de A. La cuerda es la recta polar de la forma invariante Q."));
    if (c.form && c.form.disc === 229 && Math.abs(t) === 227) out.what += box(L("Windmill reading (p = 229): t = 227 and u = 15 solve t² − 229u² = 4, so A is the automorph of the form Q = [" + c.form.Q.join(", ") + "] of discriminant 229. There are 3 classes of such forms, and Zagier’s windmill on x² + 4yz = 229 has 3 orbits (of 15, 7 and 7 triples), one per class; the published windmill note proves that the windmill orbits are exactly the classes of forms.",
      "Lectura del molino (p = 229): t = 227 y u = 15 resuelven t² − 229u² = 4, así que A es el automorfo de la forma Q = [" + c.form.Q.join(", ") + "] de discriminante 229. Hay 3 clases de esas formas, y el molino de Zagier sobre x² + 4yz = 229 tiene 3 órbitas (de 15, 7 y 7 ternas), una por clase; la nota del molino publicada prueba que las órbitas del molino son exactamente las clases de formas."));
  } else {
    out.what = box(L("trace = " + t + ": A is a shear" + (t === -2 ? " composed with the half-turn" : "") + ". It slides lines parallel to one fixed direction and never returns to the identity, but it does not stretch anything either: it sits on the boundary between the two cases above.",
      "traza = " + t + ": A es una cizalla" + (t === -2 ? " compuesta con el medio giro" : "") + ". Desliza las rectas paralelas a una dirección fija y nunca vuelve a la identidad, pero tampoco estira nada: está en la frontera entre los dos casos anteriores."));
    out.disc = box(L("A fixes no shape inside the disc and exactly one point on its edge (the dot): the slope of the direction it shears along.",
      "A no fija ninguna forma dentro del disco y fija exactamente un punto del borde (el punto dibujado): la pendiente de la dirección de la cizalla."));
  }
  if (f.degenerate) out.fixed = box(L("Here A − I is singular, so A fixes a whole circle of the torus (every point along the shear direction), not a finite set.",
    "Aquí A − I es singular, así que A fija una circunferencia entera del toro (los puntos a lo largo de la dirección de la cizalla), no un conjunto finito."));
  else {
    const d1 = c.smith.d1, d2 = c.smith.d2;
    out.fixed = box(L("A point x of the torus is fixed when A x equals x up to whole numbers, i.e. (A − I) x ∈ Z². The number of solutions is |det(A − I)| = |2 − tr A| = " + N + " (the Lefschetz count), and the explicit list above has exactly that many points. ",
        "Un punto x del toro es fijo cuando A x coincide con x salvo números enteros, es decir, (A − I) x ∈ Z². El número de soluciones es |det(A − I)| = |2 − tr A| = " + N + " (el recuento de Lefschetz), y la lista explícita tiene exactamente esos puntos. ")
      + (d1 === 1 && d2 === 1 ? L("Here that is the single point (0, 0).", "Aquí es el único punto (0, 0).")
        : L("They form the group Z/" + d1 + " × Z/" + d2 + " (Smith type): all their coordinates are multiples of 1/" + d2 + ".",
            "Forman el grupo Z/" + d1 + " × Z/" + d2 + " (tipo de Smith): todas sus coordenadas son múltiplos de 1/" + d2 + "."))
      + (c.type === "elliptic" && n > 1 ? L(" On the orbifold they are cone points (corners of the folded surface)" + (n === 4 || n === 6 ? ", but not the only ones: see “What it is”." : "."), " En el orbifold son puntos cónicos (esquinas de la superficie plegada)" + (n === 4 || n === 6 ? ", pero no los únicos: véase «Qué es»." : "."))
        : c.type === "hyperbolic" ? L(" For the cat map they are the points that return to themselves after one step.", " Para la aplicación del gato son los puntos que vuelven a sí mismos tras un paso.") : ""));
  }
  return out;
}
function ttExplainInto(c, $) {
  const e = ttExplain(c);
  $("ttWhat").insertAdjacentHTML("beforeend", e.what);
  $("ttDiscNote").insertAdjacentHTML("beforeend", e.disc);
  $("ttFixed").insertAdjacentHTML("beforeend", e.fixed || "");
}
/* Static labels, rewritten on every render so the language switch reaches them. */
function ttLabels($) {
  const L = ttL, set = function(id, html){ const n = $(id); if (n) n.innerHTML = html; };
  set("ttLead", L("Read one matrix in SL₂(ℤ) three ways: as a possible orbifold twist, as fixed data on the torus, and as a point or geodesic in the Klein disc.",
    "Lee una matriz de SL₂(ℤ) de tres maneras: como posible torsión de orbifold, como datos fijos del toro y como punto o geodésica en el disco de Klein.")
    + ' <span class="chip thm">' + L("exact integer input", "entrada entera exacta") + "</span>");
  set("ttGo", L("read matrix", "leer matriz"));
  set("ttRnd", L("random", "aleatoria"));
  const r = $("ttRnd"); if (r) r.title = L("a random twist of each type, conjugated by a random P in SL2(Z)", "una torsión aleatoria de cada tipo, conjugada por una P aleatoria de SL2(Z)");
  const ab = document.querySelector('[data-tt="arnold"]'); if (ab) ab.textContent = L("Arnold cat map", "gato de Arnold");
  set("ttH1", L("What it is", "Qué es"));
  set("ttH2", L("The disc", "El disco"));
  set("ttH3", L("Fixed points on the torus", "Puntos fijos del toro"));
  set("ttCredit", L("Lefschetz, Smith, elliptic points of SL(2,Z), Latimer–MacDuffee: classical. The windmill reading (p = 229) is from the windmill note, <a href=\"https://doi.org/10.5281/zenodo.24993578\" target=\"_blank\" rel=\"noopener\">doi:10.5281/zenodo.24993578</a>.",
    "Lefschetz, Smith, puntos elípticos de SL(2,Z), Latimer–MacDuffee: clásicos. La lectura del molino (p = 229) procede de la nota del molino, <a href=\"https://doi.org/10.5281/zenodo.24993578\" target=\"_blank\" rel=\"noopener\">doi:10.5281/zenodo.24993578</a>."));
}
const TORUS_TWIST_SECTION = {
  id: "torus-twist", label:"Torus twist", paper:"SL2(Z) on the torus", ready:true,
  modules: [{ id:"torus_twist_visual", provides:[], requires:[], compute(){ return {}; } }],
  html:'<p class="lead" id="ttLead" style="margin:0 0 10px">Read one matrix in SL₂(ℤ) three ways: as a possible orbifold twist, as fixed data on the torus, and as a point or geodesic in the Klein disc. <span class="chip thm">exact integer input</span></p><div class="card" id="ttBar" style="position:sticky;top:0;z-index:20;margin-bottom:12px;padding:10px 14px;box-shadow:0 4px 12px rgba(60,40,20,.12)"><div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"><span id="ttPresets" style="display:flex;gap:6px;flex-wrap:wrap"></span><input id="ttMx" spellcheck="false" value="0 -1; 1 -1" style="flex:1 1 150px;min-width:130px;font-family:var(--mono);font-size:13px;padding:5px 8px;border:1px solid var(--line,#dde3ea);border-radius:6px"><button class="ghost" id="ttGo" ' + TT_BTN + '>read matrix</button><button class="ghost" id="ttRnd" ' + TT_BTN + ' title="a random twist of each type, conjugated by a random P in SL2(Z)">random</button></div><div class="note" id="ttNote" style="margin-top:6px">—</div></div><div class="card" style="margin-bottom:18px;padding:10px 14px"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px"><canvas id="ttDisc" height="300" style="width:100%;display:block" aria-label="Klein disc with tau or invariant chord"></canvas><canvas id="ttPlan" height="300" style="width:100%;display:block" aria-label="Unit square torus with fixed points"></canvas><canvas id="ttTorus" height="300" style="width:100%;display:block" aria-label="3D torus with fixed points; drag to turn"></canvas></div></div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))"><div class="card"><h2 id="ttH1">What it is</h2><div id="ttWhat">—</div></div><div class="card"><h2 id="ttH2">The disc</h2><div class="note" id="ttDiscNote">—</div></div><div class="card"><h2 id="ttH3">Fixed points on the torus</h2><div id="ttFixed" class="note">—</div></div></div><div class="note" id="ttCredit" style="margin-top:18px">Lefschetz, Smith, elliptic points of SL(2,Z), Latimer–MacDuffee: classical. The windmill reading (p = 229) is from the windmill note (doi:10.5281/zenodo.24993578).</div>',
  init(ctx){const $=function(id){return document.getElementById(id);};$("ttPresets").innerHTML=Object.entries(TT_PRESETS).map(function(e){return '<button class="ghost" '+TT_BTN+' data-tt="'+e[0]+'">'+e[1][0]+'</button>';}).join("");$("ttPresets").querySelectorAll("button").forEach(function(b){b.onclick=function(){TT_S.A=TT_PRESETS[b.dataset.tt][1].map(function(r){return r.slice();});TT_S.cache=null;$("ttMx").value=TT_S.A.map(function(r){return r.join(" ");}).join("; ");$("ttNote").textContent="";ctx.refresh();};});$("ttRnd").onclick=function(){TT_S.A=ttRandom();TT_S.cache=null;$("ttMx").value=TT_S.A.map(function(r){return r.join(" ");}).join("; ");$("ttNote").textContent=ttL("random: a base twist conjugated by a random P; the trace is kept","aleatoria: una torsión base conjugada por una P aleatoria; la traza se conserva");ctx.refresh();};$("ttGo").onclick=function(){const p=ttParse($("ttMx").value),n=$("ttNote");if(p.error){n.innerHTML="<b style=\"color:#b3262b\">"+p.error+"</b>";return;}TT_S.A=p.A;TT_S.cache=null;n.textContent="";ctx.refresh();};},
  render(){const L=ttL,c=ttState(),$=function(id){return document.getElementById(id);};if(!$("ttWhat"))return;ttLabels($);if(c.error){$("ttWhat").innerHTML='<div class="verdict breaks"><b>'+L("rejected","rechazada")+'</b><span>'+c.error+"</span></div>";return;}
    const orb=c.order!==Infinity,es=L(false,true);
    const tauEn=c.tau&&(c.tau.which||c.tau.every?(c.tau.which||"every τ"):"no interior τ");
    const tau=es?String(tauEn).replace("square torus","toro cuadrado").replace("hexagonal torus","toro hexagonal").replace("every τ","todo τ").replace("no interior τ","ningún τ interior"):tauEn,f=c.fixed;
    const typ=es?TT_TYPE_ES[c.type]:c.type;
    $("ttWhat").innerHTML="<p><b>"+typ+"</b> · "+L("order","orden")+" "+(c.order===Infinity?"∞":c.order)+" · "+L("trace","traza")+" "+c.trace+"</p>"
      +(orb?L("<p>T²/Z<sub>"+c.order+"</sub> exists only for the torus at <b>"+tau+"</b>.</p>","<p>T²/Z<sub>"+c.order+"</sub> existe solo para el toro en <b>"+tau+"</b>.</p>")
        :(c.type==="parabolic"?L("<p><b>not an orbifold:</b> A has infinite order, so it generates no finite group to fold by; it is a shear (a Dehn twist of the torus), not a cat map.</p>","<p><b>no es un orbifold:</b> A tiene orden infinito, así que no genera un grupo finito con el que plegar; es una cizalla (un giro de Dehn del toro), no una aplicación del gato.</p>"):L("<p><b>not an orbifold:</b> the quotient is a 3-manifold (mapping torus); this is a cat map.</p>","<p><b>no es un orbifold:</b> el cociente es una variedad de dimensión 3 (toro de aplicación); es una aplicación del gato.</p>")))
      +"<p class=\"note\">A = ("+c.A[0].join(", ")+"; "+c.A[1].join(", ")+") · det A = 1</p>";
    $("ttFixed").innerHTML=f.degenerate?L("<b>degenerate fixed locus:</b> A − I is singular, so a whole subtorus is fixed.","<b>lugar fijo degenerado:</b> A − I es singular, así que queda fijo un subtoro entero.")
      :"<b>"+(orb?L("branes","branas"):c.type==="parabolic"?L("fixed points of the shear","puntos fijos de la cizalla"):L("fixed points of the cat map","puntos fijos de la aplicación del gato"))+":</b> "
        +L("Smith type ("+c.smith.d1+", "+c.smith.d2+"); count = |2 − tr A| (Lefschetz) = "+c.smith.count+"; listed by explicit enumeration, the two agree.",
           "tipo de Smith ("+c.smith.d1+", "+c.smith.d2+"); recuento = |2 − tr A| (Lefschetz) = "+c.smith.count+"; listados por enumeración explícita, los dos coinciden.")
        +(f.capped?L(" The list is capped at 2,000; exact count is "+f.count+"."," La lista se corta en 2.000; el recuento exacto es "+f.count+"."):L(" Listed: "," Listados: ")+f.points.length+".");
    ttPlan($("ttPlan"),f);ttTorus($("ttTorus"),f,c);ttDisc($("ttDisc"),c);
    $("ttDiscNote").innerHTML=c.form&&c.form.Q?(orb?L("filled dot: the τ fixed by A; ring: its reduction <b>"+tau+"</b>. Klein model (UHG convention): τ ↦ w = (τ − i)/(τ + i) ↦ 2w/(1 + |w|²), then x ↦ −x; the form [A, B, C] lands at ((A − C)/(A + C), B/(A + C)).","punto relleno: el τ fijado por A; anillo: su reducción <b>"+tau+"</b>. Modelo de Klein (convenio UHG): τ ↦ w = (τ − i)/(τ + i) ↦ 2w/(1 + |w|²), y luego x ↦ −x; la forma [A, B, C] cae en ((A − C)/(A + C), B/(A + C)).")
      :L("invariant form <b>Q = "+c.form.Q.join(", ")+"</b>, discriminant "+c.form.disc+"; chord endpoints are the boundary fixed points.","forma invariante <b>Q = "+c.form.Q.join(", ")+"</b>, discriminante "+c.form.disc+"; los extremos de la cuerda son los puntos fijos del borde."))
      :L("A = ±I preserves every form; no distinguished chord.","A = ±I conserva todas las formas; no hay cuerda destacada.");
    ttExplainInto(c,$);},
};
