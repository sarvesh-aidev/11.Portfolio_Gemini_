# # # # # # # # import streamlit as st
# # # # # # # # import os
# # # # # # # # from PyPDF2 import PdfReader
# # # # # # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # # # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # # # # # from langchain_community.vectorstores import FAISS
# # # # # # # # from langchain.chains.question_answering import load_qa_chain
# # # # # # # # from langchain.prompts import PromptTemplate
# # # # # # # # from dotenv import load_dotenv
# # # # # # # # from contact import contact_form

# # # # # # # # load_dotenv()

# # # # # # # # # Function to process PDF and prepare text chunks
# # # # # # # # def process_pdf(pdf_path):
# # # # # # # #     if os.path.exists(pdf_path):
# # # # # # # #         pdf_reader = PdfReader(pdf_path)
# # # # # # # #         text = ""
# # # # # # # #         for page in pdf_reader.pages:
# # # # # # # #             text += page.extract_text()
# # # # # # # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # # # # # # #         chunks = text_splitter.split_text(text)
# # # # # # # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # # # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # # # # # # #         vector_store.save_local("faiss_index")
# # # # # # # #         return True
# # # # # # # #     else:
# # # # # # # #         st.error(f"PDF file not found at path: {pdf_path}")
# # # # # # # #         return False

# # # # # # # # # Function to get conversational chain for ChatBot
# # # # # # # # def get_conversational_chain():
# # # # # # # #     prompt_template = """
# # # # # # # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # # # # # # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # # # # # # #     Context:\n {context}?\n
# # # # # # # #     Question: \n{question}\n

# # # # # # # #     Answer:
# # # # # # # #     """

# # # # # # # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # # # # # # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # # # # # # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # # # # # # #     return chain

# # # # # # # # # Main function to setup Streamlit app
# # # # # # # # def main():
# # # # # # # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # # # # # # #     # Define CSS for navigation tabs and social media icons
# # # # # # # #     st.markdown(
# # # # # # # #         """
# # # # # # # #         <style>
# # # # # # # #             .sidebar-content {
# # # # # # # #                 padding-top: 20px;
# # # # # # # #             }
# # # # # # # #             .sidebar-item {
# # # # # # # #                 padding: 10px 16px;
# # # # # # # #                 margin-bottom: 5px;
# # # # # # # #                 text-align: center;
# # # # # # # #                 font-weight: bold;
# # # # # # # #                 color: #fff;
# # # # # # # #                 border: 1px solid #ccc;
# # # # # # # #                 border-radius: 5px;
# # # # # # # #                 transition: background-color 0.3s;
# # # # # # # #             }
# # # # # # # #             .sidebar-item:hover {
# # # # # # # #                 background-color: #4CAF50;
# # # # # # # #             }
# # # # # # # #             .social-icons-container {
# # # # # # # #                 display: flex;
# # # # # # # #                 align-items: center;
# # # # # # # #                 margin-top: 20px;
# # # # # # # #                 margin-bottom: 20px;
# # # # # # # #             }
# # # # # # # #             .social-icon {
# # # # # # # #                 margin: 0 10px;
# # # # # # # #                 height: 32px; /* Adjust as needed */
# # # # # # # #                 width: 32px; /* Adjust as needed */
# # # # # # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # # # # # #                 transition: transform 0.3s; /* Smooth hover effect */
# # # # # # # #             }
# # # # # # # #             .social-icon:hover {
# # # # # # # #                 transform: scale(1.1); /* Scale up on hover */
# # # # # # # #             }
# # # # # # # #             .contact-form {
# # # # # # # #                 margin-top: 20px;
# # # # # # # #                 padding: 20px;
# # # # # # # #                 border: 1px solid #ccc;
# # # # # # # #                 border-radius: 5px;
# # # # # # # #             }
# # # # # # # #             .contact-form input, .contact-form textarea {
# # # # # # # #                 width: 100%;
# # # # # # # #                 padding: 10px;
# # # # # # # #                 margin-bottom: 10px;
# # # # # # # #                 border-radius: 5px;
# # # # # # # #                 border: 1px solid #ccc;
# # # # # # # #             }
# # # # # # # #             .contact-form button {
# # # # # # # #                 background-color: #4CAF50;
# # # # # # # #                 color: white;
# # # # # # # #                 padding: 10px 20px;
# # # # # # # #                 border: none;
# # # # # # # #                 border-radius: 5px;
# # # # # # # #                 cursor: pointer;
# # # # # # # #                 font-size: 16px;
# # # # # # # #             }
# # # # # # # #             .contact-form button:hover {
# # # # # # # #                 background-color: #45a049;
# # # # # # # #             }
# # # # # # # #             .response-text-area {
# # # # # # # #                 resize: vertical;
# # # # # # # #                 height: 300px; /* Increased height for better readability */
# # # # # # # #             }
# # # # # # # #         </style>
# # # # # # # #         """,
# # # # # # # #         unsafe_allow_html=True
# # # # # # # #     )

# # # # # # # #     # Sidebar navigation (top right tab-like buttons)
# # # # # # # #     st.sidebar.title("Navigation")
# # # # # # # #     st.sidebar.write("---")

# # # # # # # #     # Define the navigation buttons with proper styling and hover effect
# # # # # # # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # # # # # # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # # # # # # #     if selected_item == "Home":
# # # # # # # #         st.title("Chat with Bot")
# # # # # # # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # # # # # # #         st.write("---")

# # # # # # # #         # Initialize ChatBot chain
# # # # # # # #         chain = get_conversational_chain()

# # # # # # # #         # Process PDF
# # # # # # # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

        
# # # # # # # #         # Handle user input and show response
# # # # # # # #         user_question = st.text_input("Type your question here")
# # # # # # # #         if process_pdf(pdf_path):
# # # # # # # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

        
# # # # # # # #         if user_question:
# # # # # # # #             with st.spinner("Generating Response..."):
# # # # # # # #                 try:
# # # # # # # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # # # #                     new_db = FAISS.load_local("faiss_index", embeddings)
# # # # # # # #                     docs = new_db.similarity_search(user_question)

# # # # # # # #                     response = chain(
# # # # # # # #                         {"input_documents": docs, "question": user_question},
# # # # # # # #                         return_only_outputs=True
# # # # # # # #                     )
# # # # # # # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # # # # #                 except Exception as e:
# # # # # # # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # # # # # # #     elif selected_item == "About Me":
# # # # # # # #         st.title("About Me")
# # # # # # # #         st.write("This is some dummy content for About Me.")

# # # # # # # #     elif selected_item == "Experience":
# # # # # # # #         st.title("Experience")
# # # # # # # #         st.write("This is some dummy content for Experience.")

# # # # # # # #     elif selected_item == "Technical Skills":
# # # # # # # #         st.title("Technical Skills")
# # # # # # # #         st.write("This is some dummy content for Technical Skills.")

# # # # # # # #     elif selected_item == "Education":
# # # # # # # #         st.title("Education")
# # # # # # # #         st.write("This is some dummy content for Education.")

# # # # # # # #     elif selected_item == "Projects":
# # # # # # # #         st.title("Projects")
# # # # # # # #         st.write("This is some dummy content for Projects.")

# # # # # # # #     elif selected_item == "Achievements":
# # # # # # # #         st.title("Achievements")
# # # # # # # #         st.write("This is some dummy content for Achievements.")

# # # # # # # #     elif selected_item == "Contact":
# # # # # # # #         contact_form()

# # # # # # # # if __name__ == "__main__":
# # # # # # # #     main()



# # # # # # # import streamlit as st
# # # # # # # import os
# # # # # # # from PyPDF2 import PdfReader
# # # # # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # # # # from langchain_community.vectorstores import FAISS
# # # # # # # from langchain.chains.question_answering import load_qa_chain
# # # # # # # from langchain.prompts import PromptTemplate
# # # # # # # from dotenv import load_dotenv
# # # # # # # from contact import contact_form

# # # # # # # load_dotenv()

