# packages: langchain langchain-core
# task: chatbot chain with memory using a fake model
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

model = FakeListChatModel(responses=["Hi Sam!", "Your name is Sam.", "Goodbye!"])

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {tone} assistant."),
    MessagesPlaceholder("history"),
    ("human", "{input}"),
])

chain = prompt | model | StrOutputParser()

store: dict[str, InMemoryChatMessageHistory] = {}


def get_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


chat = RunnableWithMessageHistory(
    chain, get_history, input_messages_key="input", history_messages_key="history"
)
config = {"configurable": {"session_id": "abc"}}

for question in ["I'm Sam", "What is my name?", "Bye"]:
    answer = chat.invoke({"input": question, "tone": "friendly"}, config=config)
    print(f"> {question}\n{answer}")

for message in store["abc"].messages:
    print(message.type, ":", message.content)
