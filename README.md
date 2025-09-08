# 🏠 Previsão de Preços de Apartamentos em João Pessoa

Este é um projeto experimental desenvolvido como parte dos meus estudos em Ciência de Dados e Machine Learning. O objetivo principal é aplicar técnicas de regressão para prever o preço de apartamentos em João Pessoa, utilizando variáveis essenciais do mercado imobiliário.

## 🧠 Sobre o Projeto

A aplicação combina:
- Um **modelo preditivo de Machine Learning** para estimar preços de apartamentos.
- Uma **interface interativa em Streamlit**, onde o usuário pode inserir informações de um imóvel e obter o valor previsto.

**⚠️ Aviso importante:** Este projeto é educacional e experimental. As previsões geradas não substituem a avaliação de um corretor de imóveis ou especialista do mercado imobiliário.

### 📌 Funcionalidades

- Interface web com Streamlit
- Inserção de dados como localização, metragem, número de quartos, vagas de garagem, suítes etc.
- Previsão do preço estimado do imóvel
- Exibição das métricas de avaliação do modelo

## ⚙️ Tecnologias e Modelos Utilizados
### 📊 Machine Learning

- Algoritmo: **Regressão Linear Múltipla**
- Métricas do modelo:
  - **Coeficiente de Determinação (R²):** 90%
  - **Root Mean Squared Error (RMSE):** R$187.825,45  
  - **Preço médio dos imóveis na base:** R$1.226.217,89
  - **Erro relativo aproximado:** 15% do valor médio

### 📈 Interpretação dos Resultados

- O **Coeficiente de Determinação (R²)** mede quanto da variabilidade dos preços o modelo consegue explicar a partir das variáveis utilizadas. Nesse caso, o modelo explica aproximadamente **90% da variação nos preços**, o que indica um bom poder preditivo.  

- O **Root Mean Squared Error (RMSE)** representa o desvio médio entre os valores reais e as previsões, em termos monetários. O erro médio foi de aproximadamente **R$187.825**, o que corresponde a cerca de **15% do preço médio dos imóveis**.  
Esse nível de erro pode ser considerado **satisfatório** em aplicações do mercado imobiliário, dado que os preços reais sofrem variações por fatores subjetivos (vista, negociação, urgência de venda etc.).

### 🖼️ Imagens da Aplicação

#### 1. Home:
<img src="media/home.png" alt="Home"></img>

#### 2. Preenchimento dos Dados:
<img src="media/dataInput.png" alt="Data Input"></img>

#### 3. Resultado da Previsão:
<img src="media/result.png" alt="Prediction Result"></img>

---

### 💻 Como Executar o Projeto

1. Clone o repositório:

```bash 
git clone https://github.com/luccasena/Forecasting-Apartment-Prices
```

2. Crie o ambiente virtual:

```bash 
py -m venv venv
```

3. Ative o ambiente virtual:

```bash 
venv/Scripts/activate
```
4. Instale as dependências:

```bash 
pip install -r requirements.txt
```

5. Execute a interface web:

```bash 
streamlit run streamlit_app.py
```