# # # # # # # # Function to process PDF and prepare text chunks
# # # # # # # def process_pdf(pdf_path):
# # # # # # #     if os.path.exists(pdf_path):
# # # # # # #         pdf_reader = PdfReader(pdf_path)
# # # # # # #         text = ""
# # # # # # #         for page in pdf_reader.pages:
# # # # # # #             text += page.extract_text()
# # # # # # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # # # # # #         chunks = text_splitter.split_text(text)
# # # # # # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # # # # # #         vector_store.save_local("faiss_index")
# # # # # # #         return True
# # # # # # #     else:
# # # # # # #         st.error(f"PDF file not found at path: {pdf_path}")
# # # # # # #         return False

# # # # # # # # Function to get conversational chain for ChatBot
# # # # # # # def get_conversational_chain():
# # # # # # #     prompt_template = """
# # # # # # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # # # # # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # # # # # #     Context:\n {context}?\n
# # # # # # #     Question: \n{question}\n

# # # # # # #     Answer:
# # # # # # #     """

# # # # # # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # # # # # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # # # # # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # # # # # #     return chain

# # # # # # # # Main function to setup Streamlit app
# # # # # # # def main():
# # # # # # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # # # # # #     # Define CSS for navigation tabs and social media icons
# # # # # # #     st.markdown(
# # # # # # #         """
# # # # # # #         <style>
# # # # # # #             .sidebar-content {
# # # # # # #                 padding-top: 20px;
# # # # # # #             }
# # # # # # #             .sidebar-item {
# # # # # # #                 padding: 10px 16px;
# # # # # # #                 margin-bottom: 5px;
# # # # # # #                 text-align: center;
# # # # # # #                 font-weight: bold;
# # # # # # #                 color: #fff;
# # # # # # #                 border: 1px solid #ccc;
# # # # # # #                 border-radius: 5px;
# # # # # # #                 transition: background-color 0.3s;
# # # # # # #             }
# # # # # # #             .sidebar-item:hover {
# # # # # # #                 background-color: #4CAF50;
# # # # # # #             }
# # # # # # #             .social-icons-container {
# # # # # # #                 display: flex;
# # # # # # #                 align-items: center;
# # # # # # #                 margin-top: 20px;
# # # # # # #                 margin-bottom: 20px;
# # # # # # #             }
# # # # # # #             .social-icon {
# # # # # # #                 margin: 0 10px;
# # # # # # #                 height: 32px; /* Adjust as needed */
# # # # # # #                 width: 32px; /* Adjust as needed */
# # # # # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # # # # #                 transition: transform 0.3s; /* Smooth hover effect */
# # # # # # #             }
# # # # # # #             .social-icon:hover {
# # # # # # #                 transform: scale(1.1); /* Scale up on hover */
# # # # # # #             }
# # # # # # #             .contact-form {
# # # # # # #                 margin-top: 20px;
# # # # # # #                 padding: 20px;
# # # # # # #                 border: 1px solid #ccc;
# # # # # # #                 border-radius: 5px;
# # # # # # #             }
# # # # # # #             .contact-form input, .contact-form textarea {
# # # # # # #                 width: 100%;
# # # # # # #                 padding: 10px;
# # # # # # #                 margin-bottom: 10px;
# # # # # # #                 border-radius: 5px;
# # # # # # #                 border: 1px solid #ccc;
# # # # # # #             }
# # # # # # #             .contact-form button {
# # # # # # #                 background-color: #4CAF50;
# # # # # # #                 color: white;
# # # # # # #                 padding: 10px 20px;
# # # # # # #                 border: none;
# # # # # # #                 border-radius: 5px;
# # # # # # #                 cursor: pointer;
# # # # # # #                 font-size: 16px;
# # # # # # #             }
# # # # # # #             .contact-form button:hover {
# # # # # # #                 background-color: #45a049;
# # # # # # #             }
# # # # # # #             .response-text-area {
# # # # # # #                 resize: vertical;
# # # # # # #                 height: 300px; /* Increased height for better readability */
# # # # # # #             }
# # # # # # #         </style>
# # # # # # #         """,
# # # # # # #         unsafe_allow_html=True
# # # # # # #     )

# # # # # # #     # Sidebar navigation (top right tab-like buttons)
# # # # # # #     st.sidebar.title("Navigation")
# # # # # # #     st.sidebar.write("---")

# # # # # # #     # Define the navigation buttons with proper styling and hover effect
# # # # # # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # # # # # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # # # # # #     if selected_item == "Home":
# # # # # # #         st.title("Chat with Bot")
# # # # # # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # # # # # #         st.write("---")

# # # # # # #         # Initialize ChatBot chain
# # # # # # #         chain = get_conversational_chain()

# # # # # # #         # Process PDF
# # # # # # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# # # # # # #         if process_pdf(pdf_path):
# # # # # # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # # # # #         # Suggested questions section
# # # # # # #         st.write("### Suggested Questions:")
# # # # # # #         suggested_questions = [
# # # # # # #             "What are the main skills of Sarvesh Udapurkar?",
# # # # # # #             "Can you summarize Sarvesh's work experience?",
# # # # # # #             "What projects has Sarvesh worked on?",
# # # # # # #             "What are Sarvesh's educational qualifications?",
# # # # # # #             "What achievements has Sarvesh accomplished?",
# # # # # # #             "What technical skills does Sarvesh possess?",
# # # # # # #             "Can you provide details about Sarvesh's internship experience?",
# # # # # # #             "What are the key highlights of Sarvesh's portfolio?",
# # # # # # #             "Describe Sarvesh's contributions to his previous projects.",
# # # # # # #             "What certifications does Sarvesh hold?"
# # # # # # #         ]

# # # # # # #         # Displaying questions in two columns
# # # # # # #         cols = st.columns(2)
# # # # # # #         for i, question in enumerate(suggested_questions):
# # # # # # #             with cols[i % 2]:
# # # # # # #                 if st.button(question):
# # # # # # #                     user_question = question
# # # # # # #                     with st.spinner("Generating Response..."):
# # # # # # #                         try:
# # # # # # #                             embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # # #                             new_db = FAISS.load_local("faiss_index", embeddings)
# # # # # # #                             docs = new_db.similarity_search(user_question)

# # # # # # #                             response = chain(
# # # # # # #                                 {"input_documents": docs, "question": user_question},
# # # # # # #                                 return_only_outputs=True
# # # # # # #                             )
# # # # # # #                             st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # # # #                         except Exception as e:
# # # # # # #                             st.error(f"Error in ChatBot interaction: {str(e)}")

# # # # # # #         # Handle user input and show response
# # # # # # #         user_question = st.text_input("Type your question here")
# # # # # # #         if user_question:
# # # # # # #             with st.spinner("Generating Response..."):
# # # # # # #                 try:
# # # # # # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # # #                     new_db = FAISS.load_local("faiss_index", embeddings)
# # # # # # #                     docs = new_db.similarity_search(user_question)

# # # # # # #                     response = chain(
# # # # # # #                         {"input_documents": docs, "question": user_question},
# # # # # # #                         return_only_outputs=True
# # # # # # #                     )
# # # # # # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # # # #                 except Exception as e:
# # # # # # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # # # # # #     elif selected_item == "About Me":
# # # # # # #         st.title("About Me")
# # # # # # #         st.write("This is some dummy content for About Me.")

# # # # # # #     elif selected_item == "Experience":
# # # # # # #         st.title("Experience")
# # # # # # #         st.write("This is some dummy content for Experience.")

# # # # # # #     elif selected_item == "Technical Skills":
# # # # # # #         st.title("Technical Skills")
# # # # # # #         st.write("This is some dummy content for Technical Skills.")

# # # # # # #     elif selected_item == "Education":
# # # # # # #         st.title("Education")
# # # # # # #         st.write("This is some dummy content for Education.")

# # # # # # #     elif selected_item == "Projects":
# # # # # # #         st.title("Projects")
# # # # # # #         st.write("This is some dummy content for Projects.")

# # # # # # #     elif selected_item == "Achievements":
# # # # # # #         st.title("Achievements")
# # # # # # #         st.write("This is some dummy content for Achievements.")

# # # # # # #     elif selected_item == "Contact":
# # # # # # #         contact_form()

