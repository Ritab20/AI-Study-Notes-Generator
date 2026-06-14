# 📚 AI Study Notes Generator

An AI-powered web application that helps students quickly generate study materials from PDF documents. Upload a PDF and automatically create summaries, key points, exam questions, and simplified explanations using the FLAN-T5 language model.

---

## 🚀 Features

- 📄 Upload and process PDF files
- 📝 Generate concise summaries
- ⭐ Extract key points
- ❓ Create important exam questions
- 📘 Simplify complex concepts into easy-to-understand language
- 📊 Progress tracking for large PDFs
- 🎯 Supports large study materials through text chunking

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Transformers (Hugging Face)
- FLAN-T5 Small
- PyPDF2

---

## 📂 Project Structure

```text
AI-Study-Notes-Generator/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Study-Notes-Generator.git
cd AI-Study-Notes-Generator
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser at:

```text
http://localhost:8501
```

---

## 📖 How to Use

1. Launch the application.
2. Upload a PDF study material.
3. Preview the extracted text.
4. Choose one of the available options:
   - Generate Full Summary
   - Generate Key Points
   - Generate Exam Questions
   - Explain in Simple Language
5. View the AI-generated output.

---

## 🧠 How It Works

1. The PDF is uploaded and text is extracted using PyPDF2.
2. The extracted text is divided into smaller chunks.
3. Each chunk is processed by the FLAN-T5 model.
4. Outputs from all chunks are combined.
5. A final refinement step generates the complete result.

---

## 📋 Requirements

```txt
streamlit
transformers
torch
PyPDF2
```

---

## 🔮 Future Improvements

- Chat with PDF functionality
- Flashcard generation
- Quiz generation
- PDF highlighting
- Download generated notes
- Better UI/UX design
- Support for larger language models

---

## 📸 Sample Workflow

```text
Upload PDF
      ↓
Extract Text
      ↓
Chunk Large Content
      ↓
Generate AI Output
      ↓
Display Notes / Questions / Summary
```

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Developed as an AI-powered educational tool for students to make studying faster and more efficient.