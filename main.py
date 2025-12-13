import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    print("Hello from langchain-course!")
    print(os.getenv("OPENAI_API_KEY"))

    bio_text = (
        "Elon Reeve Musk[b] (born June 28, 1971) is a businessman and entrepreneur "
        "known for his leadership of Tesla, SpaceX, Twitter, and xAI. Musk has been the "
        "wealthiest person in the world since 2021; as of October 2025, Forbes estimates "
        "his net worth to be around $500 billion."
    )

    prompt = PromptTemplate(
        input_variables=["bio_text"],
        template=(
            "Given the following information:\n\n"
            "{info}\n\n"
            "I want you to create:\n"
            "1. A short summary.\n"
            "2. Two interesting facts.\n"
        ),
    )

    llm = ChatOpenAI(
        temperature=0,
        model="gpt-5",
    )

    chain = prompt | llm
    response = chain.invoke({"info": bio_text})

    print(response.content)

    print("PROJECT:", os.getenv("LANGSMITH_PROJECT") or os.getenv("LANGCHAIN_PROJECT"))
    print("TRACING:", os.getenv("LANGSMITH_TRACING") or os.getenv("LANGCHAIN_TRACING_V2"))
    print("ENDPOINT:", os.getenv("LANGSMITH_ENDPOINT"))
    print("HAS KEY:", bool(os.getenv("LANGSMITH_API_KEY") or os.getenv("LANGCHAIN_API_KEY")))



if __name__ == "__main__":
    main()
