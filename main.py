from os import getenv
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


def main():
    load_dotenv(Path(__file__).with_name(".env"))
    print("Hello from langchain-course!")
    information = """Elon Reeve Musk (/ˈiːlɒn/ ⓘ; born June 28, 1971) is an industrialist who is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX. He has been the wealthiest person in the world since 2025, becoming the only trillionaire in history (in terms of US dollars) in 2026; as of November 2026, Forbes estimates his net worth to be $849.7 billion.

Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal. Musk also became an American citizen in 2002."""

    summary_template = """
given the information {information} about a person i want you to create:
1. short summary
2. two intresting facts about them

"""

    summary_prompt_template = PromptTemplate(input_variables=[
                              "information"], template=summary_template)
    llm = ChatOllama(
            temperature=0,
            model="qwen3:8b"
            )
    chain = summary_prompt_template | llm
    response = chain.invoke({"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
