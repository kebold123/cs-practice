import json
import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("LLM_API_KEY")
embedding_base_url = os.getenv("EMBEDDING_BASE_URL")
embedding_model = os.getenv("EMBEDDING_MODEL")
document_prefix = os.getenv("DOCUMENT_PREFIX", "")

if not api_key or not embedding_base_url or not embedding_model:
    raise ValueError("Не заполнены настройки API эмбеддингов в .env")

embedding_client = OpenAI(
    api_key=api_key,
    base_url=embedding_base_url
)

with open("corpus.json", "r", encoding="utf-8") as file:
    records = json.load(file)

for start in range(0, len(records), 16):
    batch = records[start:start + 16]

    texts = [
        document_prefix + record["text"]
        for record in batch
    ]

    response = embedding_client.embeddings.create(
        model=embedding_model,
        input=texts
    )

    for item in response.data:
        record = batch[item.index]
        record["embedding"] = item.embedding

    print(f"Обработано: {min(start + 16, len(records))}/{len(records)}")

with open("index.json", "w", encoding="utf-8") as file:
    json.dump(records, file, ensure_ascii=False, indent=4)

print("\nИндексация завершена!")
print("Количество фрагментов:", len(records))
print("Размерность векторов:", len(records[0]["embedding"]))
print("Файл сохранён: index.json")