from config import client, MODELO_RAPIDO, MODELO_AVANCADO

def conversa_com_historico():
    historico = [
        {"role": "system", "content": "Você é um tutor de Python. Seja consijo."},
    ]

    while True:
        pergunta = input("Você: ")

        if pergunta.lower() in ["sair", "exit", "quit"]:
            print("Encerrando a conversa.")
            break

        historico.append({"role", "system", "content", "Responsa sempre em JSON válido"},{"role": "user", "content": pergunta})

        resposta = client.chat.completions.create(
            model=MODELO_RAPIDO,
            messages=historico,
            temperature=0,
            max_tokens=400,
            response_format={"type": "json_object"}
        )
        print(resposta.choices[0].message.content)

    mensagem = resposta.choices[0].message.content
    historico.append({"role": "assistant", "content": mensagem})
    print(f"Assistente: {mensagem}\n")

conversa_com_historico()