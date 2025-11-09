# # # # # # import streamlit as st
# # # # # # import os
# # # # # # from PyPDF2 import PdfReader
# # # # # # from langchain.text_splitter import RecursiveCharacterTextSplitter
# # # # # # from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
# # # # # # from langchain_community.vectorstores import FAISS
# # # # # # from langchain.chains.question_answering import load_qa_chain
# # # # # # from langchain.prompts import PromptTemplate
# # # # # # from dotenv import load_dotenv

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
# # # # # #     st.set_page_config("Chat with Bot", layout="wide")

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
# # # # # #                 justify-content: center;
# # # # # #                 align-items: center;
# # # # # #                 margin-top: 20px;
# # # # # #                 margin-bottom: 20px;
# # # # # #             }
# # # # # #             .social-icon {
# # # # # #                 margin: 0 10px;
# # # # # #                 height: 32px; /* Adjust as needed */
# # # # # #                 width: auto; /* Maintain aspect ratio */
# # # # # #             }
# # # # # #             .contact-form {
# # # # # #                 margin-top: 20px;
# # # # # #                 padding: 20px;
# # # # # #                 border: 1px solid #ccc;
# # # # # #                 border-radius: 5px;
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
# # # # # #         user_question = st.text_input("Type your question here")

# # # # # #         if st.button("Chat with Bot"):
# # # # # #             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

# # # # # #             if process_pdf(pdf_path):
# # # # # #                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # # # #             # Initialize ChatBot chain
# # # # # #             chain = get_conversational_chain()

# # # # # #             # Handle user input and show response
# # # # # #             if st.button("Submit"):
# # # # # #                 if user_question:
# # # # # #                     with st.spinner("Generating Response..."):
# # # # # #                         try:
# # # # # #                             embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # # #                             new_db = FAISS.load_local("faiss_index", embeddings)
# # # # # #                             docs = new_db.similarity_search(user_question)

# # # # # #                             response = chain(
# # # # # #                                 {"input_documents": docs, "question": user_question},
# # # # # #                                 return_only_outputs=True
# # # # # #                             )
# # # # # #                             st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # # #                         except Exception as e:
# # # # # #                             st.error(f"Error in ChatBot interaction: {str(e)}")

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
# # # # # #         st.title("Contact")
# # # # # #         st.write("Use the form below to get in touch:")
# # # # # #         your_name = st.text_input("Your Name")
# # # # # #         your_email = st.text_input("Your Email")
# # # # # #         your_message = st.text_area("Your Message", height=150)
# # # # # #         if st.button("Send"):
# # # # # #             # Logic to send email or handle form submission
# # # # # #             if your_name and your_email and your_message:
# # # # # #                 st.success("Message sent successfully!")
# # # # # #                 # Here you can add logic to send email to your Gmail
# # # # # #                 # Replace this with actual email sending logic
# # # # # #             else:
# # # # # #                 st.error("Please fill out all fields.")

# # # # # #         # Social media icons
# # # # # #         # st.markdown("### Social Media", unsafe_allow_html=True)
# # # # # #         # social_media = {
# # # # # #         #     "LinkedIn": {"url": "https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/", "icon_path": "linkedin.png"},
# # # # # #         #     "GitHub": {"url": "https://github.com/sarveshjain2002", "icon_path": "GitHub.png"},
# # # # # #         #     "Gmail": {"url": "mailto:udapurkarsarvesh@gmail.com", "icon_path": "Gmail.png"},
# # # # # #         # }
# # # # # #         # st.markdown('<div class="social-icons-container">', unsafe_allow_html=True)
# # # # # #         # for name, info in social_media.items():
# # # # # #         #     icon_path = f"D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/{info['icon_path']}"
# # # # # #         #     st.markdown(
# # # # # #         #         f'<a href="{info["url"]}" target="_blank"><img src="{icon_path}" class="social-icon"></a>', 
# # # # # #         #         unsafe_allow_html=True
# # # # # #         #     )
# # # # # #         # st.markdown('</div>', unsafe_allow_html=True)

# # # # # #         icon_names = ["LinkedIn.png", "GitHub.png", "Gmail.png"]

# # # # # #         col1, col2, col3 = st.columns(3)  # Create three columns

