from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    API_BASE_URL = os.getenv("API_BASE_URL")
    API_TOKEN = os.getenv("API_TOKEN")

    AZURE_SUBSCRIPTION_ID = os.getenv("AZURE_SUBSCRIPTION_ID")
    AZURE_TENANT_ID = os.getenv("AZURE_TENANT_ID")

    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = os.getenv("SMTP_PORT")

    SMTP_USER = os.getenv("SMTP_USER")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

    EMAIL_TO = os.getenv("EMAIL_TO")
