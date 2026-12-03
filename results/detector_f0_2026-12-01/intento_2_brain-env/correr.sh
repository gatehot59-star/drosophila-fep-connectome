#!/bin/bash
# intento 2 de la fase 0 sellada (SELLO 72b92fa), en brain-env, mismo banco por md5
set -uo pipefail
cd ~/detector_f0_i2
O=out
R=https://raw.githubusercontent.com/gatehot59-star/drosophila-fep-connectome
B=7ffdf26c50ac31a47666016e2efb2d5003d1810d
exec > $O/correr.log 2>&1
echo "inicio $(date -u +%FT%TZ)"
mkdir -p t
for f in banco.py verificar.py arnes.c MD5-CWRU.txt; do curl -fsSL "$R/$B/tools/detector_f0/$f" -o t/$f || { echo FALLO_BAJAR $f; exit 3; }; done
curl -fsSL "$R/72b92fa4651c92187652ddb9f20b13db64688c26/docs/agents/respuestas/evidencia/2026-12-01-01/SELLO-DETECTOR-F0.md" -o t/SELLO-DETECTOR-F0.md
curl -fsSL "$R/titan/dbc3-serious-kaggle-staging/tools/dbc3_motor_reconstructed.h" -o t/dbc3_motor_reconstructed.h
(cd t && md5sum banco.py verificar.py arnes.c dbc3_motor_reconstructed.h MD5-CWRU.txt SELLO-DETECTOR-F0.md) | tee $O/md5_instrumentos.txt
printf '%s\n' 'e0ff6e51475b5f0271487f33a898ca4a  banco.py' '24ac30978bca4a0d3e830fe5f61c6dc6  verificar.py' '127688a64bc6df5f5d6640c79b101374  arnes.c' '6199c45246ad48e2ff4261654f705069  dbc3_motor_reconstructed.h' '60844d9a69df7db2c52be3f3bf7697c5  MD5-CWRU.txt' 'c5fd1fd2c53b1e05a7ec238d99533c4b  SELLO-DETECTOR-F0.md' > sellados.md5
(cd t && md5sum -c ../sellados.md5) | tee $O/md5_contra_sello.log || { echo REFUSE_INSTRUMENTO; exit 4; }
python3 -m venv venv && venv/bin/python -m pip install --quiet numpy==2.4.6 scipy==1.18.0 scikit-learn==1.9.0 || { echo FALLO_PIP; exit 5; }
{ uname -a; echo nproc $(nproc); venv/bin/python -c 'import sys,numpy,scipy,sklearn;print("python",sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__,"sklearn",sklearn.__version__)'; gcc --version | head -1; } | tee $O/entorno.txt
for f in $(awk '{print $2}' t/MD5-CWRU.txt); do [ -s datos/$f ] || curl -fsSL --retry 5 --retry-delay 10 -o datos/$f "https://engineering.case.edu/sites/default/files/$f" || { echo FALLO_DATO $f; exit 6; }; done
(cd datos && md5sum -c ../t/MD5-CWRU.txt) | tee $O/md5_datos.log || { echo FALLO_C1; exit 7; }
gcc -std=c99 -O2 -Wall -Wextra -Werror -ffp-contract=off -o arnes t/arnes.c -lm 2>&1 | tee $O/compilar.log; echo "exit=${PIPESTATUS[0]}" >> $O/compilar.log
t0=$(date +%s); venv/bin/python -W ignore t/banco.py --prueba --motor ./arnes 2>&1 | tee $O/autoprueba.log; echo "autoprueba_exit=${PIPESTATUS[0]} seg=$(( $(date +%s)-t0 ))" | tee -a $O/autoprueba.log
t0=$(date +%s); venv/bin/python -W ignore t/banco.py --datos datos --motor ./arnes --md5 t/MD5-CWRU.txt --cabecera t/dbc3_motor_reconstructed.h --out $O/resultados.json 2>&1 | tee $O/banco.log; echo "banco_exit=${PIPESTATUS[0]} segundos_de_pared=$(( $(date +%s)-t0 ))" | tee -a $O/banco.log
venv/bin/python t/verificar.py $O/resultados.json > $O/verificar.log 2>&1; echo "verificar_exit=$?" >> $O/verificar.log
echo "FIN $(date -u +%FT%TZ)"
