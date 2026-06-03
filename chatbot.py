
# 1. Define the function that handles the chatbot's logic
def get_bot_response(user_input):
    # Clean up the input: convert to lowercase and remove extra spaces
    user_input = user_input.lower().strip()

    # Rule-based matching using if-elif-else
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
        
    elif "how are you" in user_input:
        return "I'm just a computer program, but I'm doing great! Thanks for asking."
        
    elif "name" in user_input:
        return "I am Buddy, your friendly internship assistant chatbot!"
        
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a fantastic day!"
        
    # Default response if the bot doesn't understand
    else:
        return "I'm sorry, I didn't quite understand that. Could you try phrasing it differently?"


# 2. Main program loop to keep the conversation going
print("--- Welcome to Buddy the Chatbot! ---")
print("(Type 'bye' or 'goodbye' to exit the chat)\n")

while True:
    # Get input from the user
    user_message = input("You: ")
    
    # Get the chatbot's response from our function
    bot_reply = get_bot_response(user_message)
    
    # Print the chatbot's response
    print(f"Bot: {bot_reply}\n")
    
    # 3. Break the loop if the user wants to say goodbye
    if "bye" in user_message.lower() or "goodbye" in user_message.lower():
        break