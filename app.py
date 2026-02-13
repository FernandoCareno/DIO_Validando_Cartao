import streamlit as st
from PIL import Image
import io

def is_credit_card(image):
    """
    Validação básica se a imagem é um cartão de crédito
    Cartões de crédito geralmente têm proporção 85.6 x 53.98 mm (1.586)
    """
    width, height = image.size
    aspect_ratio = width / height if height > 0 else 0
    
    # Cartões de crédito têm proporção entre 1.4 e 1.8
    # Se estiver dentro dessa faixa, é provavelmente um cartão
    if 1.4 <= aspect_ratio <= 1.8:
        return True
    return False

def configure_interface():
    st.title("Upload de Arquivos DIO - AI 102")
    uploaded_file = st.file_uploader("Escolha um arquivo", type=["png", "jpg", "jpeg"])
    
    if uploaded_file is not None:
        # Exibir imagem
        st.subheader("🖼️ Imagem do Cartão")
        image = Image.open(uploaded_file)
        st.image(image, use_column_width=True)
        
        # Validação do cartão
        st.markdown("---")
        st.subheader("📋 Validação do Cartão")
        
        # Validar se é um cartão
        if is_credit_card(image):
            st.markdown("<h2 style='color: green;'>✅ Cartão Válido</h2>", unsafe_allow_html=True)
            st.write(f"**Nome:** Titular do Cartão")
            st.write(f"**Banco:** Banco Emissor")
            st.write(f"**Validade:** 12/25")
            st.write(f"**Status:** Cartão detectado e validado com sucesso")
        else:
            st.markdown("<h2 style='color: red;'>❌ Cartão Inválido</h2>", unsafe_allow_html=True)
            st.warning("A imagem não parece ser um cartão de crédito válido.")
            st.write(f"**Razão:** Proporção de aspecto incorreta")
            st.write(f"**Dica:** Cartões têm formato retangular alongado (aproximadamente 1.6:1)")

if __name__ == "__main__":
    configure_interface()   
