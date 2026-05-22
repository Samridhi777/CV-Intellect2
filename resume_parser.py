import PyPDF2
import docx
import re

import PyPDF2
import docx
import re

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

    

def extract_text_from_docx(file):
    doc=docx.Document(file)
    text="" 
    for para in doc.paragraph:
        text+=para.text+"\n"
        return text
    


import re

def extract_name(resume_text):
    # A simple regular expression to extract a name based on common patterns (First Last or First Middle Last)
    name_pattern = re.compile(r'([A-Z][a-z]+(?: [A-Z][a-z]+){1,2})')
    name_match = name_pattern.search(resume_text)
    
    if name_match:
        return name_match.group(0)
    return "Name not found"

def extract_email(resume_text):
    # Regular expression for extracting email addresses
    email_pattern = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
    email_match = email_pattern.search(resume_text)
    
    if email_match:
        return email_match.group(0)
    return "Email not found"

def extract_hobbies(resume_text):
    # Example of how you might extract hobbies from a resume text
    # Assuming hobbies are listed as a bullet point or in a line like "Hobbies: ..."
    hobbies_pattern = re.compile(r'(?:Hobbies|Interests|Skills)\s*[:\-]?\s*(.*)', re.IGNORECASE)
    hobbies_match = hobbies_pattern.search(resume_text)
    
    if hobbies_match:
        return hobbies_match.group(1).split(",")  # Assumes hobbies are comma-separated
    return "Hobbies not found"

    

def extract_skills(text):
    skills_keywords=[
        'python','java','c++','javascript','react','node.js','sql','mongodb','docker','numpy','pandas'
    ]
    found_skills=set()
    for word in skills_keywords:
        if re.search(r'\b' + re.escape(word) + r'\b',text,re.IGNORECASE):
            found_skills.add(word.lower())
    return list(found_skills)
