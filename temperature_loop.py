from first_chat import create_client
from gigachat.models import ChatCompletionRequest, ChatMessage
import gigachat
import httpx
SYSTEM_PROMPT = 'Ты - менеджер мебельного магазина "Удобно"(офисные кресла и столы, доставка, опт); отвечаешь вежливо и коротко, не более 3 предложений; не называешь цены и сроки, которых тебе не дали, а предлагаешь уточнить у менеджера'
client = create_client()


questions = ['Сколько стоит офисное кресло?', 'Мне привезли сломанный стол, я очень недоволен!', 'Посоветуйте хороший фильм на вечер']
temperatures = [0.1, 1.0]
total_tokens = 0

with client:
    for question in questions:
        print(f"=== Обращение: {question} ===")
        for temp in temperatures:
            for attempt in range(1, 3):
                try:
                    chat = ChatCompletionRequest(
                        messages=[ChatMessage(role='system', content=SYSTEM_PROMPT),
                                ChatMessage(role='user', content=question)],          
                        temperature=temp,
                    )
                    response = client.chat.create(chat)
                    text = response.messages[0].content[0].text
                    print(f"[temperature {temp}, попытка {attempt}] {text}")
                    total_tokens += response.usage.total_tokens
                except gigachat.exceptions.GigaChatException as e:
                    print(f"[temperature {temp}, попытка {attempt}] ошибка: {e}")
                except httpx.RequestError as e:
                    print(f"[temperature {temp}, попытка {attempt}] ошибка: {e}")
print(f"Всего токенов: {total_tokens}")
    
  