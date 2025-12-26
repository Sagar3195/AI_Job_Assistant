import fitz #pymupdf 
import os 
from dotenv import load_dotenv 
from groq import Groq


load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a pdf files

    Args:
        pdf_path(str): The path to the PDF file.

    Returns:
        str: The extracted text.
    """

    doc = fitz.open(stream= uploaded_file.read(), filetype= "pdf")
    text = ""
    for page in doc:
        text += page.get_text()

    return text 

def ask_groq(prompt, max_tokens = 500):
    """
    Sends a prompt to the Groq API and returns the respond.

    Args:
        prompt (str): The prompt to send to the Groq API.
        model (str): The model use for the the request.
        temperature (float): The temperature for the response.

    Returns: 
        str: The response from the Groq API.
    """
    client = Groq(api_key = groq_api_key)

    response = client.chat.completions.create(
        model = "openai/gpt-oss-20b",
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature = 0.5,
        max_tokens = max_tokens
    )

    return response.choices[0].message.content



