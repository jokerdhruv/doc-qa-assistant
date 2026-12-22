import httpx


def ask_llm(question):
    response = httpx.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3.1:8b",
            "messages": [{"role": "user", "content": question}],
            "stream": False,
        },
        timeout=120,
    )
    return response.json()["message"]["content"]


if __name__ == "__main__":
    print(ask_llm("Explain an API in one sentence."))