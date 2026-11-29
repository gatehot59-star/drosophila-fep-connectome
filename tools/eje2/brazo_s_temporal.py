#!/usr/bin/env python3
"""brazo_s_temporal.py - BRAIN, 2026-11-29. Corre una celda (tarea x brazo) del banco recurrente con las tareas temporales
agregadas a TAREAS. No toca ni una linea de tools/brazo_s/brazo_s_recurrente.py: lo importa, le suma las cuatro tareas y
llama a su main(). Uso identico: --tarea Rec4 --brazo RW --motivo M --semillas 20 --out celda.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brazo_s"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brazo_s_recurrente as K  # noqa: E402
import tareas_temporales as T  # noqa: E402

K.TAREAS.update(T.TAREAS_TEMPORALES)

if __name__ == "__main__":
    sys.exit(K.main())