# # # # # #         for icon, col in zip(icon_names, [col1, col2, col3]):
# # # # # #             col.image(icon, width=54)  # Display each icon in its corresponding column
        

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
# # # # #                 justify-content: center;
# # # # #                 align-items: center;
# # # # #                 margin-top: 20px;
# # # # #                 margin-bottom: 20px;
# # # # #             }
# # # # #             .social-icon {
# # # # #                 margin: 0 10px;
# # # # #                 height: 32px; /* Adjust as needed */
# # # # #                 width: auto; /* Maintain aspect ratio */
# # # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # # #             }
# # # # #             .contact-form {
# # # # #                 margin-top: 20px;
# # # # #                 padding: 20px;
# # # # #                 border: 1px solid #ccc;
# # # # #                 border-radius: 5px;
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
# # # # #         user_question = st.text_input("Type your question here")

# # # # #         if st.button("Chat with Bot"):
# # # # #             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

# # # # #             if process_pdf(pdf_path):
# # # # #                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # # #             # Initialize ChatBot chain
# # # # #             chain = get_conversational_chain()

# # # # #             # Handle user input and show response
# # # # #             if user_question:
# # # # #                 with st.spinner("Generating Response..."):
# # # # #                     try:
# # # # #                         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # # #                         new_db = FAISS.load_local("faiss_index", embeddings)
# # # # #                         docs = new_db.similarity_search(user_question)

# # # # #                         response = chain(
# # # # #                             {"input_documents": docs, "question": user_question},
# # # # #                             return_only_outputs=True
# # # # #                         )
# # # # #                         st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # # #                     except Exception as e:
# # # # #                         st.error(f"Error in ChatBot interaction: {str(e)}")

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
# # # # #         st.title("Contact")
# # # # #         st.image("LinkedIn.png", width=24)
# # # # #         st.markdown("[LinkedIn](https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/)")

# # # # #         st.image("GitHub.png", width=24)
# # # # #         st.markdown("[GitHub](https://github.com/sarveshjain2002)")

# # # # #         st.image("Gmail.png", width=24)
# # # # #         st.markdown("[Gmail](mailto:udapurkarsarvesh@gmail.com)")

# # # # #         st.write("Use the form below to get in touch:")
# # # # #         with st.form(key="contact_form"):
# # # # #             your_name = st.text_input("Your Name")
# # # # #             your_email = st.text_input("Your Email")
# # # # #             your_message = st.text_area("Your Message", height=150)
# # # # #             submit_button = st.form_submit_button("Send")

# # # # #             if submit_button:
# # # # #                 if your_name and your_email and your_message:
# # # # #                     st.success("Message sent successfully!")
# # # # #                     # Here you can add logic to send email to your Gmail
# # # # #                     # Replace this with actual email sending logic
# # # # #                 else:
# # # # #                     st.error("Please fill out all fields.")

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
# # # #                 justify-content: center;
# # # #                 align-items: center;
# # # #                 margin-top: 20px;
# # # #                 margin-bottom: 20px;
# # # #             }
# # # #             .social-icon {
# # # #                 margin: 0 10px;
# # # #                 height: 32px; /* Adjust as needed */
# # # #                 width: auto; /* Maintain aspect ratio */
# # # #                 cursor: pointer; /* Add cursor pointer for clickable effect */
# # # #             }
# # # #             .contact-form {
# # # #                 margin-top: 20px;
# # # #                 padding: 20px;
# # # #                 border: 1px solid #ccc;
# # # #                 border-radius: 5px;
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
# # # #         user_question = st.text_input("Type your question here")

# # # #         if st.button("Chat with Bot"):
# # # #             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

# # # #             if process_pdf(pdf_path):
# # # #                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # # #             # Initialize ChatBot chain
# # # #             chain = get_conversational_chain()

# # # #             # Handle user input and show response
# # # #             if user_question:
# # # #                 with st.spinner("Generating Response..."):
# # # #                     try:
# # # #                         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # # #                         new_db = FAISS.load_local("faiss_index", embeddings)
# # # #                         docs = new_db.similarity_search(user_question)

# # # #                         response = chain(
# # # #                             {"input_documents": docs, "question": user_question},
# # # #                             return_only_outputs=True
# # # #                         )
# # # #                         st.text_area("Bot's Response", value=response["output_text"], height=300)
# # # #                     except Exception as e:
# # # #                         st.error(f"Error in ChatBot interaction: {str(e)}")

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
# # # #         st.title("Contact")
# # # #         st.write("Connect with me on social media:")

