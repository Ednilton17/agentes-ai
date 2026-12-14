from pydantic import BaseModel
from enum import Enum
from config import client, MODELO_RAPIDO


class TipoDecisao(str, Enum):
    USAR_FERRAMENTA = "usar_ferramenta"
    RESPOSTA_FINAL = "resposta_final"

class ArgumentosChamada(BaseModel):
    cidade: str | None = None
    expressao: str | None = None

class DecisaoAgente(BaseModel):
    pensamento: str
    tipo: TipoDecisao
    ferramenta: str | None = None
    argumentos: ArgumentosChamada | None = None
    resposta: str | None = None


# Agora o agente SEMPRE retorna uma decisão estruturada
resposta = client.chat.completions.parse(
    model=MODELO_RAPIDO,
    messages=[
        {"role": "system", "content": """Você é um agente que pode usar ferramentas.
Ferramentas disponíveis:
- buscar_clima(cidade: str): retorna o clima atual
- calcular(expressao: str): calcula expressões matemáticas

Analise a pergunta e decida: usar uma ferramenta ou responder diretamente."""},
        {"role": "user", "content": "Qual a temperatura em Curitiba?"}
    ],
    response_format=DecisaoAgente
)

decisao = resposta.choices[0].message.parsed
print(f"Pensamento: {decisao.pensamento}")
print(f"Decisão: {decisao.tipo}")
print(f"Ferramenta: {decisao.ferramenta}")
print(f"Argumentos: {decisao.argumentos}")