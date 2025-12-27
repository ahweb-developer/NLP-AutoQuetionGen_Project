# from flask import Flask, render_template, request, jsonify
# from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
# import PyPDF2
# import torch

# app = Flask(__name__)

# # ---------------- MODEL CONFIG ----------------
# # Using a slightly larger/better model if available, otherwise stick to valhalla
# MODEL_NAME = "valhalla/t5-small-e2e-qg"

# print("Loading model... Please wait")
# tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
# model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
# print("Model loaded successfully")

# # ---------------- PDF TEXT EXTRACTION ----------------
# def extract_text_from_pdf(file_storage):
#     text = ""
#     try:
#         reader = PyPDF2.PdfReader(file_storage)
#         for page in reader.pages:
#             page_text = page.extract_text()
#             if page_text:
#                 text += page_text + "\n"
#     except Exception as e:
#         print("PDF Error:", e)
#     return text

# # ---------------- ROUTES ----------------
# @app.route('/')
# def home():
#     # Ensure you have the index.html file in a 'templates' folder
#     return render_template('index.html')


# @app.route('/generate', methods=['POST'])
# def generate_questions():
#     input_text = request.form.get('text_input', '').strip()
#     uploaded_file = request.files.get('file_input')
    
#     # Get number of questions requested
#     try:
#         num_questions = int(request.form.get('num_questions', 1))
#     except ValueError:
#         num_questions = 1

#     # Handle file upload or text input
#     if uploaded_file and uploaded_file.filename != '':
#         if uploaded_file.filename.endswith('.pdf'):
#             input_text = extract_text_from_pdf(uploaded_file)
#         elif uploaded_file.filename.endswith('.txt'):
#             input_text = uploaded_file.read().decode('utf-8')

#     if not input_text:
#         return jsonify({'error': 'No text provided'})

#     # Prepare prompt
#     prompt = "generate questions: " + input_text

#     # Tokenize
#     input_ids = tokenizer.encode(
#         prompt,
#         return_tensors="pt",
#         max_length=512,
#         truncation=True
#     )

#     # ---------------- GENERATE QUESTIONS ----------------
#     # FIXES APPLIED HERE:
#     outputs = model.generate(
#         input_ids,
#         max_length=32,          # Reduced from 64 to keep questions concise
#         num_return_sequences=num_questions, 
#         do_sample=True,
#         top_k=50,              # Adds variety
#         top_p=0.95,            # Nucleus sampling for better quality
#         temperature=0.7,       # Slightly reduced randomness for coherence
#         repetition_penalty=1.2,# Reduced from 2.0 (High penalty makes sentences long/weird)
#         length_penalty=0.6,    # Values < 1.0 encourage shorter sequences
#         no_repeat_ngram_size=2
#     )

#     # ---------------- CLEAN OUTPUT ----------------
#     questions = []
#     seen = set()
    
#     for out in outputs:
#         decoded = tokenizer.decode(out, skip_special_tokens=True)
        
#         # Sometimes model generates multiple parts split by <sep>
#         parts = decoded.split("<sep>")
        
#         for q in parts:
#             q_clean = q.replace("<hl>", "").strip()
            
#             # Basic validation to ensure it looks like a question
#             if len(q_clean) > 5 and q_clean not in seen:
#                 seen.add(q_clean)
#                 questions.append(q_clean)
                
#             # Stop immediately if we have enough questions
#             if len(questions) >= num_questions:
#                 break
        
#         if len(questions) >= num_questions:
#             break

#     # Final safeguard: Ensure we return exactly the amount requested (or less if not enough generated)
#     return jsonify({'questions': questions[:num_questions]})


# # ---------------- RUN APP ----------------
# if __name__ == '__main__':
#     app.run(debug=True)

# ====================================================================secondary snippet====================================================================
from flask import Flask, render_template, request, jsonify
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import PyPDF2
import torch

app = Flask(__name__,template_folder='.')

# ---------------- MODEL CONFIG ----------------
# Using a slightly larger/better model if available, otherwise stick to valhalla
MODEL_NAME = "valhalla/t5-small-e2e-qg"

print("Loading model... Please wait")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
print("Model loaded successfully")

# ---------------- PDF TEXT EXTRACTION ----------------
def extract_text_from_pdf(file_storage):
    text = ""
    try:
        reader = PyPDF2.PdfReader(file_storage)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        print("PDF Error:", e)
    return text

# ---------------- ROUTES ----------------
@app.route('/')
def home():
    # Ensure you have the index.html file in a 'templates' folder
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate_questions():
    input_text = request.form.get('text_input', '').strip()
    uploaded_file = request.files.get('file_input')
    
    # Get number of questions requested
    try:
        num_questions = int(request.form.get('num_questions', 1))
    except ValueError:
        num_questions = 1

    # Handle file upload or text input
    if uploaded_file and uploaded_file.filename != '':
        if uploaded_file.filename.endswith('.pdf'):
            input_text = extract_text_from_pdf(uploaded_file)
        elif uploaded_file.filename.endswith('.txt'):
            input_text = uploaded_file.read().decode('utf-8')

    if not input_text:
        return jsonify({'error': 'No text provided'})

    # Prepare prompt
    prompt = "generate questions: " + input_text

    # Tokenize
    input_ids = tokenizer.encode(
        prompt,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    # ---------------- GENERATE QUESTIONS ----------------
    # FIXES APPLIED HERE:
    outputs = model.generate(
        input_ids,
        max_length=64,         # Increased to 64 so questions finish properly
        num_return_sequences=num_questions, 
        do_sample=True,
        top_k=50,             
        top_p=0.95,           
        temperature=0.7,       
        repetition_penalty=1.2,
        early_stopping=True,   # Ensure model stops when sentence is done
        no_repeat_ngram_size=2
    )

    # ---------------- CLEAN OUTPUT ----------------
    questions = []
    seen = set()
    
    for out in outputs:
        decoded = tokenizer.decode(out, skip_special_tokens=True)
        
        # Sometimes model generates multiple parts split by <sep>
        parts = decoded.split("<sep>")
        
        for q in parts:
            q_clean = q.replace("<hl>", "").strip()
            
            # Basic validation to ensure it looks like a question
            if len(q_clean) > 5 and q_clean not in seen:
                seen.add(q_clean)
                questions.append(q_clean)
                
            # Stop immediately if we have enough questions
            if len(questions) >= num_questions:
                break
        
        if len(questions) >= num_questions:
            break

    # Final safeguard: Ensure we return exactly the amount requested (or less if not enough generated)
    return jsonify({'questions': questions[:num_questions]})


# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)