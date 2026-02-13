from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from ultils.Config import config
import streamlit as st


def detect_card_info(card_url):
    try:
        # Validar se as credenciais estão configuradas
        if not config.KEY or not config.ENDPOINT:
            st.error("❌ Credenciais do Azure não configuradas no arquivo .env")
            return None
        
        print(f"[DEBUG] Iniciando análise de: {card_url}")
        
        credential = AzureKeyCredential(config.KEY)
        client = DocumentIntelligenceClient(config.ENDPOINT, credential)
        
        print("[DEBUG] Enviando para Azure Document Intelligence...")
        
        # Análise do cartão
        poller = client.begin_analyze_document(
            "prebuilt-creditcard", 
            AnalyzeDocumentRequest(url_source=card_url)
        )
        
        print("[DEBUG] Aguardando resposta...")
        result = poller.result()
        
        print(f"[DEBUG] Documentos recebidos: {len(result.documents)}")
        
        if not result.documents:
            st.warning("⚠️ Nenhum documento foi analisado")
            return None
        
        # Extrair campos
        fields = result.documents[0].get('fields', {}) if result.documents else {}
        
        card_data = {
            "card_name": fields.get('CardHolderName', {}).get('content'),
            "card_number": fields.get('CardNumber', {}).get('content'),
            "expiration_date": fields.get('ExpirationDate', {}).get('content'),
            "bank_name": fields.get('IssuingBank', {}).get('content'),
        }
        
        print(f"[DEBUG] Dados extraídos: {card_data}")
        return card_data
        
    except Exception as e:
        error_msg = f"Erro na análise: {str(e)[:100]}"
        print(f"[ERROR] {error_msg}")
        st.error(f"❌ {error_msg}")
        return None


