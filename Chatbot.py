# CodeAlpha Smart FAQ Chatbot - Mobile Clean Version

FAQ_KNOWLEDGE_BASE = {
    "what are the parameters for completing this internship": "You must complete at least 2 or 3 of the specified tasks and upload your repositories to GitHub before August 10th, 2026.",
    "where do I get my official completion certificates": "The verified documents are scheduled for automated delivery on August 11th, 2026, following link evaluation.",
    "what is the standard format for naming my repository": "The standard repository naming syntax structure dictates using 'CodeAlpha_ProjectName'.",
    "how can I reach support regarding program tasks": "You can contact support directly via official email channels at services@codealpha.tech."
}

def clean_text(text):
    return "".join([c.lower() for c in text if c.isalnum() or c.isspace()]).strip()

def query_faq_system(user_message):
    user_clean = clean_text(user_message)
    user_words = set(user_clean.split())
    if not user_words:
        return "Please ask a valid question."

    best_match = None
    max_overlap = 0

    for question, answer in FAQ_KNOWLEDGE_BASE.items():
        q_words = set(clean_text(question).split())
        overlap = len(user_words.intersection(q_words))
        if overlap > max_overlap:
            max_overlap = overlap
            best_match = answer

    if max_overlap >= 2:
        return best_match
    else:
        return "I apologize, but I could not find a closely matching resolution in our knowledge base. Please contact support."

if __name__ == "__main__":
    print("--- CodeAlpha Smart FAQ Chatbot System Activated ---")
    print("Type 'exit' or 'quit' anytime to stop.")
    while True:
        user_in = input("\nYou: ")
        if user_in.strip().lower() in ['exit', 'quit']:
            break
        reply = query_faq_system(user_in)
        print(f"Bot: {reply}")
