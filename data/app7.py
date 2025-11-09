import streamlit as st
import os
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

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
    st.set_page_config("Chat with Bot", layout="wide")

    # # Define CSS for navigation tabs
    # st.markdown(
    #     """
    #     <style>
    #         .sidebar-content {
    #             padding-top: 20px;
    #         }
    #         .sidebar-item {
    #             padding: 10px 16px;
    #             margin-bottom: 5px;
    #             text-align: center;
    #             font-weight: bold;
    #             color: #333;
    #             border: 1px solid #ccc;
    #             border-radius: 5px;
    #             transition: background-color 0.3s;
    #         }
    #         .sidebar-item:hover {
    #             background-color: #4CAF52;
    #             color: #fff;
    #         }
    #         .social-icons-container {
    #             display: flex;
    #             justify-content: center;
    #             margin-top: 20px;
    #         }
    #         .social-icon {
    #             margin: 0 10px;
    #             height: 32px; /* Adjust as needed */
    #             width: auto; /* Maintain aspect ratio */
    #         }
    #     </style>
    #     """,
    #     unsafe_allow_html=True
    # )
    
    # Define CSS for navigation tabs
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
                justify-content: center;
                margin-top: 20px;
            }
            .social-icon {
                margin: 0 10px;
                height: 32px; /* Adjust as needed */
                width: auto; /* Maintain aspect ratio */
            }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Sidebar navigation (top right tab-like buttons)
    st.sidebar.title("Navigation")
    st.sidebar.write("---")

    # Define the navigation buttons with proper styling and hover effect
    # st.sidebar.markdown('<div class="sidebar-content">')

    st.sidebar.markdown('<div class="sidebar-item">About Me</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Experience</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Technical Skills</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Education</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Projects</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Achievements</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-item">Contact</div>', unsafe_allow_html=True)

    st.sidebar.markdown('</div>', unsafe_allow_html=True)

    st.sidebar.write("---")
    
    # Social media icons (right top corner)
    st.sidebar.markdown("### Social Media")
    icon_names = ["GitHub.png", "Gmail.png", "LinkedIn.png"]

    # Display icons in a row
    # st.sidebar.markdown('<div class="social-icons-container">')
    for icon in icon_names:
        st.sidebar.image(f"D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/{icon}", width=32)
    st.sidebar.markdown('</div>', unsafe_allow_html=True)

    # Centered content area for Chat with Bot
    # st.title("Greetings, Human! 👋 I'm Chatbot, an AI trained to answer questions about Sarvesh.")
    # st.write("Curious about his projects, skills, or anything else? Just ask! 😉")
    # st.write("---")
    st.title("Greetings, Human! 👋 I'm Chatbot, created by Sarvesh Udapurkar.")
    st.write("An AI trained to answer questions, curious about his projects, skills, or anything else? Just ask! 😉")
    st.write("---")

    st.header("Ask a Question")
    user_question = st.text_input("", key="user_question")

    # Check if "Chat with Bot" button is clicked
    if st.sidebar.button("Chat with Bot"):
        pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

        if process_pdf(pdf_path):
            st.info("PDF Processed Successfully. Start asking a question if you have any query.")

        # Initialize ChatBot chain
        chain = get_conversational_chain()

        # Handle user input and show response
        if st.button("Submit", key="submit_button"):
            if user_question:
                with st.spinner("Generating Response..."):
                    try:
                        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
                        new_db = FAISS.load_local("faiss_index", embeddings)
                        docs = new_db.similarity_search(user_question)

                        response = chain(
                            {"input_documents": docs, "question": user_question},
                            return_only_outputs=True
                        )
                        st.text_area("Bot's Response", value=response["output_text"], height=200)
                    except Exception as e:
                        st.error(f"Error in ChatBot interaction: {str(e)}")

if __name__ == "__main__":
    main()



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
#     st.set_page_config("Chat with Bot", layout="wide")

#     # Define CSS for navigation tabs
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
#                 justify-content: center;
#                 margin-top: 20px;
#                 margin-bottom: 20px; /* Added margin bottom for spacing */
#             }
#             .social-icon {
#                 margin: 0 10px;
#                 height: 32px; /* Adjust as needed */
#                 width: auto; /* Maintain aspect ratio */
#             }
#             .chat-button {
#                 margin-bottom: 10px; /* Added margin bottom for spacing */
#             }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

#     # Sidebar navigation (top right tab-like buttons)
#     st.sidebar.title("Navigation")
#     st.sidebar.write("---")

#     # Chat with Bot button above About Me
#     st.sidebar.button("Chat with Bot")

#     # Define the navigation buttons with proper styling and hover effect
#     # st.sidebar.markdown('<div class="sidebar-content">')
#     st.sidebar.markdown('<div class="sidebar-item">About Me</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Experience</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Technical Skills</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Education</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Projects</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Achievements</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-item">Contact</div>', unsafe_allow_html=True)
#     st.sidebar.markdown('</div>', unsafe_allow_html=True)

#     st.sidebar.write("---")
    
#     # Social media icons (right top corner)
#     st.sidebar.markdown("### Social Media")
#     icon_names = ["GitHub.png", "Gmail.png", "LinkedIn.png"]

#     # Display icons in a row
#     # st.sidebar.markdown('<div class="social-icons-container">')
#     for icon in icon_names:
#         st.sidebar.image(f"D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/{icon}", width=32)
#     st.sidebar.markdown('</div>', unsafe_allow_html=True)

#     # Centered content area for Chat with Bot
#     st.title("Greetings, Human! 👋 I'm Chatbot, created by Sarvesh Udapurkar.")
#     st.write("An AI trained to answer questions, curious about his projects, skills, or anything else? Just ask! 😉")
#     st.write("---")

#     st.header("Ask a Question")
#     user_question = st.text_input("", key="user_question")

#     # Check if "Chat with Bot" button is clicked
#     if st.sidebar.button("Chat with Bot"):
#         pdf_path = "D:/A FULL ENGINEERING DATA/1.GenAI/Portfolio_Gemini_/Sarvesh_Udapurkar_6M_Intern_TCS_GenAI.pdf"

#         if process_pdf(pdf_path):
#             st.info("PDF Processed Successfully. Start asking a question if you have any query.")

#         # Initialize ChatBot chain
#         chain = get_conversational_chain()

#         # Handle user input and show response
#         if st.button("Submit", key="submit_button"):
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
#                         st.text_area("Bot's Response", value=response["output_text"], height=200)
#                     except Exception as e:
#                         st.error(f"Error in ChatBot interaction: {str(e)}")

# if __name__ == "__main__":
#     main()
