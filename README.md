# 🤖 AI Question Generator

An AI-powered web application that automatically generates quiz-style questions from any text or document. Paste in a paragraph or upload a PDF/TXT file, choose how many questions you want, and let a fine-tuned T5 model do the rest.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Backend-black.svg)
![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-yellow.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## ✨ Features

- **Text or File Input** — Paste raw text directly, or upload a `.pdf` / `.txt` document.
- **Automatic PDF Text Extraction** — Uses `PyPDF2` to pull text out of uploaded PDFs.
- **Configurable Question Count** — Generate anywhere from 1 to 10 questions per request.
- **AI-Powered Generation** — Uses the `valhalla/t5-small-e2e-qg` sequence-to-sequence model to generate end-to-end questions from context.
- **Duplicate Filtering** — Automatically removes repeated or malformed questions from the output.
- **Modern, Responsive UI** — Clean single-page interface built with Tailwind CSS, FontAwesome icons, and smooth animations.
- **Copy to Clipboard** — Instantly copy any generated question with one click.
- **Loading & Error States** — Friendly loading indicator and clear error messages for a smooth user experience.

---

## 🛠️ Tech Stack

| Layer            | Technology                                   |
|-------------------|-----------------------------------------------|
| Backend           | Flask (Python)                                |
| AI Model          | `valhalla/t5-small-e2e-qg` via HuggingFace Transformers |
| PDF Parsing       | PyPDF2                                        |
| ML Framework      | PyTorch                                       |
| Frontend          | HTML5, Tailwind CSS, JavaScript (vanilla)     |
| Icons/Fonts       | FontAwesome, Google Fonts (Inter)             |

---

## 📁 Project Structure

```
ai-question-generator/
│
├── app.py              # Flask backend – model loading, routes, question generation logic
├── index.html           # Frontend UI – single-page app served by Flask
└── README.md             # Project documentation
```

> **Note:** `app.py` currently uses `template_folder='.'`, so `index.html` should sit in the same directory as `app.py`. If you prefer the standard Flask layout, move `index.html` into a `templates/` folder and update `template_folder` accordingly (or simply remove that argument).

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ai-question-generator.git
cd ai-question-generator
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install flask transformers torch PyPDF2
```

> The first time you run the app, the `valhalla/t5-small-e2e-qg` model will be downloaded automatically from HuggingFace and cached locally. This requires an internet connection on first run.

---

## ▶️ Usage

1. Start the Flask server:
   ```bash
   python app.py
   ```
2. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```
3. On the page, either:
   - Paste a paragraph of text into the **Source Text** box, **or**
   - Upload a `.pdf` or `.txt` file using the **Document** uploader.
4. Set the **Quantity** (1–10) of questions you'd like generated.
5. Click **Generate Questions** and view the results, each with a one-click copy button.

---

## 🔌 API Reference

### `POST /generate`

Generates questions from provided text or an uploaded file.

**Request (multipart/form-data):**

| Field           | Type   | Required | Description                                  |
|------------------|--------|----------|-----------------------------------------------|
| `text_input`     | string | Optional* | Raw text to generate questions from          |
| `file_input`     | file   | Optional* | A `.pdf` or `.txt` file to extract text from |
| `num_questions`  | int    | No       | Number of questions to generate (default: 1, max: 10) |

\* Either `text_input` or `file_input` must be provided.

**Success Response:**
```json
{
  "questions": [
    "What is the main topic discussed in the passage?",
    "Why does the author mention...?"
  ]
}
```

**Error Response:**
```json
{
  "error": "No text provided"
}
```

---

## 🧠 How It Works

1. The backend receives text either directly or extracted from an uploaded PDF/TXT file.
2. The text is prefixed with the instruction `"generate questions: "` and tokenized using the model's tokenizer (truncated to 512 tokens).
3. The T5 model generates multiple question sequences using sampling (`top_k`, `top_p`, `temperature`) combined with a repetition penalty to keep results diverse and non-repetitive.
4. Generated sequences are decoded, cleaned (removing special tokens like `<sep>` and `<hl>`), deduplicated, and trimmed to the requested count.
5. The final list of questions is returned as JSON and rendered dynamically in the UI.

---

## 🚧 Known Limitations

- The model has a **512-token input limit** — very long documents will be truncated, and questions will only be based on the portion of text within that limit.
- Because generation uses sampling, output quality and phrasing can vary between runs.
- PDF text extraction quality depends on how the PDF was created (scanned/image-based PDFs will not extract text without OCR).
- `debug=True` is enabled in `app.py` — this should be turned off in production environments.

---

## 🔮 Future Improvements

- Add support for `.docx` file uploads.
- Add OCR support for scanned/image-based PDFs.
- Allow selection of question difficulty or type (e.g., multiple-choice, true/false).
- Add answer generation alongside questions.
- Containerize the app with Docker for easier deployment.
- Add a `requirements.txt` and environment variable-based configuration (e.g., model name, host/port).

---

## 📄 License

This project is licensed under the MIT License — feel free to use, modify, and distribute it.

---

## 🙌 Acknowledgements

- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [valhalla/t5-small-e2e-qg](https://huggingface.co/valhalla/t5-small-e2e-qg) model
- [Tailwind CSS](https://tailwindcss.com/)
- [FontAwesome](https://fontawesome.com/)
