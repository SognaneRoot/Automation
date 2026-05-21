import boto3
from botocore.exceptions import ClientError
import logging

# --- Logging ---
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# --- Connexion à LocalStack ---
s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

BUCKET_NAME = "mon-bucket"

def upload_to_s3(file_path, bucket):
    logger.info(f"Démarrage upload — fichier : {file_path}")

    try:
        # Extraire juste le nom du fichier depuis le chemin complet
        file_name = file_path.split("\\")[-1]

        s3.upload_file(file_path, bucket, file_name)
        logger.info(f"✅ Upload réussi : {file_name} → s3://{bucket}/{file_name}")
        return True

    except FileNotFoundError:
        logger.error(f"Fichier introuvable : {file_path}")
        return False

    except ClientError as e:
        logger.error(f"Erreur S3 : {e}")
        return False

# --- Test ---
upload_to_s3("backups\\sognane_backup_2026-05-20_20-17-20.zip", BUCKET_NAME)