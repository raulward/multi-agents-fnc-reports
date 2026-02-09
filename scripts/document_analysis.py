# from langchain_community.document_loaders import PDFPlumberLoader

# from pdfplumber import PDF

# from pathlib import Path

# import pprint

# files = Path("./data/documents/raw").glob("*.pdf")

# def read_pdfs(file_path) -> None:
#     if files is not None:
#         for file in files:
#             print(file.name)
#             try:
#                 loader = PDFPlumberLoader(
#                     file_path=file
#                 )
#                 docs = loader.load()
#                 for doc in docs:
#                     pprint.pprint(doc.metadata)
#             except Exception as e:
#                 print(f"Error: {e}")





# if __name__ == "__main__":
#     read_pdfs(files)


from langchain_community.document_loaders import PDFPlumberLoader
from pathlib import Path

# Define o diretório (mesmo das suas tentativas anteriores)
docs_path = Path("./data/documents/raw")
pdf_files = list(docs_path.glob("*.pdf"))

def analisar_estrutura_langchain(files):
    print(f"📂 Encontrados {len(files)} arquivos PDF.\n")

    for file_path in files:
        print(f"--- Analisando: {file_path.name} ---")
        
        try:
            # 1. Instancia o Loader com o caminho do arquivo (convertido para string)
            loader = PDFPlumberLoader(str(file_path))
            
            # 2. Carrega os documentos (Cada página vira um objeto 'Document')
            documents = loader.load()
            
            print(f"✅ Carregamento com sucesso via PDFPlumberLoader")
            print(f"📄 Total de 'Documents' (Páginas) gerados: {len(documents)}")
            
            # 3. Analisa a estrutura do primeiro e último documento (página)
            if documents:
                first_page = documents[0]
                
                # Exibir Metadados (Estrutura extraída)
                print(f"\n   [Metadados da Pág 1]: {first_page.metadata}")
                
                # Avaliar densidade de texto
                
                char_count = len(first_page.page_content)
                print(f"   [Conteúdo da Pág 1]: {char_count} caracteres extraídos.")
                
                # Mostra um snippet para ver se o texto está limpo
                snippet = first_page.page_content[:150].replace('\n', ' ')
                print(f"   [Snippet]: \"{snippet}...\"\n")
            else:
                print("⚠️ O arquivo foi carregado, mas nenhum documento foi gerado (PDF vazio ou imagem?).\n")
                
        except Exception as e:
            print(f"❌ Erro ao carregar {file_path.name}: {e}\n")

# Executa a função
if __name__ == "__main__":
    analisar_estrutura_langchain(pdf_files)