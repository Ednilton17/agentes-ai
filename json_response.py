import json
from  config import client, MODELO_RAPIDO, MODELO_AVANCADO

response = client.chat.completions.create(
    model=MODELO_RAPIDO,
    messages=[
        {"role": "system", "content": "Responsa sempre em JSON válido.  "},
        {"role": "user", "content": "Liste 3 linguagens de programação populares com seu ano de criação."}
    ],
    response_format={"type": "json_object"}
)

dados = json.loads(response.choices[0].message.content)
print(f"Dados extraídos do JSON: {dados}\n")

