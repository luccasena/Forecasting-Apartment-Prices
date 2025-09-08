# Importando as bibliotecas necessárias

import streamlit as st
import numpy as np
import joblib

st.set_page_config(page_title="Previsão de Preço: Apartamentos em João Pessoa", page_icon=":house:", layout="wide")

st.title("🏘️ Previsão de Preço de Apartamentos: João Pessoa - PB")

col1, col2 = st.columns(2)

with col1:

    st.subheader("📈 Métricas do Modelo: Regressão Linear Múltipla")
    st.table({"RMSE": {"Valor":"R$187.825,45"},"Coeficiente de Determinação": {"Valor": "90%"}})
    st.markdown("""
        - O Coeficiente de Determinação (R²) mede quanto da variabilidade dos preços o modelo consegue explicar a partir das variáveis utilizadas. Nesse caso, o modelo explica aproximadamente 90% da variação nos preços dos imóveis, o que indica um bom poder preditivo.

        - O Root Mean Squared Error (RMSE) representa o desvio médio entre os valores reais e as previsões, em termos monetários. Nesse modelo, o erro médio foi de aproximadamente `R$` 187.825. Considerando que o preço médio dos imóveis na base é de `R$` 1.226.217,89, o desvio corresponde a cerca de 15% do valor médio, o que pode ser considerado satisfatório em aplicações do mercado imobiliário.
                
                """)
    
with col2:

    col1, col2 = st.columns(2)

    with col1:
        pass

    with col2:
        st.image("media\joao-pessoa.jpg", caption="João Pessoa", width=430)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    bairro = st.selectbox("1. Selecione o Bairro do Imóvel: ", options=[ "Tambaú", "Manaíra", "Cabo Branco",  "Altiplano", "Bessa", "Estados", "Bancários", "Jaguaribe", "Centro",  "Miramar", "Aeroclube"], placeholder="Ex: Tambaú")

    Area_m2 = st.number_input("2. Digite o metro quadrado:", key="Area_m2", format="%.2f")

    Quartos = st.number_input("3. Digite a quantidade de quartos:", key="Quartos", format="%.0f")    

    Suites = st.number_input("4. Digite a quantidade de suítes:", key="Suites", format="%.0f")   

    Banheiros = st.number_input("5. Digite a quantidade de banheiros:", key="Banheiros", format="%.0f")     

    Vagas = st.number_input("6. Digite a quantidade de vagas:", key="Vagas", format="%.0f")  

    Andar = st.number_input("7. Digite o andar do imóvel:", key="Andar", format="%.0f")                 

with col2:
    Idade = st.number_input("8. Digite a idade do imóvel:", key="Idade", format="%.0f")      

    Condominio_RS = st.number_input("9. Digite o preço do condomínio:", key="Condominio_RS", format="%.2f")   

    Elevador = st.selectbox("10. O imóvel possui elevador?:", options=["Sim", "Não"])    

    Vista_Mar = st.selectbox("11. O imóvel possui vista para o mar?:", options=["Sim", "Não"])      

    Piscina = st.selectbox("12. O imóvel possui piscina?:", options=["Sim", "Não"])     

    Academia = st.selectbox("13. O imóvel possui academia?:", options=["Sim", "Não"])      

    Portaria24h = st.selectbox("14. O imóvel possui portaria 24H?:", options=["Sim", "Não"])    
    
Distancia_Praia_m = st.number_input("15. Distância da praia em metros: ", format="%.0f")       

imovel_info = np.array([bairro,Area_m2,Quartos,Suites,Banheiros,Vagas,Andar,Idade,Condominio_RS,Elevador, Vista_Mar, Piscina, Academia, Portaria24h, Distancia_Praia_m])

st.markdown("---")

if(st.button("Gerar Preço", key="predict_button")):

    if len(imovel_info) == 15:

        linear_regression = joblib.load("machine-learning\modelLR.pkl")
        preprocessor = joblib.load("machine-learning\preprocessor.pkl")   

        imovel_info_transformer = preprocessor.transform([imovel_info])

        prediction = linear_regression.predict(imovel_info_transformer)

        st.markdown(f"""
                    ### Previsão do Modelo de Regressão Linear:
                        R${prediction[0]:.2f}

                    """)
    
    else:

        st.warning("Campos Incompletos! Tente Novamente...")
     
