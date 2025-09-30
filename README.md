🪄 GPT-2 Story Generator

This Python script utilizes the Hugging Face Transformers library and the powerful GPT-2 language model to generate creative and coherent short stories based on a topic or keyword provided by the user.

✨ Features

  * Keyword-Driven Storytelling: Generates unique narratives based on a single topic or prompt.
  * Powered by GPT-2: Leverages a state-of-the-art Large Language Model (LLM) for high-quality text generation.
  * Command-Line Interface: Simple and easy-to-use script runnable directly from the terminal.
  * Save to File: Includes an option to save the generated story directly to a text file.

⚙️ Prerequisites

To run this script, you must have Python 3 installed, along with the following Python libraries:

1.  `transformers` (for the GPT-2 model and pipeline)
2.  `torch` (PyTorch, a deep learning dependency for the `transformers` library)

🚀 Installation and Usage

1. Install Dependencies

Open your terminal or command prompt and run the following command to install the necessary libraries:
bash
pip install transformers torch


2. Run the Script

Navigate to the directory where you have saved `storyGenrtaor.py` and execute it:
bash
python storyGenrtaor.py


3. Workflow

The script will guide you through the following steps:
1.  Model Loading: The GPT-2 model will be loaded (this may take a moment the first time).
2.  Prompt Input: You will be asked to enter a topic or a few keywords for your story (e.g., a lonely lighthouse, space adventure, a wizard's pet).
3.  Generation: The model will generate a story and print it to the console.
4.  Save Option: You will be prompted to save the story. If you enter `yes`, you can specify a filename.
