import os
import config
from pdf_processor import PDFProcessor
from translator_engine import TranslatorEngine
from pdf_builder import PDFBuilder

def run_pipeline():
    if not os.path.exists(config.MODEL_DIR) or not os.listdir(config.MODEL_DIR):
        print("Fatal: Local models missing. Run setup_offline.py.")
        return
        
    engine = TranslatorEngine(offline=True)
    processor = PDFProcessor()
    files = [f for f in os.listdir(config.INPUT_DIR) if f.endswith(".pdf")]

    for pdf_file in files:
        print(f"Translating: {pdf_file}")
        try:
            pages = processor.extract_text_with_metadata(os.path.join(config.INPUT_DIR, pdf_file))
            builder = PDFBuilder()
            
# Change this part in main.py
            for i, page in enumerate(pages):
                print(f"  -> Processing page {i + 1} of {len(pages)}...") # ADD THIS LINE
                chunks = processor.chunk_text(page["text"])
                translated = engine.translate_batch(chunks)
                builder.add_content(translated)
                
            builder.save(f"translated_{pdf_file}")
            print(f"Successfully exported {pdf_file}")
        except Exception as e:
            print(f"Error processing {pdf_file}: {e}")

if __name__ == "__main__":
    run_pipeline()
