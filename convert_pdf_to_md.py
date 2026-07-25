import os
import fitz  # PyMuPDF
import sys

def convert_pdf_to_md(pdf_path, md_path):
    """
    Converts a PDF file to a Markdown (.md) file using PyMuPDF (fitz).
    Preserves page structures and basic formatting.
    """
    if not os.path.exists(pdf_path):
        print(f"Error: Source PDF file not found at {pdf_path}")
        return False
        
    print(f"Opening PDF: {pdf_path}")
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF: {e}")
        return False
        
    total_pages = len(doc)
    print(f"Total pages to convert: {total_pages}")
    
    markdown_content = []
    
    # Document title block
    pdf_filename = os.path.basename(pdf_path)
    markdown_content.append(f"# Manual: {pdf_filename}\n")
    markdown_content.append(f"*Converted automatically from PDF to Markdown.*\n\n---\n")
    
    for page_num in range(total_pages):
        sys.stdout.write(f"\rConverting page {page_num + 1}/{total_pages}...")
        sys.stdout.flush()
        
        # Extract page text
        page = doc[page_num]
        text = page.get_text("text")
        
        # Add page header anchor
        markdown_content.append(f"\n## Page {page_num + 1}\n\n")
        
        # Process lines and clean up basic things
        lines = text.split("\n")
        cleaned_lines = []
        for line in lines:
            cleaned_line = line.strip()
            
            # Skip empty lines to avoid huge gaps, but keep structural layout
            if not cleaned_line:
                continue
                
            # Basic markdown list conversion if line starts with bullet characters
            if cleaned_line.startswith(("•", "·", "-", "*")) and len(cleaned_line) > 1:
                # Remove the bullet and make it a clean md list item
                bullet_content = cleaned_line[1:].strip()
                cleaned_lines.append(f"* {bullet_content}")
            else:
                cleaned_lines.append(cleaned_line)
        
        # Join lines with double return to preserve block reading or simple return
        # Using simple return to keep table-of-contents alignment, but double return for paragraphs.
        # Let's join with single newline but double newline if the line is short or seems to end a paragraph.
        page_md = "\n".join(cleaned_lines)
        markdown_content.append(page_md)
        markdown_content.append("\n\n---\n")
        
    print("\nWriting Markdown file...")
    try:
        with open(md_path, "w", encoding="utf-8") as md_file:
            md_file.write("".join(markdown_content))
        print(f"Success! Markdown saved to {md_path}")
        return True
    except Exception as e:
        print(f"Error writing markdown file: {e}")
        return False

if __name__ == "__main__":
    # Define default paths relative to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    default_pdf = os.path.join(script_dir, "instek-gpt-9800-series-user-manual.pdf")
    default_md = os.path.join(script_dir, "instek-gpt-9800-series-user-manual.md")
    
    # Allow custom CLI arguments
    pdf_input = sys.argv[1] if len(sys.argv) > 1 else default_pdf
    md_output = sys.argv[2] if len(sys.argv) > 2 else default_md
    
    convert_pdf_to_md(pdf_input, md_output)
