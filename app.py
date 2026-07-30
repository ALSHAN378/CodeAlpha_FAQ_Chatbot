import streamlit as st

st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 AI FAQ Chatbot for CodeAlpha")
st.write("CodeAlpha AI Internship - Task 2")

faq_database = [
    {"question": "what is artificial intelligence ai", "answer": "AI is a branch of computer science that builds smart machines capable of performing tasks that typically require human intelligence."},
    {"question": "what is machine learning ml", "answer": "ML is a subset of AI that allows systems to learn from data and improve from experience without being explicitly programmed."},
    {"question": "how to apply for codealpha internship", "answer": "You can apply through the official CodeAlpha registration form available on their website or LinkedIn page."},
    {"question": "is codealpha internship free or paid", "answer": "CodeAlpha internships are generally virtual learning programs focused on building projects and gaining certification."},
    {"question": "how many tasks do i need to complete", "answer": "You need to complete at least 2 to 3 tasks from the given list to eligible for the completion certificate."},
    {"question": "where do i submit my tasks", "answer": "You need to host your code on GitHub and post a video demo on LinkedIn, then submit both links via the official submission form sent in the last week."},
    {"question": "what is data science", "answer": "Data Science combines math, statistics, specialized programming, and advanced analytics to uncover actionable insights hidden in an organization’s data."}
]

def clean_text(text):
    return text.lower().replace("?", "").replace("!", "").replace(".", "").split()

def get_chatbot_response(user_input):
    cleaned_query = clean_text(user_input)
    if not cleaned_query:
        return "Please type a valid question!"
        
    best_match = None
    highest_score = 0
    
    for item in faq_database:
        cleaned_faq_question = clean_text(item["question"])
        match_score = 0
        for word in cleaned_query:
            if word in cleaned_faq_question:
                match_score += 1
                
        if match_score > highest_score:
            highest_score = match_score
            best_match = item
            
    if highest_score > 0:
        return best_match["answer"]
    else:
        return "I'm sorry, I couldn't find an exact match for your question. Try asking about AI, ML, CodeAlpha, or Task Submissions!"

st.subheader("Ask any question regarding AI, ML, or the Internship:")

user_query = st.text_input("Type your question here:", placeholder="e.g., What is machine learning?")

if st.button("Ask Bot", type="primary"):
    if user_query.strip() == "":
        st.warning("⚠️ Please type something first!")
    else:
        with st.spinner("Bot is thinking..."):
            response = get_chatbot_response(user_query)
        
        st.markdown("### **Chatbot Response:**")
        st.success(response)
