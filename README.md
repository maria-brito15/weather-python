# Análise de clima em Python

**Português** · [English](README.en.md)

Programa de terminal que consulta a [API Open-Meteo](https://open-meteo.com/), mostra a temperatura atual de uma cidade e analisa os últimos 7 dias. Foi meu primeiro projeto em Python.

![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)

## Funcionalidades

- Temperatura atual da cidade escolhida
- Tabela com mínima, média e máxima dos últimos 7 dias, e estatísticas do período
- Exportação da tabela para CSV, na pasta `temps/`
- Gráfico de linha com a temperatura por hora
- Busca da cidade com insertion sort e busca binária, escritos à mão

## Tecnologias

| Camada | Escolha |
|---|---|
| Linguagem | Python 3 |
| Requisições | `requests` |
| Gráfico | `matplotlib` |
| Dados | API Open-Meteo, sem chave de acesso |

## Como executar

```bash
git clone https://github.com/maria-brito15/weather-python.git
cd weather-python
```

```bash
python -m venv venv
source venv/bin/activate   # no Windows: venv\Scripts\activate
pip install requests matplotlib
python api.py
```

Cidades disponíveis: Lisbon, London, New York, Tokyo, São Paulo, Paris e Sydney.

## Estrutura do projeto

```
api.py     # programa principal, cidades e temperatura atual
table.py   # tabela dos últimos 7 dias e CSV
graph.py   # gráfico de temperatura
```

---

Desenvolvido por [Maria Brito](https://mariabdev.netlify.app/)
