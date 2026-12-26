import streamlit as st
import os
from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    Settings
)
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.readers.file import DocxReader

st.set_page_config(
    page_title="Local Document Chat",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Local Document Chat")
st.write(
    "Upload your documents and ask questions "
)


# Set your local Ollama models globally
Settings.llm = Ollama(
    model="llama3.2:latest",  # You can also switch this to "llama3.1:8b" for deeper reasoning
    request_timeout=360.0
)

Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text:latest"
)
if "index" not in st.session_state:
    st.session_state.index = None

if "query_engine" not in st.session_state:
    st.session_state.query_engine = None

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

st.sidebar.header("Configuration")
top_k = st.sidebar.number_input(
    "Results to retrieve",
    min_value=1,
    value=3,
    step=1,
)

model_name = st.sidebar.selectbox(
    "Select LLM Model",
    [
        "llama3.2:latest",
        "llama3.1:8b"
    ]
)
st.subheader("1. Upload Documents")

uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["docx", "pdf", "txt", "md"],
    accept_multiple_files=True
)


if st.button("🚀 Process Documents", type="primary"):

    if not uploaded_files:

        st.warning("Please upload at least one document.")

    else:

        os.makedirs("data", exist_ok=True)

        # Clear previously uploaded files
        for filename in os.listdir("data"):
            file_path = os.path.join("data", filename)

            if os.path.isfile(file_path):
                os.remove(file_path)

        # Save uploaded files
        for uploaded_file in uploaded_files:

            file_path = os.path.join(
                "data",
                uploaded_file.name
            )

            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

        try:

            with st.spinner(
                "Reading documents and creating vector index..."
            ):

                reader = SimpleDirectoryReader(
                    input_dir="data",
                    file_extractor={
                        ".docx": DocxReader()
                    }
                )

                documents = reader.load_data()

                if not documents:
                    st.error("No readable content found.")
                    st.stop()

                index = VectorStoreIndex.from_documents(
                    documents
                )

                st.session_state.index = index

                st.session_state.uploaded_files = [
                    file.name for file in uploaded_files
                ]

                st.session_state.query_engine = index.as_query_engine(
                    similarity_top_k=top_k
                )

            st.success(
                f"Successfully processed {len(uploaded_files)} documents!"
            )

        except Exception as e:

            st.error(f"Error processing documents: {str(e)}")


# ----------------------------------
# Display Uploaded Documents
# ----------------------------------

if st.session_state.uploaded_files:

    st.subheader("2. Processed Documents")

    for file in st.session_state.uploaded_files:
        st.write(f"📄 {file}")


# ----------------------------------
# Question and Answer Section
# ----------------------------------

st.divider()

st.subheader("3. Ask Questions")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: List down the coding languages mentioned in the documents and provide a brief description of each."
)

if st.button("🔍 Get Answer"):

    if st.session_state.query_engine is None:

        st.warning(
            "Please upload and process documents first."
        )

    elif not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Generating answer..."):

                response = st.session_state.query_engine.query(
                    question
                )

            st.subheader("Answer")

            st.markdown(str(response))

        except Exception as e:

            st.error(f"Error generating answer: {str(e)}")


# ----------------------------------
# Footer
# ----------------------------------

st.divider()

st.caption(
    "Powered by Streamlit | LlamaIndex | Ollama"
)