import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import pandas as pd
import os

def extract_table_from_pdf(pdf_path, output_excel_path):
    try:
        pytesseract.pytesseract.tesseract_cmd = r'C:\Users\egerm\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
        # Open the PDF file
        pdf_document = fitz.open(pdf_path)
        
        # Process the first page (modify for multiple pages if needed)
        page = pdf_document[1]

        # Convert PDF page to image
        pix = page.get_pixmap(dpi=300)  # High DPI for better OCR accuracy
        img_path = "temp_image.png"
        pix.save(img_path)
        
        # Open the image with Pillow
        img = Image.open(img_path)
        
        # Perform OCR using pytesseract
        # Configure tesseract to look for a data table
        custom_config = r'--oem 3 --psm 6'  # psm 6 assumes a single uniform block of text
        text = pytesseract.image_to_string(img, config=custom_config)
        
        # Process the text into a table
        lines = text.split('\n')
        table_data = [line.split() for line in lines if line.strip()]
        
        # Convert to pandas DataFrame
        df = pd.DataFrame(table_data)
        
        # Clean up temporary image
        os.remove(img_path)
        
        # Save to Excel file
        df.to_excel(output_excel_path, index=False, engine='openpyxl')
        print(f"Table saved to {output_excel_path}")
        
        # Close PDF document
        pdf_document.close()
        
        return df
    
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None

# Example usage
if __name__ == "__main__":
    # Replace with your PDF file path
    pdf_file = r'C:\Users\egerm\Downloads\L 06 - 06-11.pdf'
    
    # Specify output Excel file
    output_file = r'C:\Users\egerm\Downloads\L 06 - 06-11.xlsx'
    
    # Extract the table
    result = extract_table_from_pdf(pdf_file, output_file)
    
    if result is not None:
        print("Extracted table:")
        print(result)