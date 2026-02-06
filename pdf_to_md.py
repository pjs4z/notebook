import os
import pathlib
import pymupdf4llm  # The specialized library for LLM extraction

def convert_pdfs_to_markdown(input_dir, output_dir):
    """
    Scans a directory for PDF files and converts them to Markdown
    specifically optimized for LLM ingestion.
    """
    
    # 1. Setup paths using pathlib for cross-platform compatibility
    input_path = pathlib.Path(input_dir)
    output_path = pathlib.Path(output_dir)
    
    # Create output directory if it doesn't exist
    if not output_path.exists():
        output_path.mkdir(parents=True, exist_ok=True)
        print(f"Created output directory: {output_path}")

    # 2. Find all PDF files
    pdf_files = list(input_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in {input_path}")
        return

    print(f"Found {len(pdf_files)} PDF(s) to process...")

    # 3. Process each file
    for pdf_file in pdf_files:
        try:
            print(f"Processing: {pdf_file.name}...")
            
            # --- The Core Conversion Logic ---
            # pymupdf4llm.to_markdown handles the heavy lifting:
            # - It detects columns and reads them in reading order
            # - It converts tables to Markdown format
            # - It preserves headers for semantic chunking later
            md_text = pymupdf4llm.to_markdown(pdf_file)
            
            # 4. Save the result
            # Create a filename with .md extension
            output_filename = pdf_file.stem + ".md"
            output_file_path = output_path / output_filename
            
            # Write with UTF-8 encoding to handle emojis or special characters
            with open(output_file_path, "w", encoding="utf-8") as f:
                f.write(md_text)
                
            print(f"✔ Success! Saved to: {output_file_path}")
            
        except Exception as e:
            print(f"✘ Error processing {pdf_file.name}: {e}")

if __name__ == "__main__":
    # --- Configuration ---
    # You can change these paths to point to your specific folders
    
    # By default, it looks for a folder named 'books' in the same directory as this script
    INPUT_FOLDER = "books" 
    
    # It will output to a folder named 'markdown_output'
    OUTPUT_FOLDER = "markdown_output"
    
    # Create the dummy input folder if it doesn't exist (for testing purposes)
    if not os.path.exists(INPUT_FOLDER):
        os.makedirs(INPUT_FOLDER)
        print(f"Note: Created empty '{INPUT_FOLDER}' directory. Please put your PDFs there.")

    # Run the converter
    convert_pdfs_to_markdown(INPUT_FOLDER, OUTPUT_FOLDER)