# # # #         # Social media links
# # # #         st.markdown("""
# # # #             <div class="social-icons-container">
# # # #                 <a href="https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/" target="_blank">
# # # #                     <img src="D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/linkedin.png" class="social-icon" alt="LinkedIn">
# # # #                 </a>
# # # #                 <a href="https://github.com/sarveshjain2002" target="_blank">
# # # #                     <img src="D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/GitHub.png" class="social-icon" alt="GitHub">
# # # #                 </a>
# # # #                 <a href="mailto:udapurkarsarvesh@gmail.com" target="_blank">
# # # #                     <img src="D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Gmail.png" class="social-icon" alt="Gmail">
# # # #                 </a>
# # # #             </div>
# # # #             """, unsafe_allow_html=True)

# # # #         st.write("Use the form below to get in touch:")
# # # #         with st.form(key="contact_form"):
# # # #             your_name = st.text_input("Your Name")
# # # #             your_email = st.text_input("Your Email")
# # # #             your_message = st.text_area("Your Message", height=150)
# # # #             submit_button = st.form_submit_button("Send")

# # # #             if submit_button:
# # # #                 if your_name and your_email and your_message:
# # # #                     st.success("Message sent successfully!")
# # # #                     # Here you can add logic to send email to your Gmail
# # # #                     # Replace this with actual email sending logic
# # # #                 else:
# # # #                     st.error("Please fill out all fields.")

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
# # #                 justify-content: center;
# # #                 align-items: center;
# # #                 margin-top: 20px;
# # #                 margin-bottom: 20px;
# # #             }
# # #             .social-icon {
# # #                 margin: 0 15px;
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
# # #             .response-text-area {
# # #                 resize: vertical;
# # #                 height: 300px; /* Increased height for better readability */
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
# # #         user_question = st.text_input("Type your question here")

# # #         if st.button("Chat with Bot"):
# # #             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

# # #             if process_pdf(pdf_path):
# # #                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# # #             # Initialize ChatBot chain
# # #             chain = get_conversational_chain()

# # #             # Handle user input and show response
# # #             if user_question:
# # #                 with st.spinner("Generating Response..."):
# # #                     try:
# # #                         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# # #                         new_db = FAISS.load_local("faiss_index", embeddings)
# # #                         docs = new_db.similarity_search(user_question)

# # #                         response = chain(
# # #                             {"input_documents": docs, "question": user_question},
# # #                             return_only_outputs=True
# # #                         )
# # #                         st.text_area("Bot's Response", value=response["output_text"], height=300)
# # #                     except Exception as e:
# # #                         st.error(f"Error in ChatBot interaction: {str(e)}")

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
# # #         st.title("Contact")
# # #         st.write("Connect with me on social media:")

# # #         # Social media links
# # #         st.markdown("""
# # #             <div class="social-icons-container">
# # #                 <a href="https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/" target="_blank">
# # #                     <img src="https://image.flaticon.com/icons/png/512/174/174857.png" class="social-icon" alt="LinkedIn">
# # #                 </a>
# # #                 <a href="https://github.com/sarveshjain2002" target="_blank">
# # #                     <img src="https://image.flaticon.com/icons/png/512/25/25231.png" class="social-icon" alt="GitHub">
# # #                 </a>
# # #                 <a href="mailto:udapurkarsarvesh@gmail.com" target="_blank">
# # #                     <img src="https://image.flaticon.com/icons/png/512/281/281769.png" class="social-icon" alt="Gmail">
# # #                 </a>
# # #             </div>
# # #             """, unsafe_allow_html=True)

# # #         st.write("Use the form below to get in touch:")
# # #         with st.form(key="contact_form"):
# # #             your_name = st.text_input("Your Name")
# # #             your_email = st.text_input("Your Email")
# # #             your_message = st.text_area("Your Message", height=150)
# # #             submit_button = st.form_submit_button("Send")

# # #             if submit_button:
# # #                 if your_name and your_email and your_message:
# # #                     st.success("Message sent successfully!")
# # #                     # Here you can add logic to send email to your Gmail
# # #                     # Replace this with actual email sending logic
# # #                 else:
# # #                     st.error("Please fill out all fields.")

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
# #             .response-text-area {
# #                 resize: vertical;
# #                 height: 300px; /* Increased height for better readability */
# #             }
# #         </style>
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
# #         user_question = st.text_input("Type your question here")

# #         if st.button("Chat with Bot"):
# #             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

# #             if process_pdf(pdf_path):
# #                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

# #             # Initialize ChatBot chain
# #             chain = get_conversational_chain()

