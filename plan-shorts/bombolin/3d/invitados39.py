"""Registro de los invitados de Reyes (4 y 5/1) en ANIMALS (invitados.py) y CHAR (perfiles.py), sin tocar esos archivos.
De frente: python3 invitados39.py CARPETA_GUESTS Nombre ...  (BOMBOLIN_CARA=risa para las caras). Rig: rig39.py."""
import invitados as I
import camello
import reyes

I.ANIMALS.update(reyes.INVITADOS)
I.ANIMALS.update(camello.INVITADOS)
CABEZA = {"head", "beard", "hair", "corona", "nose", "nglint", "ear", "moustache", "cheek", "tear"}


def registrar(F):
    for n in reyes.INVITADOS:
        F.CHAR[n] = dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), face_extra=CABEZA, feet={"foot"}, hip=None, mov={"arm": "arm"}, guest=True,
                         cara={"perfil": 66.0, "tres4": 36.0}, hombro=(0.35, -0.10, 0.83), brazo_aparte=True, incl={"correr": 6.0},
                         amp={"caminar": (0.13, 0.11, 20), "correr": (0.2, 0.19, 30)})
    for n in camello.INVITADOS:
        pie = n in ("Camilo", "Camilo llora", "Camilo corona", "Camilo panza", "Camilo corona patita")
        F.CHAR[n] = dict(pivot=camello.PIV, front=-90, face=None, face_c=(0, -0.66 if n != "Camilo dormido" else -0.90), face_extra=camello.CABEZA | camello.CARA,
                         feet={"leg", "foot"} if pie else set(), hip=0.56 if pie else None, mov={}, guest=True, kw=dict(giro=False),
                         cara={"leve": 14.0, "tres4": 30.0, "perfil": 62.0}, incl={"correr": 3.0, "caminar": 1.5},
                         amp={"caminar": (0.13, 0.07, 14), "correr": (0.2, 0.14, 22)})


if __name__ == "__main__":
    I.main()
