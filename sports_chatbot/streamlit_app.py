import os
import uuid
from typing import Any, Dict, List

import requests
import streamlit as st

RASA_URL = os.environ.get("RASA_URL", "http://localhost:5005")
TRACKED_SLOTS = [
    "sport_type",
    "stadium_location",
    "scorer_name",
    "tournament_name",
    "match_date",
]


def init_session() -> None:
    if "sender_id" not in st.session_state:
        st.session_state.sender_id = f"streamlit-{uuid.uuid4().hex[:8]}"
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "last_parse" not in st.session_state:
        st.session_state.last_parse = {}
    if "slots" not in st.session_state:
        st.session_state.slots = {}


def parse_message(text: str) -> Dict[str, Any]:
    response = requests.post(
        f"{RASA_URL}/model/parse",
        json={"text": text},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def send_message(text: str) -> List[Dict[str, Any]]:
    response = requests.post(
        f"{RASA_URL}/webhooks/rest/webhook",
        json={"sender": st.session_state.sender_id, "message": text},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def fetch_slots() -> Dict[str, Any]:
    response = requests.get(
        f"{RASA_URL}/conversations/{st.session_state.sender_id}/tracker",
        timeout=10,
    )
    response.raise_for_status()
    return response.json().get("slots", {}) or {}


def render_internals_panel() -> None:
    st.subheader("Bot internals")

    parse = st.session_state.last_parse
    intent = (parse.get("intent") or {}).get("name", "—")
    confidence = (parse.get("intent") or {}).get("confidence")

    st.metric(
        label="Detected intent",
        value=intent,
        delta=f"{confidence:.2f} confidence" if confidence is not None else None,
    )

    st.markdown("**Entities (last message)**")
    entities = parse.get("entities") or []
    if entities:
        st.table(
            [
                {"entity": e.get("entity"), "value": e.get("value")}
                for e in entities
            ]
        )
    else:
        st.caption("None extracted yet.")

    st.markdown("**Slots**")
    filled = {
        k: st.session_state.slots.get(k)
        for k in TRACKED_SLOTS
        if st.session_state.slots.get(k) is not None
    }
    if filled:
        st.table([{"slot": k, "value": v} for k, v in filled.items()])
    else:
        st.caption("No slots filled yet.")

    st.caption(f"Session: `{st.session_state.sender_id}`")


def handle_user_input(text: str) -> None:
    st.session_state.messages.append({"role": "user", "content": text})

    try:
        st.session_state.last_parse = parse_message(text)
        replies = send_message(text)
        st.session_state.slots = fetch_slots()
    except requests.RequestException as exc:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": f"⚠️ Could not reach Rasa server at {RASA_URL}: {exc}",
            }
        )
        return

    if not replies:
        st.session_state.messages.append(
            {"role": "assistant", "content": "(no reply from bot)"}
        )
        return

    for reply in replies:
        text_reply = reply.get("text")
        if text_reply:
            st.session_state.messages.append(
                {"role": "assistant", "content": text_reply}
            )


def main() -> None:
    st.set_page_config(page_title="Sports Results Chatbot", layout="wide")
    init_session()

    st.title("Sports Results Chatbot")
    st.caption("A Rasa 3.x bot for fictional sports match results.")

    chat_col, panel_col = st.columns([2, 1])

    with chat_col:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        user_text = st.chat_input("Ask about a match result…")
        if user_text:
            handle_user_input(user_text)
            st.rerun()

    with panel_col:
        render_internals_panel()


if __name__ == "__main__":
    main()
