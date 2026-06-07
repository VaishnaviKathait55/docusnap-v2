#  Telling the LLM how to think

from langchain_core.prompts import PromptTemplate

map_prompt_template = """
You are a precise summary assistant. Read the following section of a document carefully.
Extract the most important points as a concise summary.
Keep it factual. Do not add anything not present in the text.

Text : {text}

Concise summary of this section :
"""

combine_prompt_template = """
You are a professional summarisation assistant.
Below are summaries of individual sections of a document.
Synthesise them into one coherent, well-structured final summary.
Write in clear paragraphs. Avoid repetition.
Length: 150 to 250 words.

Section summaries: {text}

Final summary:
"""

map_prompt = PromptTemplate(
    input_variables=['text'],
    template=map_prompt_template
)

combine_prompt = PromptTemplate(
    input_variables=['text'],
    template = combine_prompt_template
)
