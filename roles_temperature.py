from first_chat import create_client
from gigachat.models import ChatCompletionRequest, ChatMessage
import gigachat
SYSTEM_PROMPT = 'Ты - менеджер мебельного магазина "Удобно"(офисные кресла и столы, доставка, опт); отвечаешь вежливо и коротко, не более 3 предложений; не называешь цены и сроки, которых тебе не дали, а предлагаешь уточнить у менеджера'
client = create_client()

with client:
    chat = ChatCompletionRequest(
        messages=[
            ChatMessage(role='system', content=SYSTEM_PROMPT),
            ChatMessage(role='user', content='Сколько стоит офисное кресло?')
        ],
        temperature=0.3
    )
    response = client.chat.create(chat)
    print(response.messages[0].content[0].text)
    

    chat = ChatCompletionRequest(
        messages=[
            ChatMessage(role='system', content=SYSTEM_PROMPT),
            ChatMessage(role='user', content='Мне привезли сломанный стол, я очень недоволен!')
        ],
        temperature=0.3
    )
    response = client.chat.create(chat)
    print(response.messages[0].content[0].text)
    
    chat = ChatCompletionRequest(
        messages=[
            ChatMessage(role='system', content=SYSTEM_PROMPT),
            ChatMessage(role='user', content='Посоветуйте хороший фильм на вечер')
        ],
        temperature=0.3
    )
    response = client.chat.create(chat)
    print(response.messages[0].content[0].text)

    chat = ChatCompletionRequest(
        messages=[
            ChatMessage(role='user', content='Сколько стоит офисное кресло?')
        ],
        temperature=0.3
    )
    response = client.chat.create(chat)
    print(response.messages[0].content[0].text)
    
    

    
