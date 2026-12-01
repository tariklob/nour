# Qaïda Nourania — Version 3.5 (comptes + Al Madaniyya)

Plateforme à professeur unique et classe unique : comptes élèves, leçons de Qaïda, Coran et **Al Madaniyya** (12 chapitres vidéo + QCM), avec suivi de l'avancement de chaque élève par le professeur.

## Nouveautés 3.5
- **Al Madaniyya** intégré (menu « Al Madaniyya » côté élève) : 12 chapitres, vidéo de la playlist + QCM de 5 questions ; chapitre validé à partir de 80 %. Chapitres libres (ordre au choix).
- **Suivi professeur** : colonne « Al Madaniyya » dans la liste des élèves (chapitres validés, QCM passés, moyenne des meilleurs scores) et section détaillée par élève (statut, meilleur / dernier score, essais, 30 derniers QCM).
- Mêmes comptes pour tout : un seul identifiant par élève pour Qaïda, Coran et Al Madaniyya.
- **Persistance** : si `DATABASE_URL` (PostgreSQL) est défini, les données y sont stockées durablement (indispensable sur Render, dont le disque est éphémère). Sinon SQLite local (`qaida.db`).
- Nouvelles tables `madania_progress` et `madania_attempts` (créées automatiquement, sans toucher aux anciennes).

## Installation locale
```
python -m venv .venv
.venv\Scripts\Activate.ps1         (Linux/Mac : source .venv/bin/activate)
pip install -r requirements.txt
$env:SECRET_KEY="une-cle-aleatoire-longue"
$env:TEACHER_USERNAME="professeur"
$env:TEACHER_PASSWORD="un-mot-de-passe-long-et-unique"
python app.py
```
Puis http://127.0.0.1:5000

## Déploiement sur Render
1. Crée une base PostgreSQL Render et copie son *Internal Database URL* dans la variable `DATABASE_URL` du service web.
2. Définis aussi `SECRET_KEY`, `TEACHER_USERNAME`, `TEACHER_PASSWORD`, `COOKIE_SECURE=1`.
3. Commande de démarrage : `gunicorn app:app` (déjà dans `Procfile`).
Attention : une base PostgreSQL gratuite de Render expire après 30 jours ; pour un usage réel, prends un plan payant.

## Fichiers
- `app.py` : application Flask · `madania_data.py` : chapitres et QCM Al Madaniyya (à valider par l'enseignant) · `quran_data.py` : sourates · `templates/` : pages.

## Limites
- Les QCM Al Madaniyya sont des questions de démonstration à faire valider par un enseignant ; la lecture orale n'est pas évaluée.
- La vidéo affichée par chapitre dépend de l'ordre de la playlist YouTube (12 vidéos supposées dans l'ordre des chapitres) : à vérifier.
- Le texte et l'audio du Coran viennent de services tiers (voir l'ancien README : api.alquran.cloud, everyayah.com).
- Avant usage avec des mineurs : politique de confidentialité, autorisations des familles, sauvegardes.
