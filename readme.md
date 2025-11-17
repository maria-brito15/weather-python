# Projeto Python: Análise de Clima 🌦️

Este é o meu primeiro projeto em Python, criado como um ponto de partida na minha jornada para aprender inteligência artificial e ciência de dados. Estou animado para mergulhar nesse universo e este projeto é o meu primeiro "Hello, World\!" no mundo dos dados.

O objetivo deste projeto é consultar dados meteorológicos de diversas cidades, exibir as informações atuais, e gerar uma análise dos últimos 7 dias, incluindo uma tabela de dados e um gráfico de temperatura.

## 🚀 Funcionalidades Principais

  * **Consulta de Cidades:** O sistema possui uma lista de cidades globais (Lisboa, Londres, Nova Iorque, Tóquio, etc.).
  * **Busca Eficiente:** Utiliza **Busca Binária** (após ordenar com **Insertion Sort**) para encontrar a cidade digitada pelo usuário de forma rápida.
  * **Clima Atual:** Busca e exibe a temperatura atual da cidade selecionada usando a [API Open-Meteo](https://open-meteo.com/).
  * **Relatório de 7 Dias:**
      * Exibe uma **tabela formatada** no console com as temperaturas mínima, média e máxima dos últimos 7 dias.
      * Calcula e exibe estatísticas do período (média geral, máxima absoluta e mínima absoluta).
  * **Exportação para CSV:** Permite que o usuário exporte a tabela de 7 dias e as estatísticas para um arquivo `.csv` na pasta `temps/`.
  * **Visualização de Dados:** Gera e exibe um **gráfico de linha** (usando `matplotlib`) que mostra a variação da temperatura horária nos últimos 7 dias.

## 🛠️ Conceitos e Tecnologias Utilizadas

Este projeto foi uma oportunidade para praticar vários conceitos fundamentais de Python e ciência de dados:

  * **Consumo de API:** Uso da biblioteca `requests` para fazer chamadas HTTP à API Open-Meteo.
  * **Manipulação de Dados:** Parsing de dados no formato JSON.
  * **Estrutura de Dados:** Uso de dicionários e listas para armazenar e gerenciar os dados das cidades.
  * **Algoritmos:** Implementação de algoritmos de ordenação (**Insertion Sort**) e busca (**Binary Search**).
  * **Manipulação de Arquivos:** Criação de diretórios (`os`) e escrita de arquivos (`csv`).
  * **Visualização de Dados:** Geração de gráficos com a biblioteca `matplotlib`.
  * **Programação Modular:** O código é organizado em três arquivos para separar responsabilidades:
      * `api.py`: Lógica principal, interação com o usuário e gerenciamento das cidades.
      * `table.py`: Funções para buscar, processar e exibir os dados em tabela (console e CSV).
      * `graph.py`: Funções para buscar e plotar o gráfico de temperatura.

## 🏁 Como Usar

Para executar este projeto, siga os passos abaixo.

### 1\. Pré-requisitos

Você precisará ter o Python 3 instalado.

### 2\. Instalação

1.  Clone este repositório:

    ```bash
    git clone [URL-DO-SEU-REPOSITORIO-AQUI]
    cd [NOME-DO-SEU-REPOSITORIO]
    ```

2.  Crie um ambiente virtual (recomendado):

    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```

3.  Instale as dependências. (Você pode criar um arquivo `requirements.txt` com o conteúdo abaixo e depois rodar `pip install -r requirements.txt`).

    **requirements.txt:**

    ```
    requests
    matplotlib
    ```

### 3\. Execução

Rode o arquivo principal `api.py`:

```bash
python api.py
```

O programa irá solicitar:

1.  **Nome da Cidade:** Digite o nome de uma das cidades pré-carregadas (ex: "London", "São Paulo", "Tokyo").
2.  **Exportar para CSV? (s/n):** Responda `s` para salvar o relatório em CSV.
3.  **Abrir gráfico do clima? (s/n):** Responda `s` para exibir o gráfico de temperatura.

---