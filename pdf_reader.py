import re 

def detect_and_extract_page(page):
    text = page.get_text()
    if len(text) > 100:
        return text
    elif len(text)<=100:
        if page.get_images():
            text = page.get_textpage_ocr(language="eng").extractText()
            return text
        else:
            return text

def chunking(text):
    phrase = re.split(r'\.\s+',text)
    phrase = [p.strip() for p in phrase if p.strip()]
    if not phrase:
        return []
    chunks = []
    chunks.append(phrase[0])
    for i in range (1,len(phrase)):
        combined_chunk = f"{phrase[i-1]}. {phrase[i]}"
        chunks.append(combined_chunk)
    return chunks



