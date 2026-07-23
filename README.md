# 🍅 ISLA Sementes - Motor de Recomendação Agrícola (API REST)

Este projeto é um laboratório prático focado em resolver um problema real de sazonalidade e logística no plantio, utilizando regras de negócio específicas para recomendação de sementes baseadas em região e clima.

## 🎯 O Problema que este projeto resolve
Para garantir uma alta taxa de germinação, clientes precisam comprar as cultivares corretas para a sua região no mês adequado. Esta API automatiza essa verificação, recebendo a localização e a época do ano, e retornando apenas as sementes ideais para aquele cenário climático, evitando compras equivocadas.

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **FastAPI** (Framework moderno e de alta performance)
* **Uvicorn** (Servidor ASGI)
* **Conceitos aplicados:** Tratamento de erros (HTTP 404), list comprehensions para filtragem de dados e código limpo (PEP 8).

## 🚀 Como rodar o projeto localmente

**1. Clone o repositório:**
```bash
git clone [https://github.com/Guilherme-Klaus/isla-api-recomendacao.git](https://github.com/Guilherme-Klaus/isla-api-recomendacao.git)
```

**2. Instale as dependências:**
```bash
pip install fastapi uvicorn
```

**3. Inicie o servidor:**
```bash
python -m uvicorn main:app --reload
```

**4. Teste a API:**
Abra o seu navegador e acesse a documentação interativa do Swagger em: `http://127.0.0.1:8000/docs`
