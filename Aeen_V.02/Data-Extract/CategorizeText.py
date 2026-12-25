import os
from TextPreprocessor import TextPreprocessor

# مسیر پوشه متن‌های استخراج‌شده
input_dir = "extracted_text"
output_dir = "categorized_text"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# فرض می‌کنیم بخش‌های مختلف در صفحات مشخصی هستند
# این باید بر اساس ساختار PDF شما تنظیم بشه
sections = {
    "forms": range(1, 6),  # صفحات ۱ تا ۵ برای فرم‌ها
    "articles": range(6, 16),  # صفحات ۶ تا ۱۵ برای بندها
    "paragraphs": range(16, 31),  # صفحات ۱۶ تا ۳۰ برای پاراگراف‌ها
}

# بارگذاری پیش‌پردازشگر متن
preprocessor = TextPreprocessor()

# دسته‌بندی متن‌ها
for section_name, page_range in sections.items():
    section_text = []
    for page_num in page_range:
        input_file = os.path.join(input_dir, f"page_{page_num}.txt")
        if os.path.exists(input_file):
            with open(input_file, "r", encoding="utf-8") as f:
                text = f.read()
                section_text.append(text)
    
    # ذخیره متن دسته‌بندی‌شده
    output_file = os.path.join(output_dir, f"{section_name}.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(section_text))

print(f"متن‌ها در پوشه {output_dir} دسته‌بندی شدند.")