# # # # # # # if __name__ == "__main__":
# # # # # # #     main()



# # # # # # import streamlit as st
# # # # # # import os
# # # # # # from PyPDF2 import PdfReader
# # # # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # # # from langchain_community.vectorstores import FAISS
# # # # # # from langchain.chains.question_answering import load_qa_chain
# # # # # # from langchain.prompts import PromptTemplate
# # # # # # from dotenv import load_dotenv
# # # # # # from contact import contact_form

# # # # # # load_dotenv()

# # # # # # # Function to process PDF and prepare text chunks
# # # # # # def process_pdf(pdf_path):
# # # # # #     if os.path.exists(pdf_path):
# # # # # #         pdf_reader = PdfReader(pdf_path)
# # # # # #         text = ""
# # # # # #         for page in pdf_reader.pages:
# # # # # #             text += page.extract_text()
# # # # # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # # # # #         chunks = text_splitter.split_text(text)
# # # # # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # # # # #         vector_store.save_local("faiss_index")
# # # # # #         return True
# # # # # #     else:
# # # # # #         st.error(f"PDF file not found at path: {pdf_path}")
# # # # # #         return False

# # # # # # # Function to get conversational chain for ChatBot
# # # # # # def get_conversational_chain():
# # # # # #     prompt_template = """
# # # # # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # # # # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # # # # #     Context:\n {context}?\n
# # # # # #     Question: \n{question}\n

# # # # # #     Answer:
# # # # # #     """

# # # # # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # # # # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # # # # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # # # # #     return chain

# # # # # # # Main function to setup Streamlit app
# # # # # # def main():
# # # # # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # # # # #     # Define CSS for navigation tabs and social media icons
# # # # # #     st.markdown(
# # # # # #         """
# # # # # #         <style>
# # # # # #             .sidebar-content {
# # # # # #                 padding-top: 20px;
# # # # # #             }
# # # # # #             .sidebar-item {
# # # # # #                 padding: 10px 16px;
# # # # # #                 margin-bottom: 5px;
# # # # # #                 text-align: center;
# # # # # #                 font-weight: bold;
# # # # # #                 color: #fff;
# # # # # #                 border: 1px solid #ccc;
# # # # # #                 border-radius: 5px;
# # # # # #                 transition: background-color 0.3s;
# # # # # #             }
# # # # # #             .sidebar-item:hover {
# # # # # #                 background-color: #4CAF50;
# # # # # #             }
# # # # # #             .social-icons-container {
# # # # # #                 display: flex;
# # # # # #                 align-items: center;
# # # # # #                 margin-top: 20px;
# # # # # #                 margin-bottom: 20px;
# # # # # #             }
# # # # # #             .social-icon {
# # # # # #                 margin: 0 10px;
# # # # # #                 height: 32px; /* Adjust as needed */
# # # # # #                 width: 32px; /* Adjust as needed */
# # # # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # # # #                 transition: transform 0.3s; /* Smooth hover effect */
# # # # # #             }
# # # # # #             .social-icon:hover {
# # # # # #                 transform: scale(1.1); /* Scale up on hover */
# # # # # #             }
# # # # # #             .contact-form {
# # # # # #                 margin-top: 20px;
# # # # # #                 padding: 20px;
# # # # # #                 border: 1px solid #ccc;
# # # # # #                 border-radius: 5px;
# # # # # #             }
# # # # # #             .contact-form input, .contact-form textarea {
# # # # # #                 width: 100%;
# # # # # #                 padding: 10px;
# # # # # #                 margin-bottom: 10px;
# # # # # #                 border-radius: 5px;
# # # # # #                 border: 1px solid #ccc;
# # # # # #             }
# # # # # #             .contact-form button {
# # # # # #                 background-color: #4CAF50;
# # # # # #                 color: white;
# # # # # #                 padding: 10px 20px;
# # # # # #                 border: none;
# # # # # #                 border-radius: 5px;
# # # # # #                 cursor: pointer;
# # # # # #                 font-size: 16px;
# # # # # #             }
# # # # # #             .contact-form button:hover {
# # # # # #                 background-color: #45a049;
# # # # # #             }
# # # # # #             .response-text-area {
# # # # # #                 resize: vertical;
# # # # # #                 height: 300px; /* Increased height for better readability */
# # # # # #             }
# # # # # #         </style>
# # # # # #         """,
# # # # # #         unsafe_allow_html=True
# # # # # #     )

# # # # # #     # Sidebar navigation (top right tab-like buttons)
# # # # # #     st.sidebar.title("Navigation")
# # # # # #     st.sidebar.write("---")

# # # # # #     # Define the navigation buttons with proper styling and hover effect
# # # # # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # # # # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # # # # #     if selected_item == "Home":
# # # # # #         st.title("Chat with Bot")
# # # # # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # # # # #         st.write("---")

# # # # # #         # Initialize ChatBot chain
# # # # # #         chain = get_conversational_chain()

# # # # # #         # Process PDF
# # # # # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# # # # # #         if process_pdf(pdf_path):
# # # # # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # # # #         # Suggested questions section
# # # # # #         st.write("### Suggested Questions:")
# # # # # #         suggested_questions = [
# # # # # #             "What are the main skills of Sarvesh Udapurkar?",
# # # # # #             "Can you summarize Sarvesh's work experience?",
# # # # # #             "What projects has Sarvesh worked on?",
# # # # # #             "What are Sarvesh's educational qualifications?",
# # # # # #             "What achievements has Sarvesh accomplished?",
# # # # # #             "What technical skills does Sarvesh possess?",
# # # # # #             "Can you provide details about Sarvesh's internship experience?",
# # # # # #             "What are the key highlights of Sarvesh's portfolio?",
# # # # # #             "Describe Sarvesh's contributions to his previous projects.",
# # # # # #             "What certifications does Sarvesh hold?"
# # # # # #         ]

# # # # # #         # JavaScript to auto-fill the question input field
# # # # # #         fill_input_script = """
# # # # # #         <script>
# # # # # #         function fillInput(value) {
# # # # # #             document.querySelector('input[type="text"]').value = value;
# # # # # #             document.querySelector('button[data-testid="stFormSubmitButton"]').click();
# # # # # #         }
# # # # # #         </script>
# # # # # #         """
# # # # # #         st.markdown(fill_input_script, unsafe_allow_html=True)

# # # # # #         # Displaying questions in two columns
# # # # # #         cols = st.columns(2)
# # # # # #         for i, question in enumerate(suggested_questions):
# # # # # #             with cols[i % 2]:
# # # # # #                 st.button(question, on_click=st.experimental_rerun, args=(question,))

# # # # # #         # Handle user input and show response
# # # # # #         user_question = st.text_input("Type your question here", value="")
# # # # # #         if user_question:
# # # # # #             with st.spinner("Generating Response..."):
# # # # # #                 try:
# # # # # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # #                     new_db = FAISS.load_local("faiss_index", embeddings)
# # # # # #                     docs = new_db.similarity_search(user_question)

# # # # # #                     response = chain(
# # # # # #                         {"input_documents": docs, "question": user_question},
# # # # # #                         return_only_outputs=True
# # # # # #                     )
# # # # # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # # #                 except Exception as e:
# # # # # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # # # # #     elif selected_item == "About Me":
# # # # # #         st.title("About Me")
# # # # # #         st.write("This is some dummy content for About Me.")

# # # # # #     elif selected_item == "Experience":
# # # # # #         st.title("Experience")
# # # # # #         st.write("This is some dummy content for Experience.")

# # # # # #     elif selected_item == "Technical Skills":
# # # # # #         st.title("Technical Skills")
# # # # # #         st.write("This is some dummy content for Technical Skills.")

# # # # # #     elif selected_item == "Education":
# # # # # #         st.title("Education")
# # # # # #         st.write("This is some dummy content for Education.")

# # # # # #     elif selected_item == "Projects":
# # # # # #         st.title("Projects")
# # # # # #         st.write("This is some dummy content for Projects.")

# # # # # #     elif selected_item == "Achievements":
# # # # # #         st.title("Achievements")
# # # # # #         st.write("This is some dummy content for Achievements.")

