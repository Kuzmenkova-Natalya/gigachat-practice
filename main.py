import requests
import os 
import uuid
import sys

from datetime import datetime
from dotenv import  load_dotenv


load_dotenv()
key = os.getenv('GIGACHAT_CREDENTIALS')
verify = os.getenv('GIGACHAT_CA_BUNDLE_FILE')
payload = 'scope=GIGACHAT_API_PERS'
url = 'https://ngw.devices.sberbank.ru:9443/api/v2/oauth'
rqUID = str(uuid.uuid4())
timeout = 30

if not key:
    sys.exit('В .env нет GIGACHAT_CREDENTIALS')
if not verify:
    sys.exit('В .env нет GIGACHAT_CA_BUNDLE_FILE')

headers={'Content-Type': 'application/x-www-form-urlencoded',
         'Accept': 'application/json',
         'Authorization': f'Basic {key}',
         'RqUID':rqUID}

try:
    r = requests.post(url, headers=headers, data=payload, verify=verify, timeout=timeout)

    if 200 <= r.status_code < 300:
        print('Успешно!')
        data = r.json()
        token = data['access_token']
        timestamp_ms = data['expires_at']
        date = datetime.fromtimestamp(timestamp_ms / 1000)
        dt = date.strftime('%d.%m.%Y %H:%M')
        print(dt)
    else:
        sys.exit(f'Не удалось получить токен. Проверьте ключ в .env {r.status_code}')
        
except requests.exceptions.Timeout:
    sys.exit('Время подключения истекло')
    
except requests.exceptions.ConnectionError:
    sys.exit('Ошибка подключения, проверьте соединение.')
    

try:
    headers_2={'Authorization': f'Bearer {token}',
         'Accept': 'application/json'}
    url_2 = 'https://api.giga.chat/v1/models'
    response_models = requests.get(url_2, headers=headers_2, verify=verify, timeout=timeout)
    if 200 <= response_models.status_code < 300:
        print('Успешно!')
        data_models = response_models.json()
        for model in data_models['data']:
            print('Модель:',model['id'],'Тип:',model['type'])
    else:
        sys.exit(f'Не удалось получить список моделей')
except requests.exceptions.Timeout:
    sys.exit('Время подключения истекло')
except requests.exceptions.ConnectionError:
    sys.exit('Ошибка подключения, проверьте соединение.')
