import os

#openai 키 입력, OpenAI API 키를 환경 변수(os.environ)에 저장
os.environ["OPEN_API_KEY"] = "sk-proj-1234111lyzhcDArcsq14TTUOjtLT00Zvg3uS5BThuNDpEhmZ54eEelQXAzp22d3lemJZbv2iXMy-MoKTjT3BlbkFJt5HBN24vLXXO9qMhGxq5kqUFWiprtAlZDclS0VwHGHPzMuGbXZ1aSRkw7stwXWKs9JHBBN778A"
os.environ["USER_AGENT"] = "MyCustomUserAgent/1.0"

from langchain_ollama import OllamaLLM
# DeepSeek-R1 모델 로드
deepseek = OllamaLLM(model="deepseek-r1")

from langchain.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter #긴 문서를 작은 단위로 분할하는 클래스
from langchain.openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA #관련 문서를 검색하고 LLM을 통해 답변을 생성하는 클래스

# 웹 크롤링하여 텍스트 데이터(AI 관련 위키 문서) 가져오기
url = "https://ko.wikipedia.org/wiki/%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5"
# 웹 페이지의 내용을 가져와 랭체인 문서 객체로 변환
loader = WebBaseLoader(url)
# 문서 객체를 리스트 형태로 가져오기
documents = loader.load()

# 웹에서 가져온 문서(documents)를 500자 단위로 분할
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
split_docs = text_splitter.split_documents(documents)

# OpenAI 임베딩 모델 로드
embeddings = OpenAIEmbeddings()

# 분할된 문서를 벡터화하여 ChromaDB에 저장, 재사용 가능하도록 로컬 디스크에 저장
db = Chroma.from_documents(split_docs, embeddings, persist_directory="C:\\utils\\05.work\\my_study\\backend\\03. python\\llm\\rag\\chapter06\\data\\chroma_db")

# ChromaDB에서 검색할 retriever 생성
retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})

# Langchain Q&A 체인 설정
qa_chain = RetrievalQA.from_chain_type(
    llm=deepseek,
    retriever=retriever,
    chain_type="stuff", # 검색된 데이터를 하나의 입력으로 합쳐서 LLM에 전달
)

# 사용자 질문 입력, 결과 반환을 위한 검색 및 답변 생성
query = "RAG란?"
response = qa_chain.invoke(query)

print("답변: ")
print(response)
