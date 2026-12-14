import json
from config import client, MODELO_RAPIDO
from pydantic import BaseModel

class Linguagem(BaseModel):
        nome: str
        ano: int
        paradigma: str


class ListaLinguagens(BaseModel):
    linguagens: list[Linguagem]


response = client.chat.completions.parse(
    model=MODELO_RAPIDO,
    messages=[
        {"role": "system", "content": "Você é um especialista em linguagem de programação "},
        {"role": "user", "content": "Liste 5 linguagens de programação populares para backend."}
    ],
    response_format=ListaLinguagens
)

resultado = response.choices[0].message.parsed
for linguagem in resultado.linguagens:
      print(f"Nome: {linguagem.nome}, Ano: {linguagem.ano}, Paradigma: {linguagem.paradigma}")

