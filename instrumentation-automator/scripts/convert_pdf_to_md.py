import os
import fitz  # PyMuPDF
import sys

def convert_pdf_to_md(pdf_path, md_path):
    if not os.path.exists(pdf_path):
        print(f"Error: PDF not found: {pdf_path}")
        return False
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF: {e}")
        return False
        
    markdown_content = []
    markdown_content.append(f"# Manual: {os.path.basename(pdf_path)}\n\n")
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text("text")
        markdown_content.append(f"\n## Page {page_num + 1}\n\n")
        lines = text.split("\n")
        cleaned_lines = []
        for line in lines:
            cleaned_line = line.strip()
            if not cleaned_line:
                continue
            if cleaned_line.startswith(("•", "·", "-", "*")) and len(cleaned_line) > 1:
                cleaned_lines.append(f"* {cleaned_line[1:].strip()}")
            else:
                cleaned_lines.append(cleaned_line)
        markdown_content.append("\n".join(cleaned_lines))
        markdown_content.append("\n\n---\n")
        
    try:
        with open(md_path, "w", encoding="utf-8") as md_file:
            md_file.write("".join(markdown_content))
        print("Success")
        return True
    except Exception as e:
        print(f"Error writing markdown: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python convert_pdf_to_md.py <input.pdf> <output.md>")
        sys.exit(1)
    convert_pdf_to_md(sys.argv[1], sys.argv[2])
