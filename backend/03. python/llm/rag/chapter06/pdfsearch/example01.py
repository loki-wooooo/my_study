import os

#openai 키 입력, OpenAI API 키를 환경 변수(os.environ)에 저장
os.environ["OPEN_API_KEY"] = "sk-proj-1234111lyzhcDArcsq14TTUOjtLT00Zvg3uS5BThuNDpEhmZ54eEelQXAzp22d3lemJZbv2iXMy-MoKTjT3BlbkFJt5HBN24vLXXO9qMhGxq5kqUFWiprtAlZDclS0VwHGHPzMuGbXZ1aSRkw7stwXWKs9JHBBN778A"

from langchain_ollama import OllamaLLM

# DeepSeek-R1 모델 로드
deepseek = OllamaLLM(model="deepseek-r1")

from langchain.document_loaders import PyPDFLoader
docs = [] # 추출된 문서를 저장할 리스트를 초기화

loader = PyPDFLoader("C:\\utils\\05.work\\my_study\\backend\\03. python\\llm\\rag\\chapter06\\data\\succulent.pdf")

# PDF에서 텍스트 데이터를 추출하여 텍스트 데이터로 반환
text_content = loader.load()

# PDF의 각 페이지를 하나씩 가져와 docs에 저장
for doc in text_content:
    docs.append(doc)
print(docs[0].page_content[:100]) # 첫 번쨰 페이지의 처음 100자 출력
print(docs[0].metadata) # 첫 번째 페이지의 메타데이터 출력

from langchain.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.text_splitter import CharacterTextSplitter

# 문서 분할(텍스트를 작은 단위로 나누기)
text_splitter = CharacterTextSplitter(
    separator="\n\n", # 문단 단위로 분할
    chunk_size=100, # 분할된 텍스트의 최대 길이
    chunk_overlap=10, # 분할된 텍스트의 겹치는 길이
    length_function=len, # 텍스트 길이를 계산하는 함수
    is_separator_regex=False, # 정규 표현식을 사용하여 구분자를 인식
)

# text_content에서 텍스트를 가져와 분할
splits = text_splitter.split_documents(text_content) #문서들을 앞에서 설정한 청킹 기준에 따라 각각 작은 문서(Chunk)로 분할하는 함수
# 문서를 FAISS가 처리할 수 있도록 텍스트(page_content)만 추출해서 texts에 저장
texts = [doc.page_content for doc in splits]

# OpenAI 임베딩 모델 로드
embeddings = OpenAIEmbeddings()

# 변환된 벡터를 FAISS 벡터 데이터베이스에 저장
vectorstore = FAISS.from_texts(texts, embeddings)

#FAISS 벡터 인덱스를 로컬 파일에 저장
vectorstore.save_local("C:\\utils\\05.work\\my_study\\backend\\03. python\\llm\\rag\\chapter06\\data\\faiss_index")

from langchain_core.propmts import PromptTemplate
# PromptTemplate을 사용하여 검색된 문서와 사용자 질문을 LLM에 전달할 수 있는 프롬프트를 생성
custom_prompt_template = PromptTemplate(
    template = """당신은 다육이를 키우는 정보를 제공하는 챗봇입니다.
    
    {context}
    
    제공된 소스 데이터만 사용하여 고객의 질문에 답하세요.
    모르겠다면 "잘 모르겠습니다."라고 답하세요.
    친절하고 예의 바르며 전문적인 어조를 사용하세요.
    답변은 간결하게 유지하세요.
    
    질문: {question}
    
    답변:
    """,
    input_variables=["context"]
)

# 프롬프트를 랭체인 체인에 전달
chain_type_kwargs = {"prompt": custom_prompt_template} 

# FAISS 데이터베이스 로드
retriever = FAISS.load_local("C:\\utils\\05.work\\my_study\\backend\\03. python\\llm\\rag\\chapter06\\data\\faiss_index"
                             , OpenAIEmbeddings() # 데이터 임베딩(백터화)
                             , allow_dangerous_deserialization=True 
                             ).as_retriever(search_type="similarity", search_kwargs={"k": 8})

from langchain.chains import RetrievalQA

qa_chain = RetrievalQA.from_chain_type(
    llm=deepseek, # LLM 모델
    chain_type="stuff", # 검색된 데이터를 하나의 입력으로 합쳐서 LLM에 전달
    retriever=retriever, # 검색된 데이터를 가져오는 retriever
    chain_type_kwargs=chain_type_kwargs # 프롬프트 전달
)

# 사용자의 질문을 입력하여 검색 및 은답 생성
query = "겨울철 다육이 키우는 방법은?"
result = qa_chain({"query": query})

print(response);