# # # # # #     elif selected_item == "Contact":
# # # # # #         contact_form()

# # # # # # if __name__ == "__main__":
# # # # # #     main()



# # # # # import streamlit as st
# # # # # import os
# # # # # from PyPDF2 import PdfReader
# # # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # # from langchain_community.vectorstores import FAISS
# # # # # from langchain.chains.question_answering import load_qa_chain
# # # # # from langchain.prompts import PromptTemplate
# # # # # from dotenv import load_dotenv
# # # # # from contact import contact_form

# # # # # load_dotenv()

# # # # # # Function to process PDF and prepare text chunks
# # # # # def process_pdf(pdf_path):
# # # # #     if os.path.exists(pdf_path):
# # # # #         pdf_reader = PdfReader(pdf_path)
# # # # #         text = ""
# # # # #         for page in pdf_reader.pages:
# # # # #             text += page.extract_text()
# # # # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # # # #         chunks = text_splitter.split_text(text)
# # # # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # # # #         vector_store.save_local("faiss_index")
# # # # #         return True
# # # # #     else:
# # # # #         st.error(f"PDF file not found at path: {pdf_path}")
# # # # #         return False

# # # # # # Function to get conversational chain for ChatBot
# # # # # def get_conversational_chain():
# # # # #     prompt_template = """
# # # # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # # # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # # # #     Context:\n {context}?\n
# # # # #     Question: \n{question}\n

# # # # #     Answer:
# # # # #     """

# # # # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # # # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # # # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # # # #     return chain

# # # # # # Main function to setup Streamlit app
# # # # # def main():
# # # # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # # # #     # Define CSS for navigation tabs and social media icons
# # # # #     st.markdown(
# # # # #         """
# # # # #         <style>
# # # # #             .sidebar-content {
# # # # #                 padding-top: 20px;
# # # # #             }
# # # # #             .sidebar-item {
# # # # #                 padding: 10px 16px;
# # # # #                 margin-bottom: 5px;
# # # # #                 text-align: center;
# # # # #                 font-weight: bold;
# # # # #                 color: #fff;
# # # # #                 border: 1px solid #ccc;
# # # # #                 border-radius: 5px;
# # # # #                 transition: background-color 0.3s;
# # # # #             }
# # # # #             .sidebar-item:hover {
# # # # #                 background-color: #4CAF50;
# # # # #             }
# # # # #             .social-icons-container {
# # # # #                 display: flex;
# # # # #                 align-items: center;
# # # # #                 margin-top: 20px;
# # # # #                 margin-bottom: 20px;
# # # # #             }
# # # # #             .social-icon {
# # # # #                 margin: 0 10px;
# # # # #                 height: 32px; /* Adjust as needed */
# # # # #                 width: 32px; /* Adjust as needed */
# # # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # # #                 transition: transform 0.3s; /* Smooth hover effect */
# # # # #             }
# # # # #             .social-icon:hover {
# # # # #                 transform: scale(1.1); /* Scale up on hover */
# # # # #             }
# # # # #             .contact-form {
# # # # #                 margin-top: 20px;
# # # # #                 padding: 20px;
# # # # #                 border: 1px solid #ccc;
# # # # #                 border-radius: 5px;
# # # # #             }
# # # # #             .contact-form input, .contact-form textarea {
# # # # #                 width: 100%;
# # # # #                 padding: 10px;
# # # # #                 margin-bottom: 10px;
# # # # #                 border-radius: 5px;
# # # # #                 border: 1px solid #ccc;
# # # # #             }
# # # # #             .contact-form button {
# # # # #                 background-color: #4CAF50;
# # # # #                 color: white;
# # # # #                 padding: 10px 20px;
# # # # #                 border: none;
# # # # #                 border-radius: 5px;
# # # # #                 cursor: pointer;
# # # # #                 font-size: 16px;
# # # # #             }
# # # # #             .contact-form button:hover {
# # # # #                 background-color: #45a049;
# # # # #             }
# # # # #             .response-text-area {
# # # # #                 resize: vertical;
# # # # #                 height: 300px; /* Increased height for better readability */
# # # # #             }
# # # # #         </style>
# # # # #         """,
# # # # #         unsafe_allow_html=True
# # # # #     )

# # # # #     # Sidebar navigation (top right tab-like buttons)
# # # # #     st.sidebar.title("Navigation")
# # # # #     st.sidebar.write("---")

# # # # #     # Define the navigation buttons with proper styling and hover effect
# # # # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # # # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # # # #     if selected_item == "Home":
# # # # #         st.title("Chat with Bot")
# # # # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # # # #         st.write("---")

# # # # #         # Initialize ChatBot chain
# # # # #         chain = get_conversational_chain()

# # # # #         # Process PDF
# # # # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# # # # #         if process_pdf(pdf_path):
# # # # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # # #         # Suggested questions section
# # # # #         st.write("### Suggested Questions:")
# # # # #         suggested_questions = [
# # # # #             "What are the main skills of Sarvesh Udapurkar?",
# # # # #             "Can you summarize Sarvesh's work experience?",
# # # # #             "What projects has Sarvesh worked on?",
# # # # #             "What are Sarvesh's educational qualifications?",
# # # # #             "What achievements has Sarvesh accomplished?",
# # # # #             "What technical skills does Sarvesh possess?",
# # # # #             "Can you provide details about Sarvesh's internship experience?",
# # # # #             "What are the key highlights of Sarvesh's portfolio?",
# # # # #             "Describe Sarvesh's contributions to his previous projects.",
# # # # #             "What certifications does Sarvesh hold?"
# # # # #         ]

# # # # #         # Displaying questions in two columns
# # # # #         cols = st.columns(2)
# # # # #         for i, question in enumerate(suggested_questions):
# # # # #             with cols[i % 2]:
# # # # #                 if st.button(question):
# # # # #                     st.session_state['user_question'] = question

# # # # #         # Handle user input and show response
# # # # #         user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
# # # # #         if user_question:
# # # # #             with st.spinner("Generating Response..."):
# # # # #                 try:
# # # # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # #                     new_db = FAISS.load_local("faiss_index", embeddings)
# # # # #                     docs = new_db.similarity_search(user_question)

# # # # #                     response = chain(
# # # # #                         {"input_documents": docs, "question": user_question},
# # # # #                         return_only_outputs=True
# # # # #                     )
# # # # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # #                 except Exception as e:
# # # # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # # # #     elif selected_item == "About Me":
# # # # #         st.title("About Me")
# # # # #         st.write("This is some dummy content for About Me.")

# # # # #     elif selected_item == "Experience":
# # # # #         st.title("Experience")
# # # # #         st.write("This is some dummy content for Experience.")

# # # # #     elif selected_item == "Technical Skills":
# # # # #         st.title("Technical Skills")
# # # # #         st.write("This is some dummy content for Technical Skills.")

# # # # #     elif selected_item == "Education":
# # # # #         st.title("Education")
# # # # #         st.write("This is some dummy content for Education.")

# # # # #     elif selected_item == "Projects":
# # # # #         st.title("Projects")
# # # # #         st.write("This is some dummy content for Projects.")

# # # # #     elif selected_item == "Achievements":
# # # # #         st.title("Achievements")
# # # # #         st.write("This is some dummy content for Achievements.")

# # # # #     elif selected_item == "Contact":
# # # # #         contact_form()

# # # # # if __name__ == "__main__":
# # # # #     main()


# # # # import streamlit as st
# # # # import os
# # # # from PyPDF2 import PdfReader
# # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # from langchain_community.vectorstores import FAISS
# # # # from langchain.chains.question_answering import load_qa_chain
# # # # from langchain.prompts import PromptTemplate
# # # # from dotenv import load_dotenv
# # # # from contact import contact_form

# # # # load_dotenv()

# # # # # Function to process PDF and prepare text chunks
# # # # def process_pdf(pdf_path):
# # # #     if os.path.exists(pdf_path):
# # # #         pdf_reader = PdfReader(pdf_path)
# # # #         text = ""
# # # #         for page in pdf_reader.pages:
# # # #             text += page.extract_text()
# # # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # # #         chunks = text_splitter.split_text(text)
# # # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # # #         vector_store.save_local("faiss_index")
# # # #         return True
# # # #     else:
# # # #         st.error(f"PDF file not found at path: {pdf_path}")
# # # #         return False

