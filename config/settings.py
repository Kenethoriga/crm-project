import os
from dotenv import load_dotenv

load_dotenv()

SETTINGS = {
    "airtable_api_key": os.getenv("AIRTABLE_API_KEY"),
    "openai_api_key": os.getenv("OPENAI_API_KEY"),
    "slack_webhook": os.getenv("SLACK_WEBHOOK_URL"),
    "env": "production"
}
