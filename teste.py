from config import client, MODELO_RAPIDO, MODELO_AVANCADO

resposta = client.chat.completions.create(
    model=MODELO_RAPIDO,
    messages=[
        {"role": "user", "content": "Diga 'Olá, agente!' e nada mais."}
        ]
)

print(resposta.choices[0].message.content)