# # # # # Function to get conversational chain for ChatBot
# # # # def get_conversational_chain():
# # # #     prompt_template = """
# # # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # # #     Context:\n {context}?\n
# # # #     Question: \n{question}\n

# # # #     Answer:
# # # #     """

# # # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # # #     return chain

# # # # # Main function to setup Streamlit app
# # # # def main():
# # # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # # #     # Define CSS for navigation tabs and social media icons
# # # #     st.markdown(
# # # #         """
# # # #         <style>
# # # #             .sidebar-content {
# # # #                 padding-top: 20px;
# # # #             }
# # # #             .sidebar-item {
# # # #                 padding: 10px 16px;
# # # #                 margin-bottom: 5px;
# # # #                 text-align: center;
# # # #                 font-weight: bold;
# # # #                 color: #fff;
# # # #                 border: 1px solid #ccc;
# # # #                 border-radius: 5px;
# # # #                 transition: background-color 0.3s;
# # # #             }
# # # #             .sidebar-item:hover {
# # # #                 background-color: #4CAF50;
# # # #             }
# # # #             .social-icons-container {
# # # #                 display: flex;
# # # #                 align-items: center;
# # # #                 margin-top: 20px;
# # # #                 margin-bottom: 20px;
# # # #             }
# # # #             .social-icon {
# # # #                 margin: 0 10px;
# # # #                 height: 32px; /* Adjust as needed */
# # # #                 width: 32px; /* Adjust as needed */
# # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # #                 transition: transform 0.3s; /* Smooth hover effect */
# # # #             }
# # # #             .social-icon:hover {
# # # #                 transform: scale(1.1); /* Scale up on hover */
# # # #             }
# # # #             .contact-form {
# # # #                 margin-top: 20px;
# # # #                 padding: 20px;
# # # #                 border: 1px solid #ccc;
# # # #                 border-radius: 5px;
# # # #             }
# # # #             .contact-form input, .contact-form textarea {
# # # #                 width: 100%;
# # # #                 padding: 10px;
# # # #                 margin-bottom: 10px;
# # # #                 border-radius: 5px;
# # # #                 border: 1px solid #ccc;
# # # #             }
# # # #             .contact-form button {
# # # #                 background-color: #4CAF50;
# # # #                 color: white;
# # # #                 padding: 10px 20px;
# # # #                 border: none;
# # # #                 border-radius: 5px;
# # # #                 cursor: pointer;
# # # #                 font-size: 16px;
# # # #             }
# # # #             .contact-form button:hover {
# # # #                 background-color: #45a049;
# # # #             }
# # # #             .response-text-area {
# # # #                 resize: vertical;
# # # #                 height: 300px; /* Increased height for better readability */
# # # #             }
# # # #         </style>
# # # #         """,
# # # #         unsafe_allow_html=True
# # # #     )

# # # #     # Sidebar navigation (top right tab-like buttons)
# # # #     st.sidebar.title("Navigation")
# # # #     st.sidebar.write("---")

# # # #     # Define the navigation buttons with proper styling and hover effect
# # # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # # #     if selected_item == "Home":
# # # #         st.title("Chat with Bot")
# # # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # # #         st.write("---")

# # # #         # Initialize ChatBot chain
# # # #         chain = get_conversational_chain()

# # # #         # Process PDF
# # # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# # # #         if process_pdf(pdf_path):
# # # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # #         # Suggested questions section
# # # #         st.write("### Suggested Questions:")
# # # #         suggested_questions = [
# # # #             "What are the main skills of Sarvesh Udapurkar?",
# # # #             "Can you summarize Sarvesh's work experience?",
# # # #             "What projects has Sarvesh worked on?",
# # # #             "What are Sarvesh's educational qualifications?",
# # # #             "What achievements has Sarvesh accomplished?",
# # # #             "What technical skills does Sarvesh possess?",
# # # #             "Can you provide details about Sarvesh's internship experience?",
# # # #             "What are the key highlights of Sarvesh's portfolio?",
# # # #             "Describe Sarvesh's contributions to his previous projects.",
# # # #             "What certifications does Sarvesh hold?"
# # # #         ]

# # # #         # Displaying questions in two columns
# # # #         cols = st.columns(2)
# # # #         for i, question in enumerate(suggested_questions):
# # # #             with cols[i % 2]:
# # # #                 if st.button(question):
# # # #                     st.session_state['user_question'] = question
# # # #                     st.experimental_rerun()

# # # #         # Handle user input and show response
# # # #         user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
# # # #         if user_question:
# # # #             with st.spinner("Generating Response..."):
# # # #                 try:
# # # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # #                     new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
# # # #                     docs = new_db.similarity_search(user_question)

# # # #                     response = chain(
# # # #                         {"input_documents": docs, "question": user_question},
# # # #                         return_only_outputs=True
# # # #                     )
# # # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # #                 except Exception as e:
# # # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # # #     elif selected_item == "About Me":
# # # #         st.title("About Me")
# # # #         st.write("This is some dummy content for About Me.")

# # # #     elif selected_item == "Experience":
# # # #         st.title("Experience")
# # # #         st.write("This is some dummy content for Experience.")

# # # #     elif selected_item == "Technical Skills":
# # # #         st.title("Technical Skills")
# # # #         st.write("This is some dummy content for Technical Skills.")

# # # #     elif selected_item == "Education":
# # # #         st.title("Education")
# # # #         st.write("This is some dummy content for Education.")

# # # #     elif selected_item == "Projects":
# # # #         st.title("Projects")
# # # #         st.write("This is some dummy content for Projects.")

# # # #     elif selected_item == "Achievements":
# # # #         st.title("Achievements")
# # # #         st.write("This is some dummy content for Achievements.")

# # # #     elif selected_item == "Contact":
# # # #         contact_form()

# # # # if __name__ == "__main__":
# # # #     main()



# # # import streamlit as st
# # # import os
# # # from PyPDF2 import PdfReader
# # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # from langchain_community.vectorstores import FAISS
# # # from langchain.chains.question_answering import load_qa_chain
# # # from langchain.prompts import PromptTemplate
# # # from dotenv import load_dotenv
# # # from contact import contact_form

# # # load_dotenv()

# # # # Function to process PDF and prepare text chunks
# # # def process_pdf(pdf_path):
# # #     if os.path.exists(pdf_path):
# # #         pdf_reader = PdfReader(pdf_path)
# # #         text = ""
# # #         for page in pdf_reader.pages:
# # #             text += page.extract_text()
# # #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# # #         chunks = text_splitter.split_text(text)
# # #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# # #         vector_store.save_local("faiss_index")
# # #         return True
# # #     else:
# # #         st.error(f"PDF file not found at path: {pdf_path}")
# # #         return False

# # # # Function to get conversational chain for ChatBot
# # # def get_conversational_chain():
# # #     prompt_template = """
# # #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# # #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# # #     Context:\n {context}?\n
# # #     Question: \n{question}\n

# # #     Answer:
# # #     """

# # #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# # #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# # #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# # #     return chain

