# Import the necessary modules from the transformers library.
from transformers import pipeline

# Step 1: Load the GPT-2 model.
# The 'pipeline' function makes it easy to use a pre-trained model for a specific task.
# We specify 'text-generation' and the model name 'gpt2'.
print("Loading GPT-2 model... This may take a moment.")
generator = pipeline('text-generation', model='gpt2')
print("Model loaded successfully!")

# Step 2: Get user input for the story prompt.
topic = input("\nEnter a topic or a few keywords for your story: ")

# Step 3: Generate the story.
# We create a prompt that guides the model to write a story based on the user's topic.
# The 'max_length' parameter controls the story's length.
# A length of around 200-250 tokens often results in 3-4 paragraphs.
# 'num_return_sequences' generates multiple options, but here we just need one.
# 'no_repeat_ngram_size=2' helps prevent the model from repeating itself.
print("\nGenerating your story...")
generated_story = generator(
    "In a world of magic, a young wizard...",
    max_new_tokens=250, # Use max_new_tokens instead
    truncation=True, # Explicitly activate truncation
    num_return_sequences=1,
)
# The output is a list of dictionaries. We extract the text from the first item.
story_text = generated_story[0]['generated_text']

# The generated story includes the initial prompt. Let's clean that up.
# We split the text at the prompt and take the rest.
cleaned_story = story_text.replace(f"In a world of {topic}, ", "").strip()

# Print the generated story to the console.
print("\n📝 Your Generated Story:\n")
print(cleaned_story)

# Step 4: Ask the user to save the story.
save_option = input("\nDo you want to save this story to a text file? (yes/no): ").lower()

if save_option == 'yes':
    # Prompt for a filename.
    file_name = input("Enter a filename (e.g., my_story.txt): ")

    # Use a 'try-except' block for robust file handling.
    try:
        # The 'with open(...)' syntax ensures the file is automatically closed.
        # 'w' mode means we open the file for writing (and will overwrite if it exists).
        with open(file_name, 'w', encoding='utf-8') as file:
            file.write("Topic: " + topic + "\n\n")
            file.write(cleaned_story)
        print(f"✅ Story saved successfully as '{file_name}'!")
    except IOError as e:
        print(f"❌ Error saving file: {e}")
else:
    print("Story not saved. Goodbye! 👋")