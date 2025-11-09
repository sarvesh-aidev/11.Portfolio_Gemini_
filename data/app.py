# # import os
# # from dotenv import load_dotenv
# # import streamlit as st
# # import google.generativeai as genai

# # # Load the environment variables
# # load_dotenv()
# # api_key = os.getenv('GOOGLE_API_KEY')
# # genai.configure(api_key=api_key)

# # # Streamlit configuration
# # st.set_page_config(page_title="Sarvesh Udapurkar", layout="wide")

# # # Sidebar content
# # st.sidebar.title("Sarvesh Udapurkar")
# # st.sidebar.markdown("---")
# # st.sidebar.header("Lucy")
# # st.sidebar.write("About Me")
# # st.sidebar.write("Experience")
# # st.sidebar.write("Technical Skills")
# # st.sidebar.write("Education")
# # st.sidebar.write("Projects")
# # st.sidebar.write("Achievements")
# # st.sidebar.write("Volunteering")
# # st.sidebar.write("Blog")
# # st.sidebar.write("Contact")
# # st.sidebar.markdown("[LinkedIn](https://www.linkedin.com) | [GitHub](https://github.com) | [Gmail](mailto:your-email@gmail.com)")
# # st.sidebar.markdown("Sarvesh Udapurkar @ 2024 All rights reserved")

# # # Main content
# # st.title("Chat with Lucy 🤖")
# # st.write("Greetings, Human! 👋 I'm Lucy, an AI trained to answer questions about Sarvesh. Curious about his projects, skills, or anything else? Just ask! 😊")

# # # Chatbot function
# # def chatbot_response(prompt):
# #     try:
# #         response = genai.complete_prompt(prompt)
# #         return response
# #     except Exception as e:
# #         return f"Error: {e}"

# # # Chat input and response
# # user_input = st.text_input("What is up?", "")
# # if user_input:
# #     response = chatbot_response(user_input)
# #     st.write(response)

# # # Buttons for predefined questions
# # if st.button('Who is Sarvesh?'):
# #     response = chatbot_response("Who is Sarvesh Udapurkar?")
# #     st.write(response)
# # if st.button('What are Sarvesh\'s skills?'):
# #     response = chatbot_response("What are Sarvesh Udapurkar's skills?")
# #     st.write(response)
# # if st.button('What are Sarvesh\'s projects?'):
# #     response = chatbot_response("What are Sarvesh Udapurkar's projects?")
# #     st.write(response)
# # if st.button('What are Sarvesh\'s achievements?'):
# #     response = chatbot_response("What are Sarvesh Udapurkar's achievements?")
# #     st.write(response)
# # if st.button('What are Sarvesh\'s certifications?'):
# #     response = chatbot_response("What are Sarvesh Udapurkar's certifications?")
# #     st.write(response)
# # if st.button('How can I contact Sarvesh?'):
# #     response = chatbot_response("How can I contact Sarvesh Udapurkar?")
# #     st.write(response)




# import os
# from dotenv import load_dotenv
# import streamlit as st
# import google.generativeai as genai

# # Load the environment variables
# load_dotenv()
# api_key = os.getenv('GOOGLE_API_KEY')
# genai.configure(api_key=api_key)

# # Streamlit configuration
# st.set_page_config(page_title="Sarvesh Udapurkar", layout="wide")

# # Sidebar content with icons
# st.sidebar.title("Sarvesh Udapurkar")
# st.sidebar.markdown("---")

# # Add icons for each section in the sidebar without bullet points
# st.sidebar.markdown("👤 About Me")
# st.sidebar.markdown("💼 Experience")
# st.sidebar.markdown("🛠 Technical Skills")
# st.sidebar.markdown("🎓 Education")
# st.sidebar.markdown("📁 Projects")
# st.sidebar.markdown("🏆 Achievements")
# st.sidebar.markdown("📞 Contact")
# st.sidebar.markdown("[LinkedIn](https://linkedin.com) | [GitHub](https://github.com) | [Gmail](mailto:your-email@gmail.com)")
# st.sidebar.markdown("Sarvesh Udapurkar @ 2024 All rights reserved")

