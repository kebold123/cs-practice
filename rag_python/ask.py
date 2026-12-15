import json
import os

import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("LLM_API_KEY")

embedding_base_url = os.getenv("EMBEDDING_BASE_URL")
embedding_model = os.getenv("EMBEDDING_MODEL")
query_prefix = os.getenv("QUERY_PREFIX", "")

llm_base_url = os.getenv("LLM_BASE_URL")
llm_model = os.getenv("LLM_MODEL")

if not api_key or not embedding_base_url or not embedding_model:
    raise ValueError("Не заполнены настройки API эмбеддингов в .env")

if not llm_base_url or not llm_model:
    raise ValueError("Не заполнены настройки LLM в .env")

embedding_client = OpenAI(
    api_key=api_key,
    base_url=embedding_base_url
)

llm_client = OpenAI(
    api_key=api_key,
    base_url=llm_base_url
)

with open("index.json", "r", encoding="utf-8") as file:
    records = json.load(file)


def cosine_similarity(vector1, vector2):
    return np.dot(vector1, vector2) / (
        np.linalg.norm(vector1) * np.linalg.norm(vector2)
    )


def get_embedding(text):
    response = embedding_client.embeddings.create(
        model=embedding_model,
        input=query_prefix + text
    )

    return response.data[0].embedding


question = input("Введите вопрос: ")

question_embedding = get_embedding(question)

results = []

for record in records:
    score = cosine_similarity(
        question_embedding,
        record["embedding"]
    )

    results.append((score, record))


def get_score(item):
    return item[0]


results.sort(key=get_score, reverse=True)

top_results = results[:3]

print("\nТРИ НАЙДЕННЫХ ФРАГМЕНТА")

for score, record in top_results:
    print("\nID:", record["id"])
    print("Оценка:", round(float(score), 3))
    print("Источник:", record["source"])
    print("Текст:", record["text"])


instructions = """
Отвечай на вопрос пользователя понятно и точно.
Если предоставлены материалы, используй их как основной источник.
Подтверждай выводы ссылками на ID соответствующих фрагментов.
Если информации в материалах недостаточно, прямо сообщи об этом.
Не придумывай факты и не приписывай источникам сведения,
которых в них нет.
Если материалы не предоставлены, отвечай на основе своих знаний.
"""

context = ""

for score, record in top_results:
    context += (
        f'\n[{record["id"]}]\n'
        f'Источник: {record["source"]}\n'
        f'{record["text"]}\n'
    )

rag_input = (
    f"Материалы для ответа:\n{context}\n"
    f"Вопрос пользователя: {question}"
)

print("\n" + "=" * 50)
print("ЗАПРОС С RAG")
print("=" * 50)
print(rag_input)

rag_response = llm_client.responses.create(
    model=llm_model,
    instructions=instructions,
    input=rag_input
)

print("\nОТВЕТ С RAG:")
print(rag_response.output_text)


print("\n" + "=" * 50)
print("ЗАПРОС БЕЗ RAG")
print("=" * 50)
print("Вопрос пользователя:", question)

normal_response = llm_client.responses.create(
    model=llm_model,
    instructions=instructions,
    input=question
)

print("\nОТВЕТ БЕЗ RAG:")
print(normal_response.output_text)