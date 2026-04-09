import gradio as gr
import requests

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "codellama:7b-instruct"


def generate_code(prompt: str):
    if not prompt.strip():
        return "Please enter a coding request."

    full_prompt = f"""
You are a helpful Python coding assistant.
Write only clean Python code based on the user's request.
Do not include explanations unless necessary.

User request: {prompt}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result.get("response", "No response generated.")
    except Exception as e:
        return f"Error: {str(e)}"


demo = gr.Interface(
    fn=generate_code,
    inputs=gr.Textbox(
        lines=4,
        label="Describe the Python function you want",
        placeholder="Example: Write a Python function that checks if a number is prime."
    ),
    outputs=gr.Textbox(label="Generated Python Code", lines=14),
    title="Local Python Coding Assistant",
    description="This assistant uses Ollama with codellama:7b-instruct to generate Python functions locally."
)

if __name__ == "__main__":
    demo.launch()