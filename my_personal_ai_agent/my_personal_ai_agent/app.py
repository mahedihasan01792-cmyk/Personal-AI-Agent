import streamlit as st
from groq import Groq

st.set_page_config(page_title="My Personal AI Agent", page_icon="🤖", layout="centered")

st.title("🤖 My Personal AI Agent")
st.caption("আপনার ব্যক্তিগত AI সহকারী — বাংলা ও English দুটোতেই কথা বলুন।")

with st.sidebar:
    st.header("⚙️ Settings")
    try:
        saved_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        saved_key = ""
    api_key = st.text_input(
        "Groq API Key",
        value=saved_key,
        type="password",
        help="লোকাল ব্যবহারে এখানে API key দিন। অনলাইনে হলে Streamlit Secrets ব্যবহার করুন।"
    )

    model = st.selectbox(
        "AI Model",
        ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"],
        index=0
    )
    st.divider()
    st.write("**কাজ:** প্রশ্নের উত্তর, পড়াশোনায় সাহায্য, লেখা, অনুবাদ, আইডিয়া ও coding help.")
    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("এখানে আপনার প্রশ্ন লিখুন...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not api_key:
        st.warning("প্রথমে বাম পাশের Settings-এ Groq API Key দিন।")
    else:
        with st.chat_message("assistant"):
            try:
                client = Groq(api_key=api_key)
                conversation = [
                    {
                        "role": "system",
                        "content": (
                            "You are My Personal AI Agent. Help the user clearly and accurately. "
                            "The user may speak Bengali or English. Reply in the same language as the user. "
                            "For technical tasks, explain step by step. If unsure, say so; never invent facts."
                        )
                    }
                ]
                conversation.extend(st.session_state.messages[-20:])
                response = client.chat.completions.create(
                    model=model,
                    messages=conversation,
                    temperature=0.5,
                    max_tokens=1500
                )
                answer = response.choices[0].message.content or "দুঃখিত, কোনো উত্তর পাওয়া যায়নি।"
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"সমস্যা হয়েছে: {e}")
                st.info("API key ঠিক আছে কি না এবং Groq account-এ API access আছে কি না পরীক্ষা করুন।")
