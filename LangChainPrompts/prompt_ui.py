from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()
model = ChatOpenAI(model ='openrouter/free', base_url='https://openrouter.ai/api/v1')

st.header('Reasearch Tool')
#static prompts example
# user_input = st.text_input('Enter your prompt')

#dynamic prompts
paper_input = st.selectbox("Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Langugage Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])
length_input = st.selectbox("Select Explanation Length", ["Short (1-2 paragraphs)", "Medium(3-5 paragraphs)", "Long (detailed explanation)"])

#prompt template
#TO CHECK IF ANY of varibale is missing or extra from input variables, one of the benefit to use prompt template not fstrings to validate your code , code is breaking during developmnet not on production using prompts template
#2. other benfits is we can use single prompts into multiple places fstrings are not that much useful- prompt_generator.py file


# template = PromptTemplate(
#     template="""
# Please summarize the research paper title "{paper_input}" with the following specifications:
# Explanation Style: {style_input}
# Explanation Length: {length_input}
# 1. Mathematical Details:
#   - include relevant mathematical equations if present in the paper.
#   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.
# 2. Analogies:
#   - Use relatable analogies to simplify complex ideas.
# If certain information is not available in the paper, respond with: "Insufficient information availble" instead of guessing.
# Ensure the summary is clear, accurate, and aligned with the provided style and length.
# """,
# input_variables=['paper_input', 'style_input', 'length_input'],
# validate_template=true
# )

#-----------------------------
#now we can call the json prompt inside this file to use our prompt
template = load_prompt('template.json')
# Fill the placeholders
prompt = template.invoke({
    'paper_input': paper_input,
    'style_input': style_input,
    'length_input': length_input

})

if st.button('Summarize'):
    result = model.invoke(prompt)
    st.write(result.content)
