#!/bin/bash
# Un solo comando para todo lo mecánico de un episodio. Se reanuda solo: si se corta, se corre igual otra vez.
#   herramientas/producir.sh ep04            plan → audio → render → armado → QA automático
#   herramientas/producir.sh ep04 plan       solo plan y línea de tiempo (rápido: valida nombres de tomas y montos)
# Correlo en segundo plano. Imprime pocas líneas; el detalle queda en out/<ep>/producir.log
cd "$(dirname "$0")/.." || exit 1
EP=$1; HASTA=${2:-todo}; [ -n "$EP" ] || { echo "uso: producir.sh epNN [plan]"; exit 1; }
mkdir -p out/$EP out/qa; LOG=out/$EP/producir.log; echo "=== $(date) $*" >> $LOG
fallo() { echo "FALLÓ: $1"; tail -8 $LOG | cut -c1-300; exit 1; }
bash herramientas/preparar.sh || exit 1
for g in guiones/gen/${EP}_plan_*.py; do [ -f "$g" ] && { python3 $g >> $LOG 2>&1 || fallo "$g"; }; done
[ $HASTA = plan ] && { python3 episodio.py $EP 2>>$LOG | tee -a $LOG; [ ${PIPESTATUS[0]} = 0 ] || fallo "episodio.py"; }
[ $HASTA = plan ] || { python3 episodio.py $EP --audio 2>>$LOG | tee -a $LOG; [ ${PIPESTATUS[0]} = 0 ] || fallo "episodio.py"; }
python3 - $EP <<'PY' || exit 1
import json, re, sys, glob
ep = sys.argv[1]; T = json.load(open(f'out/{ep}/edl.json')); hay = set(re.findall(r'^  (?:async (\w+)\(M|(\w+): )', '\n'.join(open(f).read() for f in glob.glob('escenas/ep*.js')), re.M)); hay = {a or b for a, b in hay}
f = sorted({t['k'] for t in T['tomas']} - hay)
if f: print('FALTA ESCRIBIR estas tomas:', ', '.join(f)); sys.exit(1)
n = len(T['tomas']); print(f"plan ok: {n} tomas, {T['dur'] / n:.1f} s por toma" + ('  ← OJO: menos de 150' if n < 150 else ''))
PY
[ $HASTA = plan ] && exit 0
node render_episodio.js $EP media 4 en >> $LOG 2>&1 || fallo "render (volvé a correr el mismo comando: sigue donde quedó)"
V=out/$EP/${EP}_en.mp4; [ -f $V ] || fallo "no salió $V"
python3 qa/adaptar_ep.py $EP >> $LOG 2>&1 || fallo adaptar_ep
python3 qa/qa_video.py $V --edl out/$EP/qa_in/modulo.js --voz out/$EP/qa_in/voz.wav --voz-inicios out/$EP/qa_in/inicios.json --voz-offset 0 --hud-dir out/$EP/hud_en --out out/qa/$EP >> $LOG 2>&1 || true
[ -f out/qa/$EP/informe.md ] || fallo qa_video
echo "LISTO $V · $(ffprobe -v error -show_entries format=duration -of csv=p=0 $V | cut -d. -f1) s · informe: out/qa/$EP/informe.md · hojas: $(ls out/qa/$EP/hoja_*.jpg 2>/dev/null | wc -l)"
echo "Sigue: agente yoab-qa (el veredicto automático suele dar RECHAZADO por falsas alarmas)."
