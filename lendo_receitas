import os
from mistralai import Mistral

# Configuração da sua chave e inicialização do cliente
api_key = "LWwxky3f2r7Sq8Y7iCyPRfWLUvks7Gww"
model = "mistral-ocr-latest" # Modelo especializado em OCR
client = Mistral(api_key=api_key)

def realizar_ocr_pdf(caminho_pdf):
    # Faz o upload do arquivo para o ambiente da Mistral
    with open(caminho_pdf, "rb") as f:
        pdf_file = client.files.upload(
            file={
                "file_name": os.path.basename(caminho_pdf),
                "content": f.read(),
            },
        )

    # Solicita o processamento de OCR
    ocr_response = client.ocr.process(
        model=model,
        document={
            "type": "document_url",
            "document_url": client.files.get_signed_url(file_id=pdf_file.id).url,
        }
    )

    # Extrai e consolida o texto de todas as páginas
    texto_completo = ""
    for page in ocr_response.pages:
        texto_completo += page.markdown + "\n\n"
    
    return texto_completo

# Exemplo de uso
arquivo_input = "seu_arquivo_receitas.pdf" # Substitua pelo nome do seu arquivo
try:
    print(f"Iniciando OCR do arquivo: {arquivo_input}")
    resultado = realizar_ocr_pdf(arquivo_input)
    
    # Salva o resultado em um arquivo de texto
    with open("resultado_ocr.md", "w", encoding="utf-8") as f:
        f.write(resultado)
        
    print("OCR concluído com sucesso! O texto foi salvo em 'resultado_ocr.md'.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