# # Main content
# st.title("Chat with Lucy 🤖")
# st.write("Greetings, Human! 👋 I'm Lucy, an AI trained to answer questions about Sarvesh. Curious about his projects, skills, or anything else? Just ask! 😊")

# # Function to load OpenAI model and get responses
# model = genai.GenerativeModel('gemini-pro')
# chat = model.start_chat(history=[])

# def get_gemini_response(question):
#     response = chat.send_message(question, stream=True)
#     return response

# # Chat input and response
# user_input = st.text_input("What is up?", key="input")

# submit = st.button("Ask the question")

# # If ask button is clicked
# if submit:
#     response = get_gemini_response(user_input)
#     st.subheader("The Response is")
#     for chunk in response:
#         st.write(chunk.text)
#         st.markdown("---")

#     st.write(chat.history)

# # Buttons for predefined questions
# if st.button('Who is Sarvesh?'):
#     response = get_gemini_response("Who is Sarvesh Udapurkar?")
#     st.write(response)
# if st.button('What are Sarvesh\'s skills?'):
#     response = get_gemini_response("What are Sarvesh Udapurkar's skills?")
#     st.write(response)
# if st.button('What are Sarvesh\'s projects?'):
#     response = get_gemini_response("What are Sarvesh Udapurkar's projects?")
#     st.write(response)
# if st.button('What are Sarvesh\'s achievements?'):
#     response = get_gemini_response("What are Sarvesh Udapurkar's achievements?")
#     st.write(response)
# if st.button('What are Sarvesh\'s certifications?'):
#     response = get_gemini_response("What are Sarvesh Udapurkar's certifications?")
#     st.write(response)
# if st.button('How can I contact Sarvesh?'):
#     response = get_gemini_response("How can I contact Sarvesh Udapurkar?")
#     st.write(response)




import streamlit as st
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# Function to extract text from PDF
def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

# Function to split text into chunks
def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    chunks = text_splitter.split_text(text)
    return chunks

# Function to create vector store from text chunks
def get_vector_store(text_chunks):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")

# Function to create conversational chain
def get_conversational_chain():
    prompt_template = """
    Answer the question as detailed as possible from the provided context. Make sure to provide all the details. If the answer is not in
    the provided context, just say, "answer is not available in the context". Don't provide a wrong answer.\n\n
    Context:\n{context}\n
    Question:\n{question}\n
    Answer:
    """
    model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)
    return chain

# Function to handle user input and generate response
def user_input(user_question):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    new_db = FAISS.load_local("faiss_index", embeddings)
    docs = new_db.similarity_search(user_question)
    chain = get_conversational_chain()
    response = chain({"input_documents": docs, "question": user_question}, return_only_outputs=True)
    st.write("Reply: ", response["output_text"])

# Main function to set up the Streamlit app
def main():
    st.set_page_config(page_title="Sarvesh Udapurkar", layout="wide")
    st.header("Chat with PDF using Gemini 💁")

    user_question = st.text_input("Ask a Question from the PDF Files")

    if user_question:
        user_input(user_question)

    with st.sidebar:
        st.title("Sarvesh Udapurkar")
        st.markdown("---")

        # Add a download button for the resume
        st.download_button(label="Download Resume", data=open("Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf", "rb"), file_name="Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf", mime="application/pdf")

        st.markdown("👤 About Me")
        st.markdown("💼 Experience")
        st.markdown("🛠 Technical Skills")
        st.markdown("🎓 Education")
        st.markdown("📁 Projects")
        st.markdown("🏆 Achievements")
        st.markdown("📞 Contact")
        st.markdown("[LinkedIn](https://linkedin.com) | [GitHub](https://github.com) | [Gmail](mailto:your-email@gmail.com)")

        # Upload PDF and process button
        pdf_docs = st.file_uploader("Upload your PDF Files and Click on the Submit & Process Button", accept_multiple_files=True)
        if st.button("Submit & Process"):
            with st.spinner("Processing..."):
                raw_text = get_pdf_text(pdf_docs)
                text_chunks = get_text_chunks(raw_text)
                get_vector_store(text_chunks)
                st.success("Done")

if __name__ == "__main__":
    main()
