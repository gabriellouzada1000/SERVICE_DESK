import streamlit as st
import json
import os
from datetime import datetime

ARQUIVO = "data/chamados.json"
os.makedirs("data", exist_ok=True)

# =========================
# FUNÇÕES
# =========================
def carregar_chamados():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def salvar_chamados(chamados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(chamados, f, indent=4, ensure_ascii=False)

# =========================
# APP
# =========================
st.set_page_config(page_title="PSA Service Desk", layout="wide")

st.title("💼 PSA Service Desk System")

menu = st.sidebar.selectbox("Menu", [
    "Criar Chamado",
    "Listar Chamados",
    "Atualizar Status",
    "Relatório"
])

chamados = carregar_chamados()

# =========================
# CRIAR CHAMADO
# =========================
if menu == "Criar Chamado":
    st.header("📌 Novo Chamado")

    titulo = st.text_input("Título")
    descricao = st.text_area("Descrição")
    prioridade = st.selectbox("Prioridade", ["Baixa", "Média", "Alta"])

    if st.button("Criar"):
        chamado = {
            "id": len(chamados) + 1,
            "titulo": titulo,
            "descricao": descricao,
            "prioridade": prioridade,
            "status": "Aberto",
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        }

        chamados.append(chamado)
        salvar_chamados(chamados)

        st.success("✅ Chamado criado com sucesso!")

# =========================
# LISTAR CHAMADOS
# =========================
elif menu == "Listar Chamados":
    st.header("📋 Chamados")

    if not chamados:
        st.warning("Nenhum chamado encontrado.")
    else:
        for c in chamados:
            with st.expander(f"#{c['id']} - {c['titulo']}"):
                st.write(f"**Descrição:** {c['descricao']}")
                st.write(f"**Prioridade:** {c['prioridade']}")
                st.write(f"**Status:** {c['status']}")
                st.write(f"**Data:** {c['data']}")

# =========================
# ATUALIZAR STATUS
# =========================
elif menu == "Atualizar Status":
    st.header("🔄 Atualizar Chamado")

    if chamados:
        ids = [c["id"] for c in chamados]
        id_escolhido = st.selectbox("Escolha o ID", ids)

        novo_status = st.selectbox("Novo Status", ["Aberto", "Em andamento", "Fechado"])

        if st.button("Atualizar"):
            for c in chamados:
                if c["id"] == id_escolhido:
                    c["status"] = novo_status
                    salvar_chamados(chamados)
                    st.success("✅ Status atualizado!")
                    break
    else:
        st.warning("Nenhum chamado disponível.")

# =========================
# RELATÓRIO
# =========================
elif menu == "Relatório":
    st.header("📊 Relatório")

    total = len(chamados)
    abertos = sum(1 for c in chamados if c["status"] == "Aberto")
    andamento = sum(1 for c in chamados if c["status"] == "Em andamento")
    fechados = sum(1 for c in chamados if c["status"] == "Fechado")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total", total)
    col2.metric("Abertos", abertos)
    col3.metric("Em andamento", andamento)
    col4.metric("Fechados", fechados)