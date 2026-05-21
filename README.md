# 🗄️ Automated Backup System

Script Python d'automatisation de sauvegarde avec upload cloud et rapport par email.

## 📋 Description

Ce projet automatise la sauvegarde de dossiers critiques en :
1. **Compressant** les fichiers sources en `.zip` avec horodatage
2. **Uploadant** l'archive vers un stockage cloud (AWS S3 / LocalStack)
3. **Envoyant** un rapport de succès ou d'échec par email

Développé pour démontrer l'automatisation d'une tâche sysadmin classique en Python.
---
## 🏗️ Architecture

backup_project/
├── backup.py          # Script principal
├── backup.log         # Logs générés automatiquement
├── source/            # Dossier source à sauvegarder
│   ├── config.txt
│   ├── database.sql
│   └── logs/
│       └── app.log
└── backups/           # Archives générées (créé automatiquement)
---

## ⚙️ Fonctionnement

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  create_backup()│────▶│ upload_to_s3()  │────▶│send_email_report│
│                 │     │                 │     │                 │
│ • Horodatage    │     │ • boto3         │     │ • smtplib       │
│ • Compression   │     │ • AWS S3        │     │ • Rapport       │
│ • Logging       │     │ • Logging       │     │   succès/échec  │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

Chaque étape vérifie le résultat de la précédente — si une étape échoue, un email d'alerte est envoyé et le pipeline s'arrête proprement.

---

## 🛠️ Technologies

| Technologie | Usage |
|---|---|
| `shutil` | Compression zip des dossiers |
| `boto3` | Upload vers AWS S3 |
| `smtplib` | Envoi du rapport par email |
| `logging` | Logs horodatés (fichier + terminal) |
| `datetime` | Horodatage des archives |
| `LocalStack` | Simulation AWS S3 en local |

---

## Installation

### Prérequis
- Python 3.x
- Docker(WSL) - (pour LocalStack)

### 1. Cloner le projet
```bash
git clone [https://github.com/SognaneRoot/Automation.git]
cd automation
```

### 2. Installer les dépendances
```bash
pip install boto3
```

### 3. Démarrer LocalStack (simulation AWS)
```bash
localstack start
awslocal s3 mb s3://mon-bucket
```

### 4. Configurer les variables dans `backup.py`
```python
SOURCE_DIR = "source"           # Dossier à sauvegarder
BACKUP_DIR = "backups"          # Destination des archives
BUCKET_NAME = "mon-bucket"      # Nom du bucket S3

EMAIL_SENDER = "ton.email@gmail.com"
EMAIL_PASSWORD = "app-password-gmail"
EMAIL_RECEIVER = "ton.email@gmail.com"
```

### 5. Lancer le backup
```bash
python backup.py
```

---

## 📊 Exemple de logs

```
2026-05-21 15:30:00 - INFO - ========== DÉBUT DU PIPELINE ==========
2026-05-21 15:30:00 - INFO - Démarrage du backup — source : source
2026-05-21 15:30:01 - INFO - Backup créé : backups\sognane_backup_2026-05-21_15-30-01.zip (12.50 KB)
2026-05-21 15:30:01 - INFO - Démarrage upload — fichier : backups\sognane_backup_2026-05-21_15-30-01.zip
2026-05-21 15:30:02 - INFO - Upload réussi : sognane_backup_2026-05-21_15-30-01.zip → s3://mon-bucket/
2026-05-21 15:30:03 - INFO - Email envoyé à ton.email@gmail.com
2026-05-21 15:30:03 - INFO - ========== FIN DU PIPELINE ==========
```

---

## 🔄 Gestion des erreurs

| Scénario | Comportement |
|---|---|
| Dossier source manquant | Log `ERROR` + email d'alerte |
| Échec compression | Log `ERROR` + email d'alerte + pipeline arrêté |
| Échec upload S3 | Log `ERROR` + email d'alerte + pipeline arrêté |
| Échec envoi email | Log `ERROR` (non bloquant) |

---

## 🔮 Améliorations prévues

- [ ] Rétention automatique — supprimer les backups de plus de 7 jours
- [ ] Config externe via `config.json`
- [ ] Planification automatique avec `schedule`
- [ ] Support FTP avec `ftplib`
- [ ] Backup vers vrai AWS S3

---

## 👤 Auteur

**Ndiaga Sognane**
Administrateur Système & Réseau Junior

[LinkedIn](https://linkedin.com/in/ndiaga-sognane)
[Portfolio](https://portfolio-sognane.vercel.app)

---

## 📜 Compétences démontrées

Ce projet illustre directement les compétences sysadmin suivantes :
- Automatisation de tâches répétitives (backup, monitoring)
- Intégration AWS S3 (boto3)
- Gestion de logs professionnels
- Pipeline avec gestion d'erreurs en chaîne
- Scripting Python pour l'administration système
