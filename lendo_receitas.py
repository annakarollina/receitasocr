import os
from mistralai import Mistral
from pathlib import Path

# Configuração segura usando variáveis de ambiente
api_key = os.getenv("MISTRAL_API_KEY")
if not api_key:
    raise ValueError("MISTRAL_API_KEY não está configurada. Configure a variável de ambiente.")

model = "mistral-ocr-latest"  # Modelo especializado em OCR
client = Mistral(api_key=api_key)

def realizar_ocr_pdf(caminho_pdf: str) -> str:
    """
    Realiza OCR em um arquivo PDF usando a API Mistral.
    
    Args:
        caminho_pdf (str): Caminho do arquivo PDF
        
    Returns:
        str: Texto extraído em formato Markdown
        
    Raises:
        FileNotFoundError: Se o arquivo não existir
    """
    # Valida se o arquivo existe
    caminho = Path(caminho_pdf)
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_pdf}")
    
    if not caminho.suffix.lower() == ".pdf":
        raise ValueError(f"O arquivo deve ser PDF. Recebido: {caminho.suffix}")
    
    # Faz o upload do arquivo para o ambiente da Mistral
    with open(caminho_pdf, "rb") as f:
        pdf_file = client.files.upload(
            file={
                "file_name": caminho.name,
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
if __name__ == "__main__":
    arquivo_input = "seu_arquivo_receitas.pdf"  # Substitua pelo nome do seu arquivo
    try:
        print(f"Iniciando OCR do arquivo: {arquivo_input}")
        resultado = realizar_ocr_pdf(arquivo_input)
        
        # Salva o resultado em um arquivo de texto
        with open("resultado_ocr.md", "w", encoding="utf-8") as f:
            f.write(resultado)
            
        print("✅ OCR concluído com sucesso! O texto foi salvo em 'resultado_ocr.md'.")
    except FileNotFoundError as e:
        print(f"❌ Arquivo não encontrado: {e}")
    except ValueError as e:
        print(f"❌ Erro de validação: {e}")
    except Exception as e:
        print(f"❌ Ocorreu um erro: {e}")
