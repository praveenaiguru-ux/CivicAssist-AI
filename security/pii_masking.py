import re
def mask_pii(text):
    patterns=[
      (r'(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b', '[EMAIL]'),
      (r'(?<!\d)(?:\+?\d{1,3}[- .]?)?(?:\d[- .]?){9,12}(?!\d)', '[PHONE]'),
      (r'(?i)\b(?:house|h\.no\.?|flat|apartment)\s*(?:no\.?|number)?\s*[:#-]?\s*[\w/-]+', '[ADDRESS]')]
    for p,r in patterns: text=re.sub(p,r,text)
    return re.sub(r'(?i)(my name is)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,2}',r'\1 [PERSON]',text)
