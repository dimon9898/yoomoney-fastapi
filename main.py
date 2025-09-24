import json
import uvicorn
from fastapi import FastAPI, Request, HTTPException
from requests import create_payment_link

app = FastAPI()

@app.post('/create_payment')
async def create_payment(amount: float, user_name: str, description: str, return_url: str = 'www.google.com'):
    result = await create_payment_link(amount, user_name, description, return_url)
    return {
            'status': result.get('status'),
            'confirmation_url': result.get('confirmation', {}).get('confirmation_url') 
        }
@app.post('/webhook')
async def successful_webhook(request: Request):
    response = await request.json()
    if not response:
        raise HTTPException(status_code=404)
    print(json.dumps(response, indent=4, ensure_ascii=False))
    
    return {'ok': True}
    


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)    
    
    