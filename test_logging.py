import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("backup.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

logger.debug("Détail technique utile en développement")
logger.info("Backup démarré sur le dossier source/")
logger.warning("Le dossier backups/ n'existait pas, création automatique")
logger.error("Impossible de lire le fichier config.txt")
logger.critical("Espace disque insuffisante -backup annulé")