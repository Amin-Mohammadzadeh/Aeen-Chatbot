import pdfplumber
from hazm import Normalizer
import re
import os  # برای بررسی مسیرها و ایجاد پوشه اگر وجود نداشت

# 1. تعیین مسیر فایل PDF ورودی
input_pdf_path = r"D:\Enigma\Projects\Aeen\Data\Main_data\Regulations -Of-The-Special-Commission-And-The-School-Council.pdf"

# 2. تعیین مسیر و نام فایل خروجی (می‌توانید این را تغییر دهید)
output_directory = r"D:\Enigma\Projects\Aeen\Data\Data_mining\Mine_Second_model\Export"  # مسیر دلخواه شما
output_filename = "cleaned_regulations_2.txt"
output_file_path = os.path.join(output_directory, output_filename)

def extract_text_correctly(pdf_path):
    full_text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"  # اضافه کردن یک خط جدید بین صفحات
    return full_text

def clean_persian_text(text):
    normalizer = Normalizer()
    normalized_text = normalizer.normalize(text)
    cleaned_text = re.sub(r'[^\u0600-\u06FF\s\.\:\,\;\!\%\(\)\d]', ' ', normalized_text)
    cleaned_text = re.sub(r'\s+', cleaned_text).strip()
    return cleaned_text

# استخراج متن
print("در حال استخراج متن از PDF...")
raw_text = extract_text_correctly(input_pdf_path)

# پاک‌سازی متن
print("در حال پاک‌سازی و نرمال‌سازی متن...")
cleaned_text = clean_persian_text(raw_text)

# اطمینان از وجود پوشه مقصد. اگر نباشد، ساخته می‌شود.
os.makedirs(output_directory, exist_ok=True)

# ذخیره متن پاک‌سازی شده در مسیر مشخص شده
with open(output_file_path, "w", encoding="utf-8") as f:
    f.write(cleaned_text)

print(f"✅ متن با موفقیت استخراج شد!")
print(f"📁 فایل خروجی در آدرس زیر ذخیره شد:")
print(f"📍 {os.path.abspath(output_file_path)}")

# نمایش نمونه ای از متن استخراج شده برای بررسی
print("\nنمونه ای از متن استخراج شده:\n")
print(cleaned_text[:500])