# #             # Handle user input and show response
# #             if user_question:
# #                 with st.spinner("Generating Response..."):
# #                     try:
# #                         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
# #                         new_db = FAISS.load_local("faiss_index", embeddings)
# #                         docs = new_db.similarity_search(user_question)

# #                         response = chain(
# #                             {"input_documents": docs, "question": user_question},
# #                             return_only_outputs=True
# #                         )
# #                         st.text_area("Bot's Response", value=response["output_text"], height=300)
# #                     except Exception as e:
# #                         st.error(f"Error in ChatBot interaction: {str(e)}")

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
# #         st.title("Contact")
# #         st.write("Connect with me on social media:")

# #         # Social media links
# #         st.markdown("""
# #             <div class="social-icons-container">
# #                 <a href="https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/" target="_blank">
# #                     <img src="https://image.flaticon.com/icons/png/512/174/174857.png" class="social-icon" alt="LinkedIn">
# #                 </a>
# #                 <a href="https://github.com/sarveshjain2002" target="_blank">
# #                     <img src="https://image.flaticon.com/icons/png/512/25/25231.png" class="social-icon" alt="GitHub">
# #                 </a>
# #                 <a href="mailto:udapurkarsarvesh@gmail.com" target="_blank">
# #                     <img src="https://image.flaticon.com/icons/png/512/281/281769.png" class="social-icon" alt="Gmail">
# #                 </a>
# #             </div>
# #             """, unsafe_allow_html=True)

# #         st.write("Use the form below to get in touch:")
# #         with st.form(key="contact_form"):
# #             your_name = st.text_input("Your Name")
# #             your_email = st.text_input("Your Email")
# #             your_message = st.text_area("Your Message", height=150)
# #             submit_button = st.form_submit_button("Send")

# #             if submit_button:
# #                 if your_name and your_email and your_message:
# #                     st.success("Message sent successfully!")
# #                     # Here you can add logic to send email to your Gmail
# #                     # Replace this with actual email sending logic
# #                 else:
# #                     st.error("Please fill out all fields.")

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

#     # Define CSS for navigation tabs and social media icons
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
#             .response-text-area {
#                 resize: vertical;
#                 height: 300px; /* Increased height for better readability */
#             }
#         </style>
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
#         user_question = st.text_input("Type your question here")

#         if st.button("Chat with Bot"):
#             pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

#             if process_pdf(pdf_path):
#                 st.info("PDF Processed Successfully. Start asking a question if you have any query.")

#             # Initialize ChatBot chain
#             chain = get_conversational_chain()

#             # Handle user input and show response
#             if user_question:
#                 with st.spinner("Generating Response..."):
#                     try:
#                         embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
#                         new_db = FAISS.load_local("faiss_index", embeddings)
#                         docs = new_db.similarity_search(user_question)

#                         response = chain(
#                             {"input_documents": docs, "question": user_question},
#                             return_only_outputs=True
#                         )
#                         st.text_area("Bot's Response", value=response["output_text"], height=300)
#                     except Exception as e:
#                         st.error(f"Error in ChatBot interaction: {str(e)}")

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
#         st.title("Contact")
#         st.write("Connect with me on social media:")

#         # Social media links
#         st.markdown("""
#             <div class="social-icons-container">
#                 <a href="https://www.linkedin.com/in/sarvesh-udapurkar-30a6a4196/" target="_blank">
#                     <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" class="social-icon" alt="LinkedIn">
#                 </a>
#                 <a href="https://github.com/sarveshjain2002" target="_blank">
#                     <img src="https://cdn.jim-nielsen.com/macos/128/github-desktop-2021-05-20.png" class="social-icon" alt="GitHub">
#                 </a>
#                 <a href="mailto:udapurkarsarvesh@gmail.com" target="_blank">
#                     <img src="https://cdn-icons-png.flaticon.com/512/732/732200.png" class="social-icon" alt="Gmail">
#                 </a>
#             </div>
#             """, unsafe_allow_html=True)

#         st.write("Use the form below to get in touch:")
#         with st.form(key="contact_form"):
#             your_name = st.text_input("Your Name")
#             your_email = st.text_input("Your Email")
#             your_message = st.text_area("Your Message", height=150)
#             submit_button = st.form_submit_button("Send")

#             if submit_button:
#                 if your_name and your_email and your_message:
#                     st.success("Message sent successfully!")
#                     # Here you can add logic to send email to your Gmail
#                     # Replace this with actual email sending logic
#                 else:
#                     st.error("Please fill out all fields.")

# if __name__ == "__main__":
#     main()


