# Torus twist: SL₂(ℤ) leído en tres geometrías

## Qué hace la sección

`Torus twist` acepta una matriz entera 2×2 y exige `det A = 1`. La misma entrada se
lee en tres paneles coordinados:

1. **Qué es:** orden, traza y tipo. Las matrices elípticas de orden finito se
   muestran como los orbifolds posibles `T²/Z_N`, con el módulo elíptico permitido.
   Una matriz hiperbólica no se llama orbifold: aquí se presenta como un
   automorfismo hiperbólico del toro, o *cat map*, cuyo cociente es un mapping torus.
2. **Puntos fijos o branas:** el cuadrado fundamental y una representación 3D del
   toro muestran los mismos puntos. El tipo de Smith de `A − I` enumera el grupo de
   puntos fijos; el recuento se contrasta con `|2 − tr A|`, la cuenta de Lefschetz.
3. **Disco de Klein:** el caso elíptico marca el punto `τ`; el hiperbólico dibuja la
   cuerda asociada a la forma cuadrática invariante y sus dos puntos fijos del borde.

Los presets son `Z₂`, `Z₃`, `Z₄`, `Z₆`, la matriz de Arnold `[[2,1],[1,1]]` y la
matriz de `p = 229`. La lista de puntos se limita a 2.000 elementos visibles,
pero conserva el recuento exacto del kernel.

## Qué es clásico y qué aporta el laboratorio

Son hechos clásicos la acción de `SL₂(ℤ)` sobre el módulo de toros, los puntos
elípticos del dominio modular, la forma normal de Smith, el teorema del punto fijo
de Lefschetz y los automorfismos hiperbólicos del toro. La sección no presenta
ninguno de ellos como resultado nuevo. La composición visual de los tres paneles,
la enumeración explícita para las matrices admitidas y el enlace interpretativo con
la nota del molino (doi:10.5281/zenodo.24993578) son trabajo de este laboratorio.

La palabra *cat map* tiene aquí únicamente significado matemático-dinámico: no se
atribuye a la matriz ningún modelo físico, observable ni interpretación
fenomenológica. El dibujo del disco es una proyección visual; las afirmaciones
aritméticas proceden de `src/kernel/torus_twist.mjs`.

## Reproducir

```text
node _test_torus_twist_section.mjs
python build/build_app.py
node build/drive.mjs
node build/shoot.mjs --only torus-twist --width 1440 --out shots/torus_twist
```

La sección se abre localmente con `app/index.html#s=torus-twist`. La captura de
referencia es `shots/torus_twist/torus-twist.png`.

## Fuentes

- `src/kernel/torus_twist.mjs` — clasificación y enumeración enteras.
- `src/sections/torus_twist_section.js` — representación visual y controles.
- `research/zagier-molino/` — contexto del molino; no convierte la visualización en
  una afirmación física.
- Smith normal form, Lefschetz fixed-point theorem y la acción modular de
  `SL₂(ℤ)` — resultados clásicos, usados con el alcance indicado arriba.
