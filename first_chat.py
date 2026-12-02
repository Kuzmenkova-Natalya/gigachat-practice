import sys
import os
from dotenv import load_dotenv
from gigachat import GigaChat
import gigachat

load_dotenv()
def create_client():
        
    model=os.getenv('GIGACHAT_MODEL')
    scope=os.getenv('GIGACHAT_SCOPE')
    credentials=os.getenv('GIGACHAT_CREDENTIALS')
    ca_bundle_file=os.getenv('GIGACHAT_CA_BUNDLE_FILE')
        
    if not credentials:
        sys.exit('В .env нет GIGACHAT_CREDENTIALS')
    if not ca_bundle_file:
        sys.exit('В .env нет GIGACHAT_CA_BUNDLE_FILE')
        
    client=GigaChat(
        credentials=credentials,
        scope=scope,
        base_url='https://api.giga.chat/v1',
        model=model,
        ca_bundle_file=ca_bundle_file,
        timeout=60)
    return client
if __name__ == '__main__':
    client = create_client()
    try:
        with client:
            response = client.chat.create('Чем отличается горячий лид от холодного?')
            print('Ответ:',response.messages[0].content[0].text)
            print('Сколько токенов использовано:',response.usage.total_tokens)
    except gigachat.exceptions.BadRequestError:
        sys.exit('Произошла ошибка запроса')