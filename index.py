import streamlit as st

# Título do aplicativo
st.title("Lista de Tarefas")

# Inicializa a lista na memória se ela não existir
if "tarefas" not in st.session_state:
    st.session_state.tarefas = []

# Campo para digitação da nova tarefa
nova_tarefa = st.text_input("Digite uma tarefa")

# Botão para adicionar a tarefa
if st.button("Adicionar"):
    if nova_tarefa != "":
        tarefa = {
            "nome": nova_tarefa,
            "concluida": False
        }
        st.session_state.tarefas.append(tarefa)

# Subtítulo da listagem
st.subheader("Minhas tarefas")

# Listagem e controle das tarefas salvas
for i, tarefa in enumerate(st.session_state.tarefas):
    col1, col2 = st.columns([5, 1])
    
    with col1:
        concluida = st.checkbox(
            tarefa["nome"],
            value=tarefa["concluida"],
            key=i
        )
        tarefa["concluida"] = concluida
        
    with col2:
        if st.button("x", key=f"delete{i}"):
            st.session_state.tarefas.pop(i)
            st.rerun()