# # # # Main function to setup Streamlit app
# # # def main():
# # #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# # #     # Define CSS for navigation tabs and social media icons
# # #     st.markdown(
# # #         """
# # #         <style>
# # #             .sidebar-content {
# # #                 padding-top: 20px;
# # #             }
# # #             .sidebar-item {
# # #                 padding: 10px 16px;
# # #                 margin-bottom: 5px;
# # #                 text-align: center;
# # #                 font-weight: bold;
# # #                 color: #fff;
# # #                 border: 1px solid #ccc;
# # #                 border-radius: 5px;
# # #                 transition: background-color 0.3s;
# # #             }
# # #             .sidebar-item:hover {
# # #                 background-color: #4CAF50;
# # #             }
# # #             .social-icons-container {
# # #                 display: flex;
# # #                 align-items: center;
# # #                 margin-top: 20px;
# # #                 margin-bottom: 20px;
# # #             }
# # #             .social-icon {
# # #                 margin: 0 10px;
# # #                 height: 32px; /* Adjust as needed */
# # #                 width: 32px; /* Adjust as needed */
# # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # #                 transition: transform 0.3s; /* Smooth hover effect */
# # #             }
# # #             .social-icon:hover {
# # #                 transform: scale(1.1); /* Scale up on hover */
# # #             }
# # #             .contact-form {
# # #                 margin-top: 20px;
# # #                 padding: 20px;
# # #                 border: 1px solid #ccc;
# # #                 border-radius: 5px;
# # #             }
# # #             .contact-form input, .contact-form textarea {
# # #                 width: 100%;
# # #                 padding: 10px;
# # #                 margin-bottom: 10px;
# # #                 border-radius: 5px;
# # #                 border: 1px solid #ccc;
# # #             }
# # #             .contact-form button {
# # #                 background-color: #4CAF50;
# # #                 color: white;
# # #                 padding: 10px 20px;
# # #                 border: none;
# # #                 border-radius: 5px;
# # #                 cursor: pointer;
# # #                 font-size: 16px;
# # #             }
# # #             .contact-form button:hover {
# # #                 background-color: #45a049;
# # #             }
# # #             .response-text-area {
# # #                 resize: vertical;
# # #                 height: 300px; /* Increased height for better readability */
# # #             }
# # #             .pill-button {
# # #                 display: inline-block;
# # #                 margin: 5px 10px;
# # #                 padding: 10px 20px;
# # #                 border-radius: 50px;
# # #                 background-color: #4CAF50;
# # #                 color: white;
# # #                 font-weight: bold;
# # #                 cursor: pointer;
# # #                 transition: background-color 0.3s;
# # #             }
# # #             .pill-button:hover {
# # #                 background-color: #45a049;
# # #             }
# # #         </style>
# # #         """,
# # #         unsafe_allow_html=True
# # #     )

# # #     # Sidebar navigation (top right tab-like buttons)
# # #     st.sidebar.title("Navigation")
# # #     st.sidebar.write("---")

# # #     # Define the navigation buttons with proper styling and hover effect
# # #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# # #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# # #     if selected_item == "Home":
# # #         st.title("Chat with Bot")
# # #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# # #         st.write("---")

# # #         # Initialize ChatBot chain
# # #         chain = get_conversational_chain()

# # #         # Process PDF
# # #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# # #         if process_pdf(pdf_path):
# # #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # #         # Suggested questions section
# # #         st.write("### Suggested Questions:")
# # #         suggested_questions = [
# # #             "What are the main skills of Sarvesh Udapurkar?",
# # #             "Can you summarize Sarvesh's work experience?",
# # #             "What projects has Sarvesh worked on?",
# # #             "What are Sarvesh's educational qualifications?",
# # #             "What achievements has Sarvesh accomplished?",
# # #             "What technical skills does Sarvesh possess?",
# # #             "Can you provide details about Sarvesh's internship experience?",
# # #             "What are the key highlights of Sarvesh's portfolio?",
# # #             "Describe Sarvesh's contributions to his previous projects.",
# # #             "What certifications does Sarvesh hold?"
# # #         ]

# # #         # Displaying questions as pills
# # #         for question in suggested_questions:
# # #             if st.button(question, key=question, help=question, use_container_width=True, format_func=lambda x: f'<div class="pill-button">{x}</div>', args=()):
# # #                 st.session_state['user_question'] = question
# # #                 st.experimental_rerun()

# # #         # Handle user input and show response
# # #         user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
# # #         if user_question:
# # #             with st.spinner("Generating Response..."):
# # #                 try:
# # #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # #                     new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
# # #                     docs = new_db.similarity_search(user_question)

# # #                     response = chain(
# # #                         {"input_documents": docs, "question": user_question},
# # #                         return_only_outputs=True
# # #                     )
# # #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# # #                 except Exception as e:
# # #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# # #     elif selected_item == "About Me":
# # #         st.title("About Me")
# # #         st.write("This is some dummy content for About Me.")

# # #     elif selected_item == "Experience":
# # #         st.title("Experience")
# # #         st.write("This is some dummy content for Experience.")

# # #     elif selected_item == "Technical Skills":
# # #         st.title("Technical Skills")
# # #         st.write("This is some dummy content for Technical Skills.")

# # #     elif selected_item == "Education":
# # #         st.title("Education")
# # #         st.write("This is some dummy content for Education.")

# # #     elif selected_item == "Projects":
# # #         st.title("Projects")
# # #         st.write("This is some dummy content for Projects.")

# # #     elif selected_item == "Achievements":
# # #         st.title("Achievements")
# # #         st.write("This is some dummy content for Achievements.")

# # #     elif selected_item == "Contact":
# # #         contact_form()

# # # if __name__ == "__main__":
# # #     main()



# # import streamlit as st
# # import os
# # from PyPDF2 import PdfReader
# # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # from langchain_community.vectorstores import FAISS
# # from langchain.chains.question_answering import load_qa_chain
# # from langchain.prompts import PromptTemplate
# # from dotenv import load_dotenv
# # from contact import contact_form

# # load_dotenv()

# # # Function to process PDF and prepare text chunks
# # def process_pdf(pdf_path):
# #     if os.path.exists(pdf_path):
# #         pdf_reader = PdfReader(pdf_path)
# #         text = ""
# #         for page in pdf_reader.pages:
# #             text += page.extract_text()
# #         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
# #         chunks = text_splitter.split_text(text)
# #         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# #         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
# #         vector_store.save_local("faiss_index")
# #         return True
# #     else:
# #         st.error(f"PDF file not found at path: {pdf_path}")
# #         return False

# # # Function to get conversational chain for ChatBot
# # def get_conversational_chain():
# #     prompt_template = """
# #     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
# #     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
# #     Context:\n {context}?\n
# #     Question: \n{question}\n

# #     Answer:
# #     """

# #     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

# #     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
# #     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

# #     return chain

# # # Main function to setup Streamlit app
# # def main():
# #     st.set_page_config(page_title="Chat with Bot", layout="wide")

# #     # Define CSS for navigation tabs and social media icons
# #     st.markdown(
# #         """
# #         <style>
# #             .sidebar-content {
# #                 padding-top: 20px;
# #             }
# #             .sidebar-item {
# #                 padding: 10px 16px;
# #                 margin-bottom: 5px;
# #                 text-align: center;
# #                 font-weight: bold;
# #                 color: #fff;
# #                 border: 1px solid #ccc;
# #                 border-radius: 5px;
# #                 transition: background-color 0.3s;
# #             }
# #             .sidebar-item:hover {
# #                 background-color: #4CAF50;
# #             }
# #             .social-icons-container {
# #                 display: flex;
# #                 align-items: center;
# #                 margin-top: 20px;
# #                 margin-bottom: 20px;
# #             }
# #             .social-icon {
# #                 margin: 0 10px;
# #                 height: 32px; /* Adjust as needed */
# #                 width: 32px; /* Adjust as needed */
# #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# #                 transition: transform 0.3s; /* Smooth hover effect */
# #             }
# #             .social-icon:hover {
# #                 transform: scale(1.1); /* Scale up on hover */
# #             }
# #             .contact-form {
# #                 margin-top: 20px;
# #                 padding: 20px;
# #                 border: 1px solid #ccc;
# #                 border-radius: 5px;
# #             }
# #             .contact-form input, .contact-form textarea {
# #                 width: 100%;
# #                 padding: 10px;
# #                 margin-bottom: 10px;
# #                 border-radius: 5px;
# #                 border: 1px solid #ccc;
# #             }
# #             .contact-form button {
# #                 background-color: #4CAF50;
# #                 color: white;
# #                 padding: 10px 20px;
# #                 border: none;
# #                 border-radius: 5px;
# #                 cursor: pointer;
# #                 font-size: 16px;
# #             }
# #             .contact-form button:hover {
# #                 background-color: #45a049;
# #             }
# #             .response-text-area {
# #                 resize: vertical;
# #                 height: 300px; /* Increased height for better readability */
# #             }
# #             .pill-button {
# #                 display: inline-block;
# #                 margin: 5px 10px;
# #                 padding: 10px 20px;
# #                 border-radius: 50px;
# #                 background-color: #4CAF50;
# #                 color: white;
# #                 font-weight: bold;
# #                 cursor: pointer;
# #                 transition: background-color 0.3s;
# #             }
# #             .pill-button:hover {
# #                 background-color: #45a049;
# #             }
# #         </style>
# #         <script>
# #             function setInputValue(question) {
# #                 const inputField = document.querySelector("input[data-testid='stTextInput']");
# #                 if (inputField) {
# #                     inputField.value = question;
# #                     const event = new Event('input', { bubbles: true });
# #                     inputField.dispatchEvent(event);
# #                 }
# #             }
# #         </script>
# #         """,
# #         unsafe_allow_html=True
# #     )

