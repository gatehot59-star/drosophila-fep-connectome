#!/usr/bin/env python3
"""humo_tareas.py - BRAIN, 2026-11-29. Control 1 de SELLO-EJE2-TEMPORAL.md: el objetivo de cada tarea es EXACTAMENTE la relacion
de la tabla, la mascara empieza donde dice y el predictor trivial coincide con su valor teorico a 3 %."""
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tareas_temporales as T  # noqa: E402

ESP = {"Rec4": ("rec", 4, None, 1 / 3.0), "Rec10": ("rec", 10, None, 1 / 3.0),
       "Xor14": ("xor", 1, 4, 1.0), "Xor28": ("xor", 2, 8, 1.0)}


def main():
    torch.manual_seed(0)
    mal = []
    for nombre, (tipo, d1, d2, base) in ESP.items():
        spec = T.TAREAS_TEMPORALES[nombre]
        obs, tgt, mask = spec["gen"](4096, dev="cpu")
        L = T.L_SEQ
        ok_forma = tuple(obs.shape) == (L, 4096, 2) and tuple(tgt.shape) == (L, 4096, 1) and tuple(mask.shape) == (L, 4096)
        u = obs[:, :, 0]
        t0 = d1 if tipo == "rec" else max(d1, d2)
        ok_mask = bool((mask[:t0] == 0).all()) and bool((mask[t0:] == 1).all())
        if tipo == "rec":
            ok_rel = all(bool(torch.equal(tgt[t, :, 0], u[t - d1])) for t in range(t0, L))
            ok_dom = bool((u.abs() <= 1).all())
        else:
            ok_rel = all(bool(torch.equal(tgt[t, :, 0], u[t - d1] * u[t - d2])) for t in range(t0, L))
            ok_dom = bool(((u == 1) | (u == -1)).all())
        ok_marca = all(abs(float(obs[t, 0, 1]) - t / L) < 1e-7 for t in range(L))
        triv = float((mask * tgt[:, :, 0] ** 2).sum() / mask.sum())
        ok_triv = abs(triv - base) / base <= 0.03
        ok = ok_forma and ok_mask and ok_rel and ok_dom and ok_marca and ok_triv and spec["ind"] == 2
        print("%s forma=%s mascara=%s relacion=%s dominio=%s marca=%s trivial=%.4f(esperado %.4f) %s" % (
            nombre, ok_forma, ok_mask, ok_rel, ok_dom, ok_marca, triv, base, "PASS" if ok else "FALLA"))
        if not ok:
            mal.append(nombre)
    print("HUMO_TAREAS " + ("PASS" if not mal else "FALLA " + str(mal)))
    return 0 if not mal else 1


if __name__ == "__main__":
    sys.exit(main())
