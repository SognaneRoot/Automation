import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

logging.basicConfig(
    level= logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",

)

logger= logging.getLogger(__name__)

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_SENDER = "sognanendiaga0@gmail.com"
EMAIL_PASSWORD = "msfj ikaw hzsf otko"
EMAIL_RECEIVER = "sognanendiaga0@gmail.com"

def send_email_report(success, archive_name, size_kb=0, error=None):
    logger.info("Préparation du rapport email...")
    if success:
        subject = "Backup réussi"
        body = f"""
Rapport de sauvegarde automatique

Statut : ✅ Réussi
Fichier: {archive_name}
Taille: {size_kb:.2f} KB
Stockage: S3 mon-bucket

Aucune action requise.
"""
    else:
        subject = "Backup échoué"
        body = f"""
Rapport de sauvegarde automatique
Statut : ❌ Échoué
Erreur : {error}

Intervention requise.
"""
        msg = MIMEMultipart()
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER
        msg["Subject"] = subject
        msg.attache(MIMEText(body, "plain"))

        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.ehlo()
                server.starttls()
                server.login(EMAIL_SENDER, EMAIL_PASSWORD)
                server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
                logger.info(f"Email envoyé à {EMAIL_RECEIVER}")
                return True
        except Exception as e:
            logger.error(f"échec de l'envoi email: {e}")
            import traceback
            traceback.print_exc()
            return False
        
send_email_report(
    success=True,
    archive_name="sognane_backup_2026-05-20_20-17-20.zip",
    size_kb=12.50
)