# #     # Sidebar navigation (top right tab-like buttons)
# #     st.sidebar.title("Navigation")
# #     st.sidebar.write("---")

# #     # Define the navigation buttons with proper styling and hover effect
# #     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

# #     selected_item = st.sidebar.radio("Go to", sidebar_items)

# #     if selected_item == "Home":
# #         st.title("Chat with Bot")
# #         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
# #         st.write("---")

# #         # Initialize ChatBot chain
# #         chain = get_conversational_chain()

# #         # Process PDF
# #         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
# #         if process_pdf(pdf_path):
# #             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# #         # Suggested questions section
# #         st.write("### Suggested Questions:")
# #         suggested_questions = [
# #             "What are the main skills of Sarvesh Udapurkar?",
# #             "Can you summarize Sarvesh's work experience?",
# #             "What projects has Sarvesh worked on?",
# #             "What are Sarvesh's educational qualifications?",
# #             "What achievements has Sarvesh accomplished?",
# #             "What technical skills does Sarvesh possess?",
# #             "Can you provide details about Sarvesh's internship experience?",
# #             "What are the key highlights of Sarvesh's portfolio?",
# #             "Describe Sarvesh's contributions to his previous projects.",
# #             "What certifications does Sarvesh hold?"
# #         ]

# #         # Displaying questions as pills
# #         for question in suggested_questions:
# #             st.markdown(f'<div class="pill-button" onclick="setInputValue(\'{question}\')">{question}</div>', unsafe_allow_html=True)

# #         # Handle user input and show response
# #         user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
# #         if user_question:
# #             with st.spinner("Generating Response..."):
# #                 try:
# #                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# #                     new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
# #                     docs = new_db.similarity_search(user_question)

# #                     response = chain(
# #                         {"input_documents": docs, "question": user_question},
# #                         return_only_outputs=True
# #                     )
# #                     st.text_area("Bot's Response", value=response["output_text"], height=300)
# #                 except Exception as e:
# #                     st.error(f"Error in ChatBot interaction: {str(e)}")

# #     elif selected_item == "About Me":
# #         st.title("About Me")
# #         st.write("This is some dummy content for About Me.")

# #     elif selected_item == "Experience":
# #         st.title("Experience")
# #         st.write("This is some dummy content for Experience.")

# #     elif selected_item == "Technical Skills":
# #         st.title("Technical Skills")
# #         st.write("This is some dummy content for Technical Skills.")

# #     elif selected_item == "Education":
# #         st.title("Education")
# #         st.write("This is some dummy content for Education.")

# #     elif selected_item == "Projects":
# #         st.title("Projects")
# #         st.write("This is some dummy content for Projects.")

# #     elif selected_item == "Achievements":
# #         st.title("Achievements")
# #         st.write("This is some dummy content for Achievements.")

# #     elif selected_item == "Contact":
# #         contact_form()

# # if __name__ == "__main__":
# #     main()



# import streamlit as st
# import os
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain.prompts import PromptTemplate
# from dotenv import load_dotenv
# from contact import contact_form

# load_dotenv()

# # Function to process PDF and prepare text chunks
# def process_pdf(pdf_path):
#     if os.path.exists(pdf_path):
#         pdf_reader = PdfReader(pdf_path)
#         text = ""
#         for page in pdf_reader.pages:
#             text += page.extract_text()
#         text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
#         chunks = text_splitter.split_text(text)
#         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
#         vector_store = FAISS.from_texts(chunks, embedding=embeddings)
#         vector_store.save_local("faiss_index")
#         return True
#     else:
#         st.error(f"PDF file not found at path: {pdf_path}")
#         return False

# # Function to get conversational chain for ChatBot
# def get_conversational_chain():
#     prompt_template = """
#     Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
#     provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
#     Context:\n {context}?\n
#     Question: \n{question}\n

#     Answer:
#     """

#     model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

#     prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
#     chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

#     return chain

# # Main function to setup Streamlit app
# def main():
#     st.set_page_config(page_title="Chat with Bot", layout="wide")

#     # Define CSS for navigation tabs, social media icons, and pills
#     st.markdown(
#         """
#         <style>
#             .sidebar-content {
#                 padding-top: 20px;
#             }
#             .sidebar-item {
#                 padding: 10px 16px;
#                 margin-bottom: 5px;
#                 text-align: center;
#                 font-weight: bold;
#                 color: #fff;
#                 border: 1px solid #ccc;
#                 border-radius: 5px;
#                 transition: background-color 0.3s;
#             }
#             .sidebar-item:hover {
#                 background-color: #4CAF50;
#             }
#             .social-icons-container {
#                 display: flex;
#                 align-items: center;
#                 margin-top: 20px;
#                 margin-bottom: 20px;
#             }
#             .social-icon {
#                 margin: 0 10px;
#                 height: 32px; /* Adjust as needed */
#                 width: 32px; /* Adjust as needed */
#                 cursor: pointer; /* Add cursor pointer for clickable effect */
#                 transition: transform 0.3s; /* Smooth hover effect */
#             }
#             .social-icon:hover {
#                 transform: scale(1.1); /* Scale up on hover */
#             }
#             .contact-form {
#                 margin-top: 20px;
#                 padding: 20px;
#                 border: 1px solid #ccc;
#                 border-radius: 5px;
#             }
#             .contact-form input, .contact-form textarea {
#                 width: 100%;
#                 padding: 10px;
#                 margin-bottom: 10px;
#                 border-radius: 5px;
#                 border: 1px solid #ccc;
#             }
#             .contact-form button {
#                 background-color: #4CAF50;
#                 color: white;
#                 padding: 10px 20px;
#                 border: none;
#                 border-radius: 5px;
#                 cursor: pointer;
#                 font-size: 16px;
#             }
#             .contact-form button:hover {
#                 background-color: #45a049;
#             }
#             .response-text-area {
#                 resize: vertical;
#                 height: 300px; /* Increased height for better readability */
#             }
#             .pill-container {
#                 display: flex;
#                 flex-wrap: wrap;
#                 gap: 10px;
#             }
#             .pill-button {
#                 display: inline-block;
#                 margin: 5px;
#                 padding: 10px 20px;
#                 border-radius: 50px;
#                 background-color: #4CAF50;
#                 color: white;
#                 font-weight: bold;
#                 cursor: pointer;
#                 transition: background-color 0.3s;
#             }
#             .pill-button:hover {
#                 background-color: #45a049;
#             }
#         </style>
#         <script>
#             function setInputValue(question) {
#                 const inputField = document.querySelector("input[data-testid='stTextInput']");
#                 if (inputField) {
#                     inputField.value = question;
#                     const event = new Event('input', { bubbles: true });
#                     inputField.dispatchEvent(event);
#                 }
#                 const submitButton = document.querySelector("button[data-testid='stButton']");
#                 if (submitButton) {
#                     submitButton.click();
#                 }
#             }
#         </script>
#         """,
#         unsafe_allow_html=True
#     )

#     # Sidebar navigation (top right tab-like buttons)
#     st.sidebar.title("Navigation")
#     st.sidebar.write("---")

#     # Define the navigation buttons with proper styling and hover effect
#     sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

#     selected_item = st.sidebar.radio("Go to", sidebar_items)

