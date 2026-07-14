from config.settings import Config
from config.logger import setup_logger
from api.api_client import APIClient
from api.validator import validate_users
from reports.report_generator import generate_csv, generate_html
from notifications.email_sender import send_email

logger = setup_logger()

logger.info("Pipeline Started")

client = APIClient(
    Config.API_BASE_URL,
    Config.API_TOKEN
)

users = client.get_users()

valid_users = validate_users(users)

print(f"Total Users Retrieved: {len(users)}")
print(f"Valid Users: {len(valid_users)}")

generate_csv(valid_users)
generate_html(valid_users)

send_email()

logger.info("Pipeline Completed Successfully")
