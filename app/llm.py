import httpx
from pydantic import BaseModel , Field


class DocumentSummary(BaseModel):
    title :str
    summary :str
    keywords :list[str]

def schema_of(model_class):
    return model_class.model_json_schema()



def ask_structured(prompt,model_class):
    response = httpx.post(
            "http://localhost:11434/api/chat",
                    json={
                        "model": "llama3.1:8b",
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": False,
                        "format": model_class.model_json_schema(),
                        "options": {"num_predict": 500}
                    },
                    timeout=120,
        )
    return  model_class.model_validate_json(response.json()["message"]["content"])



def summarize_text(text):
    # response = httpx.post(
    #     "http://localhost:11434/api/chat",
    #             json={
    #                 "model": "llama3.1:8b",
    #                 "messages": [{"role": "user", "content": "Summarise this text: " + text}],
    #                 "stream": False,
    #                 "format": DocumentSummary.model_json_schema(),
    #                 "options": {"num_predict": 500}
    #             },
    #             timeout=120,
    # )
    return  ask_structured("Summarize this text : " + text , DocumentSummary)
class TitleFetch(BaseModel):
    title : str
    summary : str

def fetch_title(title):
    # response = httpx.post(
    #     "http://localhost:11434/api/chat",
    #     json={
    #         "model": "llama3.1:8b",
    #         "messages":[{"role": "user" , "content": "Bring the rating : " + title}],
    #         "stream" : False,
    #         "format": TitleFetch.model_json_schema(),
    #         "options": {"num_predict": 500}
    #     }, timeout=120
    # )
    return ask_structured ("Bring the title : " + title , TitleFetch)

class FetchRating(BaseModel):
    rating : int
    title : str
    cast : list[str] = Field(max_length=5)


def fetch_Rating(text):
    # response = httpx.post(
    #     "http://localhost:11434/api/chat", 
    #     json={
    #         "model":"llama3.1:8b",
    #         "options": {"num_predict": 500},
    #         "messages":[{"role": "user" , "content": text}],
    #         "format":FetchRating.model_json_schema(),
    #         "stream" : False
    #     },timeout=120
    # )
    return ask_structured("Bring the rating : "+ text , FetchRating)
    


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
    print(fetch_Rating("Inception (2010) is a sci-fi heist thriller written and directed by Christopher Nolan about a thief who uses dream-sharing technology to plant an idea in a CEO's mind instead of stealing a secret. Released in theaters on July 16, 2010 (runtime: 148 minutes, rated PG-13), it grossed $863 million worldwide on a $160 million budget, won four Academy Awards, and was added to the U.S. National Film Registry in 2025"))
    print(fetch_title("Inception (2010) is a sci-fi heist thriller written and directed by Christopher Nolan about a thief who uses dream-sharing technology to plant an idea in a CEO's mind instead of stealing a secret. Released in theaters on July 16, 2010 (runtime: 148 minutes, rated PG-13), it grossed $863 million worldwide on a $160 million budget, won four Academy Awards, and was added to the U.S. National Film Registry in 2025"))
    print(summarize_text("The late afternoon rain turned the neighborhood streets into dark mirrors, reflecting amber streetlights and the tail lights of a lone delivery scooter. Inside the corner bakery, the air still smelled like cardamom and toasted coconut long after the last tray of buns had cooled. Maya lingered by the window with a chipped ceramic mug, watching a stray dog trot beneath an awning and wondering if the bus was actually running on schedule or just pretending."))