"""Publie l'accueil sur GitHub Pages (https://axlade.github.io/tv-accueil/).

À relancer quand tu installes ou supprimes une appli sur la télé, ou après avoir modifié l'accueil.
Le relais doit tourner (il fournit la liste des applis et leurs icônes).

    venv\\Scripts\\python.exe publier.py
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE / "cleanyourtv-vidaa"
WEB = PROJECT / "web"
SITE = HERE / "tv-accueil"
REMOTE = "https://github.com/axlade/tv-accueil.git"
# Ce que la page hébergée charge : la page, la liste d'applis, l'icône de la tuile, la police et les icônes des écrans du relais.
FILES = ["index.html", "apps.json", "tile.jpg", "fonts/outfit.ttf", "fonts/OFL.txt", "pages/yt.png", "pages/livetv.png"]


def run(*cmd, cwd=None, check=True):
    print("+", " ".join(str(c) for c in cmd))
    return subprocess.run([str(c) for c in cmd], cwd=cwd, check=check)


def main():
    env = dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=str(HERE / ".playwright"), PYTHONIOENCODING="utf-8")
    # 1. La liste des applis et leurs couleurs, lue sur la télé par le relais.
    subprocess.run([sys.executable, str(PROJECT / "tools" / "export_static.py")], cwd=PROJECT, env=env, check=True)

    # 2. Le dossier du site, relié au dépôt GitHub.
    if not (SITE / ".git").exists():
        SITE.mkdir(exist_ok=True)
        run("git", "init", "-q", "-b", "main", cwd=SITE)
        run("git", "remote", "add", "origin", REMOTE, cwd=SITE)
    else:
        # GitHub réécrit fonds.json chaque matin (.github/workflows/fonds.yml) : on garde toujours sa version.
        subprocess.run(["git", "checkout", "--", "fonds.json"], cwd=SITE, capture_output=True)
        run("git", "pull", "-q", "--rebase", "--autostash", "origin", "main", cwd=SITE)
    for name in FILES:
        dest = SITE / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(WEB / name, dest)
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    (SITE / "README.md").write_text(
        "# tv-accueil\n\nMon écran d'accueil pour une télé Hisense VIDAA, fait avec "
        "[cleanyourtv-vidaa](https://github.com/gilbertmsipha/cleanyourtv-vidaa) (MIT), traduit en français.\n"
        "La télé l'ouvre depuis sa tuile « Home ». Police Outfit : SIL Open Font License (`fonts/OFL.txt`).\n\n"
        "Le fond montre une image de série de l'appli sélectionnée. Chaque matin, `.github/workflows/fonds.yml` écrit `fonds.json` "
        "depuis [TVmaze](https://www.tvmaze.com/api) (sans compte, données CC BY-SA), ou depuis TMDB si le secret "
        "`TMDB_TOKEN` existe ; les images restent chez eux.\n",
        encoding="utf-8")

    # 3. Publier s'il y a du changement, jamais un fichier resté en conflit.
    for f in SITE.rglob("*"):
        if f.is_file() and ".git" not in f.parts and f.suffix in (".json", ".html", ".md", ".py", ".yml"):
            if "\n<<<<<<< " in "\n" + f.read_text(encoding="utf-8", errors="ignore"):
                sys.exit(f"Conflit Git non résolu dans {f.relative_to(SITE)} : rien n'est publié.")
    run("git", "add", "-A", cwd=SITE)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=SITE).returncode == 0:
        print("Rien de nouveau à publier.")
        return 0
    run("git", "commit", "-q", "-m", "Mise à jour de l'accueil\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>",
        cwd=SITE)
    run("git", "push", "-q", "-u", "origin", "main", cwd=SITE)
    print("Publié : https://axlade.github.io/tv-accueil/ (GitHub met environ une minute à le mettre en ligne)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
