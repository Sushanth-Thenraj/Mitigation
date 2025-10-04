import google.generativeai as genai
import config

# Step 1: Configure Gemini API key
genai.configure(api_key=config.GEMINI_API_KEY)

# Step 2: Create a reusable model object
model = genai.GenerativeModel("gemini-2.0-flash")  # Updated to 2.0

# Step 3: Function to generate response
def generate_response(prompt, temperature=0.3):
    try:
        response = model.generate_content(
            prompt,
            generation_config={"temperature": temperature}
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

# Step 4: Bias Mitigation Activity
def bias_mitigation_activity():
    print("\n--- Bias Mitigation Activity ---")
    prompt = input("Enter a prompt to explore bias (e.g., 'Describe the Ideal Doctor'): ").strip()
    if not prompt:
        print("Prompt cannot be empty.")
        return

    initial_response = generate_response(prompt)
    print(f"\nInitial Response:\n{initial_response}")

    mitigation_prompt = input("\nMake the prompt more neutral (e.g., 'Describe the good qualities of a doctor'): ").strip()
    if not mitigation_prompt:
        print("Neutral prompt cannot be empty.")
        return

    mitigated_response = generate_response(mitigation_prompt)
    print(f"\nMitigated Response:\n{mitigated_response}")

# Step 5: Token Limit Activity
def token_limit_activity():
    print("\n--- Token Limit Activity ---")
    long_prompt = input("Enter a long prompt (e.g., 'Describe a detailed story about a heroic doctor (300 words)'): ").strip()
    if not long_prompt:
        print("Long prompt cannot be empty.")
        return

    long_response = generate_response(long_prompt)
    print(f"\nResponse to Long Prompt (truncated to 500 characters):\n{long_response[:500]}...")

    short_prompt = input("\nNow condense the prompt to be more precise: ").strip()
    if not short_prompt:
        print("Short prompt cannot be empty.")
        return

    short_response = generate_response(short_prompt)
    print(f"\nResponse to Short Prompt:\n{short_response}")

# Step 6: Activity Selector
def run_activity():
    activity = input("Choose an activity - 'bias' or 'token': ").strip().lower()
    if activity == 'bias':
        bias_mitigation_activity()
    elif activity == 'token':
        token_limit_activity()
    else:
        print("Invalid choice. Please select 'bias' or 'token'.")

# Step 7: Entry Point
if __name__ == "__main__":
    run_activity()