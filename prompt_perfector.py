import os
import google.generativeai as genai
from dotenv import load_dotenv

# --- The Secret Sauce: The Meta-Prompt ---
# This is the prompt that instructs the LLM how to build a *better* prompt.
# It's the core of our automation tool.
META_PROMPT_TEMPLATE = """
You are an expert in prompt engineering for Large Language Models.
Your task is to take a user's raw input and their desired goals, and transform it into a "perfect," detailed, and effective prompt.

A perfect prompt should have the following components:
1.  **Persona:** Assign a role for the LLM to act as (e.g., "Act as a senior software engineer," "You are a world-class chef.").
2.  **Context:** Provide detailed background information about the task and the user's situation. Why is the user asking for this? What is the overall goal?
3.  **Task:** A clear and specific instruction of what the LLM should do. Be very explicit.
4.  **Format:** Define the exact structure of the output (e.g., "Provide the answer in a Markdown table with three columns," "The output should be a JSON object," "Write a Python script.").
5.  **Constraints & Rules:** Specify any boundaries, such as word count, tone of voice (formal, casual), things to avoid, or a specific style to follow.

**User's Raw Input:**
"{user_input}"

**User's High-Level Goals:**
- Desired Output Format: {output_format}
- Key Goal/Audience: {goal_or_audience}

Based on all the information above, please generate the "perfect prompt" now.
Only output the final, perfected prompt. Do not add any of your own commentary or explanations.
"""


def configure_api():
    """
    Configures the Gemini API using the key from the .env file.
    """
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. Please create a .env file and add it.")
    genai.configure(api_key=api_key)
    print("✓ Gemini API configured successfully.")


def generate_perfect_prompt(user_input: str, output_format: str, goal_or_audience: str) -> str:
    """
    Takes raw user input and generates a perfected prompt using the meta-prompt.
    This is the FIRST API call.
    """
    # Use a valid stable model ID
    model = genai.GenerativeModel('models/gemini-pro-latest')

    # Fill the meta-prompt template with the user's details
    filled_meta_prompt = META_PROMPT_TEMPLATE.format(
        user_input=user_input,
        output_format=output_format,
        goal_or_audience=goal_or_audience
    )

    print("\n--------------------")
    print("🤖 Sending Meta-Prompt to Gemini...")
    print("--------------------\n")

    try:
        response = model.generate_content(filled_meta_prompt)
        perfected_prompt = response.text.strip()
        return perfected_prompt
    except Exception as e:
        print(f"An error occurred during meta-prompt generation: {e}")
        return None


def get_final_response(perfected_prompt: str) -> str:
    """
    Takes the perfected prompt and gets the final, high-quality answer.
    This is the SECOND API call.
    """
    model = genai.GenerativeModel('models/gemini-pro-latest')

    print("\n--------------------")
    print("✅ Sending Perfected Prompt to Gemini for the final answer...")
    print("--------------------\n")

    try:
        response = model.generate_content(perfected_prompt)
        final_answer = response.text.strip()
        return final_answer
    except Exception as e:
        print(f"An error occurred during final response generation: {e}")
        return None


if __name__ == "__main__":
    # --- Main Execution ---
    try:
        configure_api()

        # --- Interactive User Input ---
        # Ask the user for the three key pieces of information.
        print("\nWelcome to the Prompt Perfector Tool!")
        print("Please provide the following details.")

        raw_user_input = input(
            "➡️ Enter your raw query (e.g., 'explain python classes'): ")
        desired_format = input(
            "➡️ What is the desired output format? (e.g., 'a simple explanation with a code example'): ")
        target_audience = input(
            "➡️ Who is the target audience? (e.g., 'a beginner programmer'): ")

        # --- Workflow Execution ---
        # 1. Generate the perfect prompt
        perfect_prompt = generate_perfect_prompt(
            raw_user_input, desired_format, target_audience
        )

        if perfect_prompt:
            print("\n✨ Here is the Perfected Prompt that was generated:\n")
            print("**************************************************")
            print(perfect_prompt)
            print("**************************************************\n")

            # 2. Get the final answer using the perfect prompt
            final_answer = get_final_response(perfect_prompt)

            if final_answer:
                print("✅ Here is the final, high-quality answer:\n")
                print(final_answer)

    except ValueError as e:
        print(f"Configuration Error: {e}")
