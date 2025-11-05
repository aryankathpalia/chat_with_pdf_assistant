import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
import os
import base64


from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain_community.embeddings import HuggingFaceInstructEmbeddings
from langchain_text_splitters import CharacterTextSplitter

from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq


from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.memory import ConversationBufferMemory

from ui_theme import apply_custom_theme  #imported theme function
from htmlTemplates import css, bot_template, user_template

# ---------------------- PDF Handling ---------------------- #
def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return splitter.split_text(text)

def get_vectorstore(chunks):
    #embeddings = OpenAIEmbeddings()
    embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
    return FAISS.from_texts(texts=chunks, embedding=embeddings)

def get_conversation_chain(vectorstore):
    groq_api_key = os.getenv("GROQ_API_KEY")

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        api_key=groq_api_key
    )

    # Conversation memory
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    # FIXED PROMPT — added {context}
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that answers questions based on the provided context."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "Context:\n{context}\n\nQuestion: {input}")
    ])

    # Create document chain to process retrieved docs
    document_chain = create_stuff_documents_chain(llm, prompt)

    # Final retrieval chain (replacement for ConversationalRetrievalChain)
    retrieval_chain = create_retrieval_chain(
        retriever=vectorstore.as_retriever(),
        combine_docs_chain=document_chain
    )

    # Wrap in a callable that uses memory
    def conversation(inputs):
        query = inputs["question"]
        history = memory.load_memory_variables({}).get("chat_history", [])
        result = retrieval_chain.invoke({"input": query, "chat_history": history})
        memory.save_context({"input": query}, {"output": result["answer"]})
        return {"answer": result["answer"], "chat_history": memory.chat_memory.messages}


    return conversation



def handle_userinput(user_question):
    if st.session_state.conversation is None:
        st.warning("❗ Please upload and process PDFs first!")
        return

    # Get response from the conversation chain
    response = st.session_state.conversation({'question': user_question})

    # Store chat history in session
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.session_state.chat_history = response.get("chat_history", [])

    # Display the full chat history
    for i, message in enumerate(st.session_state.chat_history):
        if message.type == "human":
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)


def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()


# ---------------------- Main App ---------------------- #
def main():
    
    st.set_page_config(
        page_title="ZehnAI",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    load_dotenv()


    # ---------------------- Apply Custom Theme ---------------------- 
    apply_custom_theme()
    st.markdown(css, unsafe_allow_html=True)

    
    # ---------------------- Initialize session ---------------------- 
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    if "uploaded_files" not in st.session_state:
        st.session_state.uploaded_files = []
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []




    # ---------------------- Sidebar ---------------------- 
    with st.sidebar:
        st.header("Upload PDFs")
        pdf_docs = st.file_uploader(
            "Select PDF files",
            type=["pdf"],
            accept_multiple_files=True
        )

        if pdf_docs:
            st.session_state.uploaded_files = [pdf.name for pdf in pdf_docs]

        if st.button("Process PDFs"):
            if pdf_docs:
                # make main logo spin
                st.markdown("""
                    <style>
                        #main-logo {
                            animation: spin 1s linear infinite !important;
                        }
                    </style>
                """, unsafe_allow_html=True)

                with st.spinner("Processing PDFs..."):
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    vectorstore = get_vectorstore(text_chunks)
                    st.session_state.vectorstore = vectorstore
                    st.session_state.conversation = get_conversation_chain(vectorstore)

                # stop spinning after done
                st.markdown("""
                    <style>
                        #main-logo {
                            animation: none !important;
                        }
                    </style>
                """, unsafe_allow_html=True)

                st.success(f"✅ Vector store created with {len(text_chunks)} chunks!")
            else:
                st.warning("Please upload at least one PDF.")


        st.markdown("---")
        st.header("Uploaded Documents")
        if st.session_state.uploaded_files:
            for file in st.session_state.uploaded_files:
                st.write(f"📄 {file}")
        else:
            st.write("No files uploaded yet.")

        st.markdown("---")
        if st.button("Clear Chat"):
            st.session_state.conversation = None
            st.success("Chat cleared!")

        st.markdown("---")
        st.subheader("Tips")
        st.info("💡 Upload PDFs and click 'Process PDFs'. Then ask questions in the chat box below.")

    # ---------------------- Main Chat Area ---------------------- #
    logo_data = get_base64_image("assets/logo3.png")
    

    st.markdown(
    """
    <style>
    /* try a small negative margin or remove top margin entirely */
    .stTextInput, div[data-testid="stTextInput"], div[data-testid="stTextInput"] > div {
        margin-top: -10px !important;
        padding-top: 0px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

    st.markdown(f"""
        <div style="
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 15px;
            margin-top: 30px;
          margin-bottom: 20px;
        ">
            <img src="data:image/png;base64,{logo_data}" width="80" id="main-logo" style="margin-right: 10px;">
            <h1 style="margin: 0; font-size: 2.3rem; color: #00897B; font-weight: 700;">
                Zehn AI: Your PDF Chat Assistant
            </h1>
        </div>
    """, unsafe_allow_html=True)


    # custom label rendered by us (controls size exactly)
    st.markdown('<div style="font-size:1.1rem; font-weight:600; margin-bottom:0px;">Ask a question about your documents:</div>', unsafe_allow_html=True)

    # use an empty label for the actual input and provide a placeholder
    user_question = st.text_input("", key="user_question", placeholder="Type your question here and press Enter")

    if user_question:
        handle_userinput(user_question)

    

if __name__ == "__main__":
    main()
