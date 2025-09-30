# Dashboard Interativo: Análise de Saúde e Padrões de Sono

Projeto desenvolvido para a disciplina de Estatística, utilizando um conjunto de dados do Kaggle, para criar um dashboard interativo para permitir uma visualização intuitiva dos insights encontrados.

---

## **Índice**

* [Tecnologias Utilizadas](#tecnologias-utilizadas)
* [Fonte dos Dados](#fonte-dos-dados)
* [Metodologia e Decisões Tomadas](#metodologia-e-decisões-tomadas)
    * [1. Análise Exploratória e Tratamento dos Dados](#1-análise-exploratória-e-tratamento-dos-dados)
    * [2. Desenvolvimento do Dashboard](#2-desenvolvimento-do-dashboard)
* [Como Executar o Projeto](#como-executar-o-projeto)
* [Estrutura do Repositório](#estrutura-do-repositório)
* [Autores](#autores)

---

## **Tecnologias Utilizadas**

* **Linguagem:** Python 3.12.7
* **Bibliotecas de Análise:** Pandas, Matplotlib, Seaborn
* **Framework do Dashboard:** Streamlit
* **Biblioteca de Visualização Interativa:** Plotly

---

## **Fonte dos Dados**

* **Sleep Health and Lifestyle Dataset:** [https://www.kaggle.com/datasets/minahilfatima12328/lifestyle-and-sleep-patterns/data](https://www.kaggle.com/datasets/minahilfatima12328/lifestyle-and-sleep-patterns/data)

O dataset contém 374 registros e 13 colunas, incluindo informações demográficas (gênero, idade, ocupação), métricas de saúde (IMC, pressão arterial, frequência cardíaca) e hábitos de vida (duração do sono, qualidade do sono, nível de atividade física, nível de estresse).

---

## **2. Desenvolvimento do Dashboard**

* **Escolha da Ferramenta (Streamlit):** Foi escolhido o Streamlit por sua integração nativa com o Python, permitindo um desenvolvimento ágil de um aplicativo web interativo .

---

## **Como Executar o Projeto**

Para executar este projeto localmente, siga os passos abaixo.

### **Pré-requisitos**

* Python 3.8 ou superior
* Gerenciador de pacotes `pip`

### **Passos de Instalação**

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/steniodocarmo00/dashboard-estatistica.git](https://github.com/steniodocarmo00/dashboard-estatistica.git)
    cd dashboard-estatistica
    ```

2.  **Crie um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    ```
    *No Windows:*
    ```bash
    venv\Scripts\activate
    ```
    *No macOS/Linux:*
    ```bash
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    Crie um arquivo `requirements.txt` com o conteúdo abaixo e depois execute o comando `pip`.

    *Conteúdo do `requirements.txt`:*
    ```
    streamlit
    pandas
    plotly-express
    matplotlib
    seaborn
    ```

    *Comando para instalar:*
    ```bash
    pip install -r requirements.txt
    ```

### **Executando o Dashboard**

Com as dependências instaladas, execute o seguinte comando no seu terminal:

```bash
streamlit run app.py
```
O dashboard será aberto automaticamente em uma nova aba do seu navegador.

### **Estrutura do Repositório**

```
.
├── app.py                  # Código principal do dashboard Streamlit
├── dashboard.csv           # Dataset tratado e limpo
├── analise.ipynb # Notebook com a análise exploratória e tratamento (opcional)
├── requirements.txt        # Lista de dependências Python
└── README.md               # Documentação do projeto
```
### **Dupla**
* Stênio Gabriel
* Maria Ramos