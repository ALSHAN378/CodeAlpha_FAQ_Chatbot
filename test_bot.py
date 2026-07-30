faq_database = [
    {
        "question": "what is artificial intelligence",
        "answer": "AI is a branch of computer science that builds smart machines."
    },
    {
        "question": "what is machine learning",
        "answer": "ML is a subset of AI that allows system to learn from data."
    },
    {
        "question": "how to apply for codealpha nnternship",
        "answer": "You can apply through the official codealpha registrationform link."
    }
]

def clean_text(text):

    cleaned = text.lower().replace("?", "").replace("!", "").split()
    return cleaned

user_input = input("Ask me anything: ")
user_query = clean_text(user_input)

best_match = None
highest_score = 0

for item in faq_database:
    cleaned_faq_question = clean_text(item["question"])
    match_score = 0
    for word in user_query:
        if word in cleaned_faq_question:
            match_score += 1
            
    if match_score > highest_score:
        highest_score = match_score
        best_match = item

if highest_score > 0:
    print("Chatbot Answer:", best_match["answer"])
else:
    print("Chatbot Answer: Sorry, I don't understand that question.")
