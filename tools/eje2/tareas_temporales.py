#!/usr/bin/env python3
"""tareas_temporales.py - BRAIN, 2026-11-29. Las cuatro tareas de SELLO-EJE2-TEMPORAL.md, con la misma interfaz que las del
banco recurrente: gen(B, dev) devuelve (obs, tgt, mask) con obs de forma (L, B, 2), tgt (L, B, 1) y mask (L, B).
Canal 0 de obs = la entrada u_t; canal 1 = la marca t / L. L = 40."""
import torch

L_SEQ = 40


def _vacios(B, dev):
    obs = torch.zeros(L_SEQ, B, 2, device=dev)
    tgt = torch.zeros(L_SEQ, B, 1, device=dev)
    mask = torch.zeros(L_SEQ, B, device=dev)
    for t in range(L_SEQ):
        obs[t, :, 1] = t / L_SEQ
    return obs, tgt, mask


def _rec(B, d, dev):
    """Recuerdo con retardo d: y_t = u_(t-d), u uniforme en [-1, 1], mascara desde t = d."""
    u = torch.rand(L_SEQ, B, device=dev) * 2 - 1
    obs, tgt, mask = _vacios(B, dev)
    obs[:, :, 0] = u
    for t in range(d, L_SEQ):
        tgt[t, :, 0] = u[t - d]
        mask[t] = 1.0
    return obs, tgt, mask


def _xor(B, d1, d2, dev):
    """XOR retardado en forma +-1: y_t = u_(t-d1) * u_(t-d2), u equiprobable en {-1, +1}, mascara desde t = max(d1, d2)."""
    u = torch.sign(torch.randn(L_SEQ, B, device=dev))
    u[u == 0] = 1.0
    obs, tgt, mask = _vacios(B, dev)
    obs[:, :, 0] = u
    for t in range(max(d1, d2), L_SEQ):
        tgt[t, :, 0] = u[t - d1] * u[t - d2]
        mask[t] = 1.0
    return obs, tgt, mask


def gen_rec4(B, dev="cpu"):
    return _rec(B, 4, dev)


def gen_rec10(B, dev="cpu"):
    return _rec(B, 10, dev)


def gen_xor14(B, dev="cpu"):
    return _xor(B, 1, 4, dev)


def gen_xor28(B, dev="cpu"):
    return _xor(B, 2, 8, dev)


TAREAS_TEMPORALES = {
    "Rec4": {"gen": gen_rec4, "ind": 2, "steps": 2000, "desc": "u_(t-4), uniforme en [-1,1]"},
    "Rec10": {"gen": gen_rec10, "ind": 2, "steps": 2000, "desc": "u_(t-10), uniforme en [-1,1]"},
    "Xor14": {"gen": gen_xor14, "ind": 2, "steps": 2000, "desc": "u_(t-1)*u_(t-4), bits +-1"},
    "Xor28": {"gen": gen_xor28, "ind": 2, "steps": 2000, "desc": "u_(t-2)*u_(t-8), bits +-1"},
}
