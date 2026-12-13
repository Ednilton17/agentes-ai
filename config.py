import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

MODELO_RAPIDO = "gpt-4o-mini"
MODELO_AVANCADO = "gpt-4o"