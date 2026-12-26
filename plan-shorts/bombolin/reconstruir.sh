#!/bin/bash
# Vuelve a renderizar todo lo que usa el motor (si el contenedor se reinicia y se pierde la carpeta de renders).
# Uso: bash reconstruir.sh [paso ...]   pasos: sprites invitados rig caras objetos moviles fondos vistas carrera
cd "$(dirname "$0")"; . ./env_motor.sh; B=$BOMBOLIN_BASE; mkdir -p $B
P=${*:-"sprites invitados rig caras objetos moviles fondos vistas carrera"}
r() { echo "== $(date +%H:%M) $*"; python3 "$@" || echo "!! FALLÓ: $*"; }
for p in $P; do case $p in
  sprites) r 3d/modelos.py $BOMBOLIN_SPRITES3D; r 3d/variantes.py $BOMBOLIN_SPRITES3D ;;
  invitados) r 3d/invitados.py $BOMBOLIN_GUESTS3D ;;
  rig) r 3d/partes.py $BOMBOLIN_RIG; r 3d/perfiles.py $BOMBOLIN_RIG; r 3d/pies.py $BOMBOLIN_RIG ;;
  caras) export BOMBOLIN_HD=160; r 3d/caras.py $BOMBOLIN_RIG; r 3d/poses.py $BOMBOLIN_RIG ;;
  moviles) (cd 3d; r girar.py $BOMBOLIN_OBJ3D columpio31,tabla31 16) ;;
  objetos) for f in 3d/objetos.py 3d/objetos[0-9]*.py 3d/contenedores.py; do r $f $BOMBOLIN_OBJ3D; done; r 3d/rodar.py $BOMBOLIN_OBJ3D ball ;;
  fondos) r 3d/escenarios.py $BOMBOLIN_BG3D ;;
  vistas) r 3d/vistas.py $BOMBOLIN_VISTAS ${VISTAS_TEMAS:-}
    # el fondo plano de la plaza (sin él, el motor usa el prado viejo)
    python3 -c "from PIL import Image; import os; v=os.environ; Image.open(v['BOMBOLIN_VISTAS']+'/plaza_general.png').convert('RGB').resize((1920,1080)).save(v['BOMBOLIN_BG3D']+'/plaza_h.png')" ;;
  carrera) r 3d/carrera.py $BOMBOLIN_BG3D ;;
esac; done; echo "== $(date +%H:%M) LISTO"
