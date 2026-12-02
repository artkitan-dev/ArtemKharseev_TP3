import maya.cmds as cmds
import random


def generate_random_animation(duration, step, translate, rotate, scale):
    selection = cmds.ls(selection=True, transforms=True)
    if not selection:
        cmds.warning("To use this tool you have to select an object first.")
        return

    # tout ce qui suis est annulé d'un seul ctrl+z
    cmds.undoInfo(openChunk=True)
    try:
        for objet in selection:
            # on efface les anciennes clés 
            cmds.cutKey(objet, clear=True)

            # mémoire des valeurs de la frame 1 (pour la boucle fluide)
            first_values = {}

            for frame in range(1, duration, step):
                x_random_translate = random.uniform(translate["min_x"], translate["max_x"])
                y_random_translate = random.uniform(translate["min_y"], translate["max_y"])
                z_random_translate = random.uniform(translate["min_z"], translate["max_z"])

                x_random_rotate = random.uniform(rotate["min_x"], rotate["max_x"])
                y_random_rotate = random.uniform(rotate["min_y"], rotate["max_y"])
                z_random_rotate = random.uniform(rotate["min_z"], rotate["max_z"])

                x_random_scale = random.uniform(scale["min_x"], scale["max_x"])
                y_random_scale = random.uniform(scale["min_y"], scale["max_y"])
                z_random_scale = random.uniform(scale["min_z"], scale["max_z"])

                # à la première frame, on garde les valeurs pour la fin
                if frame == 1:
                    first_values["translateX"] = x_random_translate
                    first_values["translateY"] = y_random_translate
                    first_values["translateZ"] = z_random_translate
                    first_values["rotateX"] = x_random_rotate
                    first_values["rotateY"] = y_random_rotate
                    first_values["rotateZ"] = z_random_rotate
                    first_values["scaleX"] = x_random_scale
                    first_values["scaleY"] = y_random_scale
                    first_values["scaleZ"] = z_random_scale

                # set les keyframes
                cmds.setKeyframe(objet, attribute="translateX", time=frame, value=x_random_translate)
                cmds.setKeyframe(objet, attribute="translateY", time=frame, value=y_random_translate)
                cmds.setKeyframe(objet, attribute="translateZ", time=frame, value=z_random_translate)

                cmds.setKeyframe(objet, attribute="rotateX", time=frame, value=x_random_rotate)
                cmds.setKeyframe(objet, attribute="rotateY", time=frame, value=y_random_rotate)
                cmds.setKeyframe(objet, attribute="rotateZ", time=frame, value=z_random_rotate)

                cmds.setKeyframe(objet, attribute="scaleX", time=frame, value=x_random_scale)
                cmds.setKeyframe(objet, attribute="scaleY", time=frame, value=y_random_scale)
                cmds.setKeyframe(objet, attribute="scaleZ", time=frame, value=z_random_scale)

            # boucle fluide : dernière clé = mêmes valeurs que la frame 1
            for attribute, value in first_values.items():
                cmds.setKeyframe(objet, attribute=attribute, time=duration, value=value)
    finally:
        cmds.undoInfo(closeChunk=True)
# correction