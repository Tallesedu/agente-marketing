import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
print(GROQ_API_KEY)
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY não definida")

class DadosPrompt:
    def __init__(self, topic, platform, tone, audience, length, cta, hashtags, keywords):
        self.topic = topic
        self.platform = platform
        self.tone = tone
        self.audience = audience
        self.length = length
        self.cta = cta
        self.hashtags = hashtags
        self.keywords = keywords

def show_res(res):
    from IPython.display import Markdown
    return (Markdown(res))

def llm_generate(llm, prompt):
    template = ChatPromptTemplate.from_messages([
        ("system", "Você é um especialista em marketing digital."),
        ("human", "{prompt}")
    ])

    chain = template | llm | StrOutputParser()
    res = chain.invoke({"prompt": prompt})

    formatRes = show_res(res)
    print(formatRes)


def main(dados):
    id_model = "llama-3.3-70b-versatile"

    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model = id_model,
        temperature=0.7,
        max_tokens=None,
        timeout=None,
        max_retries=-2
    )

    prompt = f"""
        Escreva um texto com SEO otimizado sobre o tema '{dados.topic}'.
        Retorne em sua resposta apenas o texto final.
        - Onde será publicado: {dados.platform}
        - Tom: {dados.tone}
        - Públic-alvo: {dados.audience}
        - Comprimento: {dados.length}
        - {"Inclua uma chamada para ação clara." if dados.cta else "Não inclua chamada para ação"}
        - {"Retorne ao final do texto hashtags relevantes." if dados.hashtags else "Não inclua hashtags."}
        {"- Palavras-chave que devem estar presentes nesse texto (para SEO): " + dados.keywords if dados.keywords else ""}
    """

    llm_generate(llm, prompt)

    #Exemplo de template:
    """ template = [
        ("system", "Você é um redator profissional."),
        ("human", prompt)
    ] 

    res = llm.invoke(template)
    """