import uuid
import httpx
from config import YOOKASSA_SHOP_ID, YOOKASSA_SECRET_KEY, BASE_URL

async def create_payment_link(amount, user_name, description, return_url):
    idempotence = str(uuid.uuid4())
    headers = {
        'Idempotence-Key': idempotence
    }
    
    auth = (YOOKASSA_SHOP_ID, YOOKASSA_SECRET_KEY)
    
    payload = {
        'amount': {
            'value': f'{amount:.2f}',
            'currency': 'RUB'
        },
        'confirmation': {
            'type': 'redirect',
            'return_url': return_url
        },
        'capture': True,
        'description': description,
        'metadata': {
            'user_name': user_name
        }
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(BASE_URL, headers=headers, auth=auth, json=payload)
        data = response.json()
        
        return data
    