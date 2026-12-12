# Ma version (Hisense 43A7LE, VIDAA)

Copie de [cleanyourtv-vidaa](https://github.com/gilbertmsipha/cleanyourtv-vidaa) avec :

- l'accueil, l'écran YouTube et la TV en direct **en français** (date, « Bonjour / Bonsoir », menus, messages) ;
- un **dock de 5 applis** (Netflix · YouTube sans pub · Prime Video · Disney+ · Canal+) et une grille de 5 colonnes ;
- **retour automatique sur l'accueil** : quand la télé repasse sur l'accueil VIDAA (en quittant Canal+, Disney+, TF1+…, ou avec la touche Home), le relais rouvre l'accueil. La télé l'annonce sur le sujet MQTT `/remoteapp/mobile/broadcast/ui_service/state` (`{"statetype":"remote_launcher"}`). Pour aller sur VIDAA : bouton « VIDAA » en haut de l'accueil → « Aller à l'accueil VIDAA ». Pour couper ce retour seul : `"takeover_on_vidaa_home": false` dans `config.json` ;
- **design épuré** : grosse horloge au centre, une rangée de 5 icônes rondes, toutes les applis une flèche plus bas ;
- **fond « série de l'appli »** : chaque matin, une tâche GitHub du dépôt `tv-accueil` (`.github/workflows/fonds.yml`, script `.github/fonds.py`) écrit `fonds.json` : des images de séries rangées par appli (Netflix, Prime Video, Disney+, CANAL+, Apple TV, HBO Max, Paramount+, TF1+, france.tv, M6+, ARTE), prises sur TVmaze sans compte. L'accueil montre une image de l'appli sélectionnée, tirée au hasard à chaque ouverture ; les autres applis prennent une image de toute la liste. Le rangement des séries se change dans `SERIES` du script ;
- la page publiée sur GitHub Pages : https://axlade.github.io/tv-accueil/ (dépôt `axlade/tv-accueil`).

Testé sur une Hisense 43A7LE, VIDAA, firmware 09.6010.260707, décembre 2026.

## Ce dossier

| Fichier | Rôle |
|---|---|
| `config.json` | Ma configuration (copie de `../config.json`, que Git ignore) : dock, applis masquées, noms en français, France pour la TV en direct, heure 24 h |
| `publier.py` | Exporte la liste des applis et publie l'accueil sur `axlade/tv-accueil` |
| `demarrer_relais.py` | Lance le relais pour la tâche Windows « Clean Your TV helper » (ajoute le ffmpeg du venv au PATH) |

Le fichier d'appairage (`~/.sidee/session.json`) n'est **pas** ici : il permet de piloter la télé, il reste sur le PC.

## Réinstaller sur un PC

```
C:\Users\<moi>\CleanYourTV-VIDAA\
  sidee\                git clone https://github.com/Empi9245/Sidee.git sidee
  cleanyourtv-vidaa\    git clone https://github.com/axlade/cleanyourtv-vidaa.git
  venv\                 py -3 -m venv venv
  publier.py            copié depuis cleanyourtv-vidaa\perso\
  demarrer_relais.py    copié depuis cleanyourtv-vidaa\perso\
```

1. `venv\Scripts\python.exe -m pip install paho-mqtt==2.1.0 yt-dlp yt-dlp-ejs requests imageio-ffmpeg playwright`
2. Copier le ffmpeg d'imageio-ffmpeg en `venv\Scripts\ffmpeg.exe` (`python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"`).
3. `PLAYWRIGHT_BROWSERS_PATH=<dossier>\.playwright` puis `venv\Scripts\python.exe -m playwright install chromium-headless-shell` (pour `publier.py`).
4. Copier `perso\config.json` en `cleanyourtv-vidaa\config.json`.
5. Appairer la télé : `cd sidee` puis `..\venv\Scripts\python.exe sidee.py` → Find TV → Request code → PIN.
6. Lancer le relais une fois (`demarrer_relais.py`) : il ajoute la tuile « Home » sur la télé si l'adresse du PC a changé.
7. Tâche de démarrage : voir `setup\windows\install.ps1`, en remplaçant Python par `venv\Scripts\python.exe` et le script par `demarrer_relais.py`.

Pour retirer la tâche : `Unregister-ScheduledTask -TaskName 'Clean Your TV helper' -Confirm:$false`.
Pour tout enlever de la télé : supprimer la tuile « Home ».
