import os
from dotenv import load_dotenv

load_dotenv()

YOOKASSA_SHOP_ID = os.getenv('YOOKASSA_SHOP_ID')
YOOKASSA_SECRET_KEY = os.getenv('YOOKASSA_SECRET_KEY')
BASE_URL = os.getenv('BASE_URL')