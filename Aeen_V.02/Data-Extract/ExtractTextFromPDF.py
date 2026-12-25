import fitz  # PyMuPDF
import os
from TextPreprocessor import TextPreprocessor

# ایجاد پوشه برای ذخیره متن‌های استخراج‌شده
output_dir = "extracted_text"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# بارگذاری پیش‌پردازشگر متن
preprocessor = TextPreprocessor()

# مسیر فایل PDF
pdf_path = "AeenNameh.pdf"  # نام فایل PDF شما

# باز کردن PDF
doc = fitz.open(pdf_path)

# استخراج متن از هر صفحه و ذخیره به‌صورت فایل جداگانه
for page_num in range(doc.page_count):
    page = doc.load_page(page_num)
    text = page.get_text("text")
    
    # نرمال‌سازی متن
    processed_text = preprocessor.preprocess(text)
    
    # ذخیره متن در فایل
    output_file = os.path.join(output_dir, f"page_{page_num + 1}.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(processed_text)

print(f"متن از {doc.page_count} صفحه استخراج و در پوشه {output_dir} ذخیره شد.")
doc.close()
