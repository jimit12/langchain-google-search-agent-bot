## LLM
## Tools - Google Search Tool
## Agents
## Memory
## Streaming
## Web Interface


from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langgraph.checkpoint.memory import MemorySaver
from langchain.agents import create_agent
import streamlit as st

## Creating LLM
llm = ChatGroq(model="openai/gpt-oss-20b")

## Using Google Search Tool
search = GoogleSerperAPIWrapper()
tools = [search.run]

# Creating Memory
memory = MemorySaver()

## Solving memory issue
if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history = []


# Creating an agent
agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory, ## Solving memory issue
    system_prompt="You are amazing AI Agent and can search on google as well"
)

## Calling an agent with 2 main parameters : 
## messages : It is a list of role : content where user can provide their prompts
## configurable : This parameter is used for sending history of conversations
response = agent.invoke({"messages":[{"role":"user", "content":"WHo is PM of India"},{"role":"user","content":"What is he's age?"}]},
                        {"configurable":{"thread_id":"jimit"}}
                        )

print(response["messages"][-1].text)


#### Building Web Interface

for message in st.session_state.history :
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

st.subheader("Quick Answer : Answering your queries in seconds")
query = st.chat_input("You can ask anything")

if query:
    st.chat_message("user").markdown(query)
    st.session_state.history.append({"role":"user", "content":query})
    response = agent.invoke({"messages":[{"role":"user", "content":query}]},
                        {"configurable":{"thread_id":"jimit"}}
                        )
    
    answer = response["messages"][-1].text
    st.session_state.history.append({"role":"ai", "content":answer})
    st.chat_message("ai").markdown(answer)
    
