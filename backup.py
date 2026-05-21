import os
import shutil
from datetime import datetime
import logging
import boto3
from botocore.exceptions import ClientError
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart  

# --- Configuration ---
SOURCE_DIR = "source"
BACKUP_DIR = "backups"
BUCKET_NAME = "mon-bucket"

EMAIL_SENDER = "sognanendiaga0@gmail.com"
EMAIL_PASSWORD = "msfj ikaw hzsf otko"
EMAIL_RECEIVER = "sognanendiaga0@gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# --- Logging setup ---
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("backup.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

def create_backup(source, destination_folder):
    # Créer le dossier backups s'il n'existe pas
    logger.info(f"Backup démarré sur le dossier {source}/")
    if not os.path.exists(destination_folder):
        logger.warning(f"Dossier '{destination_folder}' introuvable - création automatique")
    os.makedirs(destination_folder, exist_ok=True)

    # Horodatage
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"sognane_backup_{timestamp}"
    backup_path = os.path.join(destination_folder, backup_name)

    # Compression en .zip
    try:
        archive = shutil.make_archive(backup_path, "zip", source)
        size_kb = os.path.getsize(archive) / 1024
        logger.info(f"Backup créé : {archive} ({size_kb:.2f} KB)")
        return archive
    except Exception as e:
        logger.error(f"Echec du backup : {e}")
    return None

def upload_to_s3(file_path, bucket):
    logger.info(f"Démarrage upload - fichier: {file_path}")

    try:
        file_name = file_path.split("\\")[-1]
        s3.upload_file(file_path, bucket, file_name)
        logger.info(f"Upload réussi: {file_name} → s3://{bucket}/{file_name}")
        return True
    except FileNotFoundError:
        logger.error(f"Fichier introuvable: {file_path}")
        return False
    
#--Email--
def send_email_reporrt(success, archive_name, size_kb=0, error=None):
    logger.info("Préparation du rapport email...")
    if success:
        subject = "Backup réussi"
        body = f"""
Rapport de sauvegarde automatique

Statut : Réussi
Fichier: {archive_name}
Taille: {size_kb:.2f} KB
Stockage: S3 {BUCKET_NAME}

Aucune action requise.
"""
    else:
        subject = "Backup échoué"
        body = f"""
Rapport de sauvegarde automatique

Statut : Échoué
Erreur : {error}

Intervention requise.
"""

    msg = MIMEMultipart()
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
            logger.info(f"Email envoyé à {EMAIL_RECEIVER}")
            return True
    except Exception as e:
        logger.error(f"Échec de l'envoi de l'email: {e}")
        return False

#--- Pipeline principal ---
logger.info("Pipeline de sauvegarde démarré")

archive = create_backup(SOURCE_DIR, BACKUP_DIR)
if archive is None:
    logger.error("Pipeline arrêté - backup échoué")
else:
    success = upload_to_s3(archive, BUCKET_NAME)
    if not success:
        logger.error("Pipeline arrêté - upload échoué")
        send_email_reporrt(success=False, archive_name=archive, error="Upload S3 échoué")
    else:
        send_email_reporrt(success=True, archive_name=archive, size_kb=os.path.getsize(archive) / 1024)

logger.info("Pipeline de sauvegarde terminé") 
