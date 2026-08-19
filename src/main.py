from opencode import OpenCodeChatModel

# Inicializamos langChain
llm = OpenCodeChatModel()

# Ejecutamos Langchain con el mensaje
response = llm.invoke(
    "Qué sabes sobre magic the gathering?"
)

print(response.content)