import os
import sys
import importlib

PROJECT_PATH = os.path.dirname(os.path.abspath(__file__))
if PROJECT_PATH not in sys.path:
    sys.path.append(PROJECT_PATH)

import animator
import ui

importlib.reload(animator)
importlib.reload(ui)

from ui import AnimationWindow


def main():
    global tool_window
    try:
        tool_window.close()
    except Exception:
        pass
    tool_window = AnimationWindow()
    tool_window.show()


def onMayaDroppedPythonFile(*args):
    main()
# correction