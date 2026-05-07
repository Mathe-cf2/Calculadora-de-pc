import streamlit as st

st.sidebar.title("Math CF")
st.sidebar.info("Monte seu setup ideal")
st.image("pc.imagem.png", use_container_width=True)

tipo_pc = st.sidebar.selectbox(
    "Tipo de Setup",
    ["Gamer", "Trabalho", "Streaming"]
)


gasto = st.number_input("Digite o valor disponível para a montagem do computador:")
st.sidebar.metric("Orçamento", f"R$ {gasto}")
st.info("Digite o valor de cada peça do computador")
processador = st.number_input("Processador:")
memoria_ram = st.number_input("Memoria ram:")
placa_mae = st.number_input("Placa mãe:")
fonte = st.number_input("Fonte de energia:")
gabinete = st.number_input("Gabinet:")
refrigeracao = st.number_input("Refrigeração:")
ssd_hd = st.number_input("SDD / HD:")
placa_de_video = st.number_input("Placa de video:")
fans_coolers_extras = st.number_input("Fans:")
monitor = st.number_input("Monitor:")
perifericos = st.number_input("Periféricos:")

valor_total = (
        processador + memoria_ram + placa_mae + fonte + gabinete +
        refrigeracao + ssd_hd + placa_de_video + fans_coolers_extras +
        monitor + perifericos
    )

valor_faltante = valor_total - gasto

if gasto > 0:
    porcentagem = int((valor_total / gasto) * 100)
    st.progress(min(porcentagem, 100))

if st.button("Resolver"):
    

    st.info(f"O valor total do produtor foi {valor_total}")
    
    if gasto >= valor_total:
     st.success(f"Você irá gastar {valor_total}.")
     st.balloons()
    else:
     st.error(f"Você nao tem dinheiro suficiente, faltam {valor_faltante} 😒")

     