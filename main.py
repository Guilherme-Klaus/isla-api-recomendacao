from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# 1. Inicializando a nossa API
app = FastAPI(
    title="ISLA Sementes - Motor de Recomendação",
    description="API para recomendar as melhores sementes por região e época do ano."
)

# 2. Nossa "Base de Dados" temporária (Lista de Dicionários)
# Isso prova que você sabe estruturar dados e consultar coleções.
banco_de_sementes = [
    {"id": 1, "nome": "Cenoura Brasília", "regiao_ideal": "Sul", "meses_plantio": ["julho", "agosto", "setembro"]},
    {"id": 2, "nome": "Coentro Português", "regiao_ideal": "Nordeste", "meses_plantio": ["janeiro", "fevereiro", "marco"]},
    {"id": 3, "nome": "Tomate Cereja", "regiao_ideal": "Sudeste", "meses_plantio": ["setembro", "outubro", "novembro"]},
    {"id": 4, "nome": "Alface Crespa", "regiao_ideal": "Sul", "meses_plantio": ["fevereiro", "marco", "abril"]}
]

# 3. Rota de Boas-vindas (para testar se a API está no ar)
@app.get("/")
def rota_principal():
    return {"mensagem": "Bem-vindo à API de Recomendação Agrícola da ISLA Sementes!"}

# 4. A Rota de Negócio: Recomendação por Região e Mês
@app.get("/recomendar/{regiao}/{mes}")
def recomendar_sementes(regiao: str, mes: str):
    """
    Esta função recebe a região e o mês atual, filtra a nossa base de dados
    e retorna apenas as sementes que vão vingar e crescer bem nessa época.
    """
    # Tratamento de dados: garantindo que a busca não falhe por letras maiúsculas
    regiao_buscada = regiao.capitalize()
    mes_buscado = mes.lower()
    
    # List Comprehension (o mesmo conceito que você já tem no seu GitHub!)
    # Filtra as sementes que batem com a região E com o mês digitado pelo usuário
    recomendacoes = [
        semente for semente in banco_de_sementes
        if semente["regiao_ideal"] == regiao_buscada and mes_buscado in semente["meses_plantio"]
    ]
    
    # Regra de Negócio e Tratamento de Erros: Se a lista ficar vazia, retorna erro 404
    if not recomendacoes:
        raise HTTPException(
            status_code=404, 
            detail=f"Nenhuma semente ideal encontrada para a região {regiao_buscada} no mês de {mes_buscado}."
        )
        
    return {
        "regiao": regiao_buscada,
        "mes": mes_buscado,
        "total_recomendado": len(recomendacoes),
        "sementes": recomendacoes
    }