cd /home/user/EleganceWall/plan-shorts/bombolin; . ./env_motor.sh; export BOMBOLIN_HD=160
for e in $@; do (cd 3d; BOMBOLIN_CARA=$e BOMBOLIN_HD= python3 invitados.py $BOMBOLIN_GUESTS3D Rorro; python3 caras_invitados.py $BOMBOLIN_RIG Rorro leve,tres4 $e); done; echo LISTO
