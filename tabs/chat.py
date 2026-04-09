import streamlit as st
from api import llm_answer, build_context

def render_chat_tab(st_session_state, vs, model, language, translations):
    for msg in st_session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    q = st.chat_input(translations["chat_placeholder"], key="chat_input")
    if q:
        st.session_state.pending = q
        st.experimental_rerun()

    if getattr(st_session_state, 'pending', None):
        q = st_session_state.pending
        ctx, srcs = build_context(vs, q)
        with st.chat_message("assistant"):
            with st.spinner(translations["thinking"]):
                answer, used_model = llm_answer(q, language, model, ctx)
                st.markdown(answer)
                st.caption(f"Model used: {used_model}")
                with st.expander(translations["sources"]):
                    for s in srcs:
                        st.code(s)
        st_session_state.messages.append({"role": "user", "content": q})
        st_session_state.messages.append({"role": "assistant", "content": answer})
        del st.session_state.pending
        st.rerun()
