# Utility functions

def analyze_ocr_text(text):
    return {'address': '서울시 강남구...', 'summary': '요약 내용'}

def determine_insurance_provider(data):
    return 'HUG' if '채권최고액' in data else 'SGI'