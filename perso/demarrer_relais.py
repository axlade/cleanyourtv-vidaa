"""Démarre le relais de la télé en arrière-plan (lancé par la tâche Windows « Clean Your TV helper »).

Ajoute le ffmpeg récent du venv au PATH (pour YouTube sans pub), puis lance le relais avec son journal dans
cleanyourtv-vidaa\\data\\helper.log.
"""
import os
import runpy
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Un ancien relais encore en vie (tâche arrêtée, Python resté) garde le port 8765 : on le remplace.
PID = HERE / "cleanyourtv-vidaa" / "data" / "helper.pid"
if PID.exists() and PID.read_text().strip().isdigit():
    old = PID.read_text().strip()
    found = subprocess.run(["powershell", "-NoProfile", "-Command",
                            f"(Get-CimInstance Win32_Process -Filter 'ProcessId={old}').CommandLine"],
                           capture_output=True, text=True).stdout
    if "demarrer_relais.py" in found:
        subprocess.run(["taskkill", "/F", "/PID", old], capture_output=True)
os.environ["PATH"] = str(HERE / "venv" / "Scripts") + os.pathsep + os.environ.get("PATH", "")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.chdir(HERE / "cleanyourtv-vidaa")
script = HERE / "cleanyourtv-vidaa" / "setup" / "windows" / "run_helper.py"
sys.argv = [str(script)]
runpy.run_path(str(script), run_name="__main__")
