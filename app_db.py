from agentic_chatbot_db_backend import chatbot, get_all_threads
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import streamlit as st
import uuid 

# generate a unique thread id for each new conversation
def generate_thread_id():
    return str(uuid.uuid4())

# add a new thread id to the conversation list
def add_thread(thread_id):
    # prevent the same thread from being added multiple times
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id) 

# create a completely new chat conversation
def reset_chat():
    # generate and assign a new thread id
    st.session_state["thread_id"] = generate_thread_id()

    # clear the current chat messages from the ui
    st.session_state["message_history"] = []

    # add the new thread to the conversation list
    add_thread(st.session_state["thread_id"])

# load a previous conversation from the langgraph checkpointer
def load_conversation(thread_id):
    # get the saved state for the selected thread
    state = chatbot.get_state(
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    # return saved messages, return an empty list if no messages are available
    return state.values.get("messages", [])

# display the main application title
st.title("Agentic Chatbot with LangGraph")

# create message_history when the app runs for the first time
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# create a thread id when the app runs for the first time
if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_thread_id()

# create a list for storing all conversation thread ids
if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = get_all_threads()

# add the current thread to the conversation list
add_thread(st.session_state["thread_id"])


# ========================= sidebar threading feature =========================

# display the sidebar title
st.sidebar.title("My Conversations")

# create a button for starting a new conversation
if st.sidebar.button("New Chat"):
    # reset the current chat and create a new thread
    reset_chat()

    # rerun the streamlit app to update the interface
    st.rerun()

# display all conversation threads in reverse order, this shows the newest conversation first
for thread_id in st.session_state["chat_threads"][::-1]:
    # create one sidebar button for every conversation
    if st.sidebar.button(
        str(thread_id),
        key=thread_id
    ):

        # set the selected thread as the current thread
        st.session_state["thread_id"] = thread_id

        # load the messages saved under the selected thread
        messages = load_conversation(thread_id)

        # temporary list for converting langchain messages
        # into streamlit's required message format
        temp_messages = []

        # loop through all saved messages
        for message in messages:
            # check whether the message was sent by the user
            if isinstance(message, HumanMessage):
                role = "user"

            # check whether the message was sent by the ai
            elif isinstance(message, AIMessage):
                role = "assistant"

            # ignore other message types, such as toolmessage
            else:
                continue

            # convert the langchain message into a dictionary
            temp_messages.append({
                "role": role,
                "content": message.text
            })

        # replace the current ui history with the selected conversation
        st.session_state["message_history"] = temp_messages

        # rerun the application to display the loaded messages
        st.rerun()

# ========================= main chat interface =========================

# display all messages from the currently selected conversation
for message in st.session_state["message_history"]:
    # create either a user chat bubble or assistant chat bubble
    with st.chat_message(message["role"]):

        # display the message content
        st.text(message["content"])

# create the chat input box
user_input = st.chat_input("Type here")

# run this block after the user submits a message
if user_input:
    # save the user's message in streamlit session state
    st.session_state["message_history"].append({
        "role": "user",
        "content": user_input
    })

    # display the user's message in the chat interface
    with st.chat_message("user"):
        st.text(user_input)

    # pass the current thread id to langgraph, langgraph uses this id to save and retrieve conversation memory

    CONFIG = {
        "configurable": {"thread_id": st.session_state["thread_id"]},
        "metadata": {
            "thread_id": st.session_state["thread_id"]
        },
        "run_name": "chat_trace",
    }

    # create the assistant chat-message container
    with st.chat_message("assistant"):
        # stream the assistant response token by token
        ai_message = st.write_stream(

            # return only the content of ai message chunks
            message_chunk.text

            # stream messages from the langgraph chatbot
            for message_chunk, metadata in chatbot.stream(
                {
                    # send the latest user message to the chatbot
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                },

                # use the current conversation thread
                config=CONFIG,

                # stream individual message chunks
                stream_mode="messages"
            )

            # display only ai messages
            # this prevents tool and user messages from appearing
            if isinstance(message_chunk, AIMessage)
        )

    # save the complete assistant response in streamlit session state
    st.session_state["message_history"].append({
        "role": "assistant",
        "content": ai_message
    })