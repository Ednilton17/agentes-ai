
from pydantic import BaseModel
from enum import Enum
from config import client, MODELO_RAPIDO


class TipoDecisao(str, Enum):
    USAR_FERRAMENTA = "usar_ferramenta"
    RESPOSTA_FINAL = "resposta_final"

class ArgumentosFerramenta(BaseModel):
    cidade: str | None = None
    expressao: str | None = None

class DecisaoAgente(BaseModel):
    pensamento: str
    tipo: TipoDecisao
    ferramenta: str | None = None
    argumentos: ArgumentosFerramenta | None = None
    resposta: str | None = None


try:
    resposta = client.beta.chat.completions.parse(
        model=MODELO_RAPIDO,
        messages=[
            {
                "role": "system",
                "content": "Decida se deve usar uma ferramenta ou responder diretamente."
            },
            {
                "role": "user",
                "content": "Qual a temperatura em Curitiba?"
            }
        ],
        response_format=DecisaoAgente
    )

    decisao = resposta.choices[0].message.parsed

    print("SUCESSO!")
    print(decisao.model_dump_json(indent=2))

except Exception as e:
    print(f"ERRO: {type(e).__name__}")
    print(f"Detalhes: {e}")
