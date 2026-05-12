from openai import AzureOpenAI
from pypdf import PdfReader

# -----------------------------------
# STEP 1: Azure OpenAI Configuration
# -----------------------------------

client = AzureOpenAI(
    api_key="YOUR_AZURE_OPENAI_API_KEY",
    api_version="2024-02-15-preview",
    azure_endpoint="https://YOUR_RESOURCE_NAME.openai.azure.com/"
)

# IMPORTANT:
# deployment_name = Your Azure model deployment name
deployment_name = "gpt-4o-mini"

# -----------------------------------
# STEP 2: Read PDF
# -----------------------------------

pdf_path = "regulation.pdf"

reader = PdfReader(pdf_path)

pdf_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        pdf_text += text

print("PDF loaded successfully!")
print("----------------------------------")

# -----------------------------------
# STEP 3: Ask User Question
# -----------------------------------

question = input("Ask your question: ")

# -----------------------------------
# STEP 4: Build Prompt
# -----------------------------------

prompt = f"""
You are analyzing a regulation document.

DOCUMENT:
{pdf_text}

Answer ONLY from the document.

QUESTION:
{question}
"""

# -----------------------------------
# STEP 5: Azure OpenAI Call
# -----------------------------------

response = client.chat.completions.create(
    model=deployment_name,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# -----------------------------------
# STEP 6: Print Response
# -----------------------------------

answer = response.choices[0].message.content

print("\nAnswer:")
print(answer)