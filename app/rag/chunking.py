from docling.chunking import HybridChunker
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.datamodel.base_models import InputFormat
from typing import List

from pathlib import Path

from app.schemas.schemas import Chunk

class PDFLoader:

    def __init__(self, files: List[Path]):
        self.files = list(files)
        self.chunker = HybridChunker(
            tokenizer="Xenova/gpt-4o",
            max_tokens=1000,
            merge_peers=True
        )
        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=PdfPipelineOptions(
                    do_ocr=False,
                ))
            }
        )
        self.stats = {
            'documentos_processados': 0,
            'total_chunks': 0,
            'errors': 0
        }

    def process(self):
        all_chunks = []
        if not self.files:
            print("⚠️ Lista de arquivos vazia.")
            return []

        for file in self.files:
            print(f"\n{'='*60}")
            print(f"Processando: {file.name}")
            print('='*60)

            try:
                doc = self._read_pdf(str(file))
                print(f"✅ Convertido: tipo={type(doc)}")
                chunks = self._chunk_document(doc, file.stem)
                print(f"✅ Chunks gerados: {len(chunks)}")
                self._validate_structure(chunks, file.stem, doc)
                all_chunks.extend(chunks)
                self.stats['documentos_processados'] += 1
                self.stats['total_chunks'] += len(chunks)

            except Exception as e:
                self.stats['errors'] += 1
                print(f"❌ Erro em {file.name}: {e}")
                continue

        return all_chunks

    def _read_pdf(self, filepath: str):
        """Convert PDF to Docling document"""
        return self.converter.convert(filepath).document


    def _chunk_document(self, doc, doc_name: str) -> List[Chunk]:

        chunks_dockling = list(self.chunker.chunk(doc))
        processed_chunks = []
        for idx, chunk in enumerate(chunks_dockling):
            page_val = 0

            if chunk.meta and chunk.meta.origin:
                page_val = getattr(chunk.meta.origin, 'page_no', 0) or getattr(chunk.meta.origin, 'page', 0)

            chunk = Chunk(
                id=idx,
                text=chunk.text,
                page=page_val,
                metadata={
                    'document': doc_name,
                    'headings': chunk.meta.headings if chunk.meta.headings else [],
                    'type_chunking': 'hybrid',
                }
            )
            processed_chunks.append(chunk)
        return processed_chunks

    def _validate_structure(self, chunks: List[Chunk], doc_name: str, doc_obj):
        print(f"Total de chunks no documento {doc_name}: {len(chunks)}")

        if not chunks:
            print("⚠️ Documento sem chunks. Possíveis causas: PDF sem texto (OCR desligado) ou falha no parsing.")
            return

        sizes = [len(c.text or "") for c in chunks]
        avg = sum(sizes) / len(sizes)

        total_pages = 0
        if doc_obj and hasattr(doc_obj, 'pages'):
            total_pages = len(doc_obj.pages)
        elif chunks:
            total_pages = max([c.page for c in chunks])

        print(f"Tamanho médio: {avg:.0f} chars")
        print(f"Páginas totais: {total_pages}")
        print(f"Tamanho mín/máx: {min(sizes)} / {max(sizes)} chars")

        chunks_with_headers = [c for c in chunks if c.metadata.get("headings")]
        print(f"Chunks com headings: {len(chunks_with_headers)}")

        for i, ch in enumerate(chunks_with_headers[:3], 1):
            headers = ch.metadata.get("headings", [])
            print(f"  {i}. {' > '.join(headers) if headers else '(sem headings)'}")

        preview = (chunks[0].text or "")[:1000].replace("\n", " ")
        print(f"Preview chunk[0]: {preview}...")
        print("Chunks validados ✅")


# --- Bloco Main ---
if __name__ == "__main__":

    # 1. Configuração de Caminho Robusta
    path_to_docs = Path("data/documents/raw")
    if not path_to_docs.exists():
        # Fallback: tenta achar relativo ao script
        path_to_docs = Path(__file__).resolve().parent.parent.parent / "data" / "documents" / "raw"

    print(f"📂 Diretório de busca: {path_to_docs.resolve()}")

    files = list(path_to_docs.glob("*.pdf"))

    if not files:
        print("❌ Nenhum arquivo .pdf encontrado!")
    else:
        print(f"📄 Arquivos encontrados: {len(files)}")

        # Instancia e roda
        loader = PDFLoader(files)
        result_chunks = loader.process()

        print("\n" + "="*40)
        # Verifica se é lista mesmo
        count = len(result_chunks) if isinstance(result_chunks, list) else 0
        print(f"🏁 FIM. Total Global de Chunks: {count}")
        print("="*40)
