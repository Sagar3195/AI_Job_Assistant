🤖Generative AI Job Application Assistant

An Generative AI-powered Job Application Assistant built with Streamlit that helps users analyze job descriptions, optimize resumes, and generate tailored application content using Large Language Models.

🚀 Features

- 📄 Upload and parse resumes (PDF support)

- 🧠 Analyze job descriptions using AI

- ✍️ Generate tailored cover letters and application responses

- 🔍 Extract key skills and requirements from job postings

- ⚡ Fast and interactive UI built with Streamlit

- 🔐 Secure API key management with environment variables


🛠️ Tech Stack

- Frontend / UI

  - Streamlit

- AI & LLM

  - LangChain

  - Groq LLM API

- Document Processing

  - PyMuPDF (PDF parsing)

- Environment & Config

 - python-dotenv

- Web & Data Extraction

 - Apify Client

- Automation / CLI

 - MCP CLI

 📦 Dependencies

The project uses the following Python libraries:
```bash

streamlit
langchain_groq
pymupdf
python-dotenv
apify-client
groq
mcp[cli]

```

🔑 Environment Variables

Create a .env file in the root directory and add your API keys:

```bash
GROQ_API_KEY=your_groq_api_key
APIFY_API_KEY=your_apify_api_key
```

▶️ Running the Application

1. Clone the repository
```bash

git clone https://github.com/your-username/ai-job-assistant.git
cd ai-job-assistant

```
2. Create a virtual environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

```

3. Install dependencies
```bash
pip install -r requirements.txt

```

4. Run the Streamlit app
```bash
streamlit run app.py

```

🧠 How It Works

1. User uploads a resume (PDF)

2. Job description is provided or scraped

3. Text is extracted using PyMuPDF

4. AI processes data using LangChain + Groq

5. Tailored application content is generated

6. Results are displayed interactively in Streamlit


📜 License

This project is licensed under the MIT License.