#     if selected_item == "Home":
#         st.title("Chat with Bot")
#         st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
#         st.write("---")

#         # Initialize ChatBot chain
#         chain = get_conversational_chain()

#         # Process PDF
#         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
#         if process_pdf(pdf_path):
#             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

#         # Suggested questions section
#         st.write("### Suggested Questions:")
#         suggested_questions = [
#             "What are the main skills of Sarvesh Udapurkar?",
#             "Can you summarize Sarvesh's work experience?",
#             "What projects has Sarvesh worked on?",
#             "What are Sarvesh's educational qualifications?",
#             "What achievements has Sarvesh accomplished?",
#             "What technical skills does Sarvesh possess?",
#             "Can you provide details about Sarvesh's internship experience?",
#             "What are the key highlights of Sarvesh's portfolio?",
#             "Describe Sarvesh's contributions to his previous projects.",
#             "What certifications does Sarvesh hold?"
#         ]

#         # Displaying questions as pills in a flex container
#         st.markdown('<div class="pill-container">', unsafe_allow_html=True)
#         for question in suggested_questions:
#             st.markdown(f'<div class="pill-button" onclick="setInputValue(\'{question}\')">{question}</div>', unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#         # Handle user input and show response
#         user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
#         if st.button("Ask"):
#             with st.spinner("Generating Response..."):
#                 try:
#                     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
#                     new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
#                     docs = new_db.similarity_search(user_question)

#                     response = chain(
#                         {"input_documents": docs, "question": user_question},
#                         return_only_outputs=True
#                     )
#                     st.text_area("Bot's Response", value=response["output_text"], height=300)
#                 except Exception as e:
#                     st.error(f"Error in ChatBot interaction: {str(e)}")

#     elif selected_item == "About Me":
#         st.title("About Me")
#         st.write("This is some dummy content for About Me.")

#     elif selected_item == "Experience":
#         st.title("Experience")
#         st.write("This is some dummy content for Experience.")

#     elif selected_item == "Technical Skills":
#         st.title("Technical Skills")
#         st.write("This is some dummy content for Technical Skills.")

#     elif selected_item == "Education":
#         st.title("Education")
#         st.write("This is some dummy content for Education.")

#     elif selected_item == "Projects":
#         st.title("Projects")
#         st.write("This is some dummy content for Projects.")

#     elif selected_item == "Achievements":
#         st.title("Achievements")
#         st.write("This is some dummy content for Achievements.")

#     elif selected_item == "Contact":
#         contact_form()

# if __name__ == "__main__":
#     main()


import streamlit as st
import os
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from contact import contact_form

load_dotenv()

# Function to process PDF and prepare text chunks
def process_pdf(pdf_path):
    if os.path.exists(pdf_path):
        pdf_reader = PdfReader(pdf_path)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
        chunks = text_splitter.split_text(text)
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        vector_store = FAISS.from_texts(chunks, embedding=embeddings)
        vector_store.save_local("faiss_index")
        return True
    else:
        st.error(f"PDF file not found at path: {pdf_path}")
        return False

# Function to get conversational chain for ChatBot
def get_conversational_chain():
    prompt_template = """
    Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
    provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
    Context:\n {context}?\n
    Question: \n{question}\n

    Answer:
    """

    model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)

    return chain

# Main function to setup Streamlit app
def main():
    st.set_page_config(page_title="Chat with Bot", layout="wide")

    # Define CSS for navigation tabs, social media icons, and pills
    st.markdown(
        """
        <style>
            .sidebar-content {
                padding-top: 20px;
            }
            .sidebar-item {
                padding: 10px 16px;
                margin-bottom: 5px;
                text-align: center;
                font-weight: bold;
                color: #fff;
                border: 1px solid #ccc;
                border-radius: 5px;
                transition: background-color 0.3s;
            }
            .sidebar-item:hover {
                background-color: #4CAF50;
            }
            .social-icons-container {
                display: flex;
                align-items: center;
                margin-top: 20px;
                margin-bottom: 20px;
            }
            .social-icon {
                margin: 0 10px;
                height: 32px; /* Adjust as needed */
                width: 32px; /* Adjust as needed */
                cursor: pointer; /* Add cursor pointer for clickable effect */
                transition: transform 0.3s; /* Smooth hover effect */
            }
            .social-icon:hover {
                transform: scale(1.1); /* Scale up on hover */
            }
            .contact-form {
                margin-top: 20px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 5px;
            }
            .contact-form input, .contact-form textarea {
                width: 100%;
                padding: 10px;
                margin-bottom: 10px;
                border-radius: 5px;
                border: 1px solid #ccc;
            }
            .contact-form button {
                background-color: #4CAF50;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
            }
            .contact-form button:hover {
                background-color: #45a049;
            }
            .response-text-area {
                resize: vertical;
                height: 300px; /* Increased height for better readability */
            }
            .pill-container {
                display: flex;
                flex-wrap: wrap;
                gap: 10px;
            }
            .pill-button {
                display: inline-block;
                margin: 5px;
                padding: 10px 20px;
                border-radius: 50px;
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                cursor: pointer;
                transition: background-color 0.3s;
            }
            .pill-button:hover {
                background-color: #45a049;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Sidebar navigation (top right tab-like buttons)
    st.sidebar.title("Navigation")
    st.sidebar.write("---")

    # Define the navigation buttons with proper styling and hover effect
    sidebar_items = ["Home", "About Me", "Experience", "Technical Skills", "Education", "Projects", "Achievements", "Contact"]

    selected_item = st.sidebar.radio("Go to", sidebar_items)

    if selected_item == "Home":
        st.title("Chat with Bot")
        st.write("Welcome to the Chatbot interface. You can ask questions and get responses here.")
        st.write("---")

        # Initialize ChatBot chain
        chain = get_conversational_chain()

        # Process PDF
        pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"
        
        if process_pdf(pdf_path):
            st.info("PDF Processed Successfully. Start asking a question if you have any query.")

        # Suggested questions section
        st.write("### Suggested Questions:")
        suggested_questions = [
            "What are the main skills of Sarvesh Udapurkar?",
            "Can you summarize Sarvesh's work experience?",
            "What projects has Sarvesh worked on?",
            "What are Sarvesh's educational qualifications?",
            "What achievements has Sarvesh accomplished?",
            "What technical skills does Sarvesh possess?",
            "Can you provide details about Sarvesh's internship experience?",
            "What are the key highlights of Sarvesh's portfolio?",
            "Describe Sarvesh's contributions to his previous projects.",
            "What certifications does Sarvesh hold?"
        ]

        # Displaying questions as pills in a flex container
        st.markdown('<div class="pill-container">', unsafe_allow_html=True)
        for question in suggested_questions:
            if st.button(question):
                st.session_state['user_question'] = question
                st.experimental_rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        # Handle user input and show response
        user_question = st.text_input("Type your question here", value=st.session_state.get('user_question', ''))
        if st.button("Ask"):
            with st.spinner("Generating Response..."):
                try:
                    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
                    new_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
                    docs = new_db.similarity_search(user_question)

                    response = chain(
                        {"input_documents": docs, "question": user_question},
                        return_only_outputs=True
                    )
                    st.text_area("Bot's Response", value=response["output_text"], height=300)
                except Exception as e:
                    st.error(f"Error in ChatBot interaction: {str(e)}")

    elif selected_item == "About Me":
        st.title("About Me")
        st.write("This is some dummy content for About Me.")

    elif selected_item == "Experience":
        st.title("Experience")
        st.write("This is some dummy content for Experience.")

    elif selected_item == "Technical Skills":
        st.title("Technical Skills")
        st.write("This is some dummy content for Technical Skills.")

    elif selected_item == "Education":
        st.title("Education")
        st.write("This is some dummy content for Education.")

    elif selected_item == "Projects":
        st.title("Projects")
        st.write("This is some dummy content for Projects.")

    elif selected_item == "Achievements":
        st.title("Achievements")
        st.write("This is some dummy content for Achievements.")

    elif selected_item == "Contact":
        contact_form()

if __name__ == "__main__":
    main()
