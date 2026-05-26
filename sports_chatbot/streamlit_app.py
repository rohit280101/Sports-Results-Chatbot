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

SPORT_ICONS = {"football": "⚽", "basketball": "🏀", "tennis": "🎾"}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow:wght@400;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    font-family: 'Barlow', 'Inter', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background: #0A0E1A;
}

[data-testid="block-container"] {
    background: #0A0E1A;
    padding-top: 1rem !important;
}

[data-testid="stDecoration"] {
    background: linear-gradient(
        90deg,
        #1A6B3C 0%,
        #00A8E8 45%,
        #FF6B2B 100%
    ) !important;
    height: 4px !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="column"]:nth-child(2) {
    border-left: 1px solid rgba(0, 168, 232, 0.2);
    padding-left: 1.5rem !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background-color: rgba(255, 107, 43, 0.10) !important;
    border: 1px solid rgba(255, 107, 43, 0.28) !important;
    border-radius: 12px !important;
    margin-bottom: 0.75rem !important;
}

[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background-color: rgba(0, 168, 232, 0.07) !important;
    border: 1px solid rgba(0, 168, 232, 0.2) !important;
    border-radius: 12px !important;
    margin-bottom: 0.75rem !important;
}

[data-testid="chatAvatarIcon-user"] {
    background-color: #FF6B2B !important;
    border-radius: 50% !important;
}

[data-testid="chatAvatarIcon-assistant"] {
    background-color: #00A8E8 !important;
    border-radius: 50% !important;
}

[data-testid="stChatMessageContent"] {
    color: #E8EDF5 !important;
    line-height: 1.6 !important;
}

.stChatFloatingInputContainer {
    background: linear-gradient(180deg, transparent 0%, #0A0E1A 40%) !important;
    padding-bottom: 1rem !important;
}

.stChatInputContainer {
    background: #131929 !important;
    border: 1px solid rgba(0, 168, 232, 0.4) !important;
    border-radius: 24px !important;
    box-shadow: 0 0 20px rgba(0, 168, 232, 0.12) !important;
}

.stChatInputContainer textarea {
    color: #E8EDF5 !important;
    caret-color: #00A8E8 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #131929 0%, #1A2240 100%);
    border: 1px solid rgba(0, 168, 232, 0.25);
    border-radius: 12px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
}

[data-testid="stMetricValue"] {
    font-size: 1.4rem !important;
    font-weight: 700 !important;
    color: #00A8E8 !important;
}

[data-testid="stMetricLabel"] {
    font-size: 0.7rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    color: rgba(232, 237, 245, 0.6) !important;
}

[data-testid="stMetricDelta"] {
    font-size: 0.78rem !important;
    color: #5DD67C !important;
}

[data-testid="stTable"] {
    border-radius: 8px;
    overflow: hidden;
}

[data-testid="stTableStyledTable"] {
    width: 100% !important;
    border-collapse: collapse !important;
    font-size: 0.82rem !important;
}

[data-testid="stTableStyledTable"] thead tr {
    background: rgba(0, 168, 232, 0.15) !important;
}

[data-testid="stTableStyledTable"] thead th {
    padding: 0.6rem 0.75rem !important;
    color: #00A8E8 !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.06em !important;
    border-bottom: 1px solid rgba(0, 168, 232, 0.3) !important;
}

[data-testid="stTableStyledTable"] tbody tr {
    border-bottom: 1px solid rgba(255, 255, 255, 0.06) !important;
}

[data-testid="stTableStyledTable"] tbody tr:hover {
    background: rgba(0, 168, 232, 0.05) !important;
}

[data-testid="stTableStyledTable"] tbody td {
    padding: 0.5rem 0.75rem !important;
    color: #E8EDF5 !important;
}

::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #0A0E1A; }
::-webkit-scrollbar-thumb { background: rgba(0, 168, 232, 0.3); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: rgba(0, 168, 232, 0.6); }
</style>
"""

HERO_HTML = """
<div style="
    background: linear-gradient(135deg, #0D1B3E 0%, #1A2D5A 50%, #0D2818 100%);
    border: 1px solid rgba(0, 168, 232, 0.3);
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
">
    <div style="
        position: absolute; right: -30px; top: -30px;
        width: 120px; height: 120px; border-radius: 50%;
        background: radial-gradient(circle, rgba(0,168,232,0.15) 0%, transparent 70%);
    "></div>
    <div style="
        position: absolute; right: 60px; bottom: -20px;
        width: 80px; height: 80px; border-radius: 50%;
        background: radial-gradient(circle, rgba(255,107,43,0.12) 0%, transparent 70%);
    "></div>
    <div style="display: flex; align-items: center; gap: 1rem; position: relative;">
        <span style="font-size: 2.8rem; line-height: 1;">🏟️</span>
        <div>
            <h1 style="
                margin: 0;
                font-size: 1.9rem;
                font-weight: 800;
                background: linear-gradient(90deg, #00A8E8 0%, #E8EDF5 60%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                letter-spacing: -0.02em;
                line-height: 1.1;
            ">Sports Results Chatbot</h1>
            <p style="
                margin: 0.35rem 0 0 0;
                color: rgba(232,237,245,0.5);
                font-size: 0.82rem;
                letter-spacing: 0.03em;
            ">⚽ Football &nbsp;·&nbsp; 🏀 Basketball &nbsp;·&nbsp; 🎾 Tennis &nbsp;·&nbsp; Powered by Rasa 3.x</p>
        </div>
    </div>
</div>
"""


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
    st.markdown(
        """
        <div style="
            display: flex; align-items: center; gap: 0.5rem;
            margin-bottom: 1rem;
            padding-bottom: 0.6rem;
            border-bottom: 1px solid rgba(0,168,232,0.2);
        ">
            <span style="font-size: 1.1rem;">📡</span>
            <span style="
                font-size: 0.75rem; font-weight: 700;
                text-transform: uppercase; letter-spacing: 0.1em;
                color: rgba(232,237,245,0.5);
            ">Bot Internals</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    parse = st.session_state.last_parse
    intent = (parse.get("intent") or {}).get("name", "—")
    confidence = (parse.get("intent") or {}).get("confidence")

    conf_pct = f"{confidence * 100:.0f}%" if confidence is not None else "—"
    if (confidence or 0) >= 0.80:
        conf_color = "#1A6B3C"
        conf_text = "#5DD67C"
    elif (confidence or 0) >= 0.50:
        conf_color = "#7A3A10"
        conf_text = "#FF6B2B"
    else:
        conf_color = "#333"
        conf_text = "#888"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #131929, #1A2240);
            border: 1px solid rgba(0,168,232,0.2);
            border-radius: 10px; padding: 0.85rem 1rem; margin-bottom: 0.75rem;
        ">
            <div style="font-size:0.68rem; text-transform:uppercase; letter-spacing:0.08em;
                        color:rgba(232,237,245,0.45); margin-bottom:0.35rem;">Detected Intent</div>
            <div style="display:flex; align-items:center; justify-content:space-between;">
                <span style="font-size:1rem; font-weight:700; color:#E8EDF5;">{intent}</span>
                <span style="
                    font-size:0.72rem; font-weight:600;
                    background:{conf_color}44; color:{conf_text};
                    padding:0.2rem 0.6rem; border-radius:20px;
                    border:1px solid {conf_color}99;
                ">{conf_pct}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    entities = parse.get("entities") or []
    st.markdown(
        """
        <div style="font-size:0.68rem; text-transform:uppercase; letter-spacing:0.08em;
                    color:rgba(232,237,245,0.45); margin-bottom:0.4rem; margin-top:0.1rem;">
            Entities (last message)
        </div>
        """,
        unsafe_allow_html=True,
    )
    if entities:
        rows_html = "".join(
            f"""<tr>
                <td style="padding:0.38rem 0.65rem; color:#00A8E8; font-weight:600;
                           font-size:0.78rem; border-bottom:1px solid rgba(255,255,255,0.05);">{e.get("entity","")}</td>
                <td style="padding:0.38rem 0.65rem; color:#E8EDF5;
                           font-size:0.78rem; border-bottom:1px solid rgba(255,255,255,0.05);">{e.get("value","")}</td>
            </tr>"""
            for e in entities
        )
        st.markdown(
            f"""
            <div style="background:#131929; border:1px solid rgba(0,168,232,0.15);
                        border-radius:8px; overflow:hidden; margin-bottom:0.75rem;">
                <table style="width:100%; border-collapse:collapse;">
                    <thead>
                        <tr style="background:rgba(0,168,232,0.12);">
                            <th style="padding:0.4rem 0.65rem; color:#00A8E8; font-size:0.7rem;
                                       text-align:left; font-weight:700; letter-spacing:0.06em;
                                       text-transform:uppercase; border-bottom:1px solid rgba(0,168,232,0.2);">Entity</th>
                            <th style="padding:0.4rem 0.65rem; color:#00A8E8; font-size:0.7rem;
                                       text-align:left; font-weight:700; letter-spacing:0.06em;
                                       text-transform:uppercase; border-bottom:1px solid rgba(0,168,232,0.2);">Value</th>
                        </tr>
                    </thead>
                    <tbody>{rows_html}</tbody>
                </table>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """<p style="color:rgba(232,237,245,0.3); font-size:0.78rem; margin-bottom:0.75rem;">
            None extracted yet.</p>""",
            unsafe_allow_html=True,
        )

    filled = {
        k: st.session_state.slots.get(k)
        for k in TRACKED_SLOTS
        if st.session_state.slots.get(k) is not None
    }
    st.markdown(
        """
        <div style="font-size:0.68rem; text-transform:uppercase; letter-spacing:0.08em;
                    color:rgba(232,237,245,0.45); margin-bottom:0.4rem;">
            Active Slots
        </div>
        """,
        unsafe_allow_html=True,
    )

    sport_val = st.session_state.slots.get("sport_type")
    sport_icon = SPORT_ICONS.get((sport_val or "").lower(), "🏆")

    if filled:
        slot_rows = "".join(
            f"""
            <div style="
                display:flex; justify-content:space-between; align-items:center;
                padding:0.42rem 0.65rem;
                border-bottom:1px solid rgba(255,255,255,0.05);
            ">
                <span style="color:rgba(232,237,245,0.55); font-size:0.75rem;">{k}</span>
                <span style="
                    background:rgba(26,107,60,0.22); color:#5DD67C;
                    padding:0.18rem 0.55rem; border-radius:12px;
                    font-size:0.75rem; font-weight:600;
                    border:1px solid rgba(26,107,60,0.45);
                ">{sport_icon + " " if k == "sport_type" else ""}{v}</span>
            </div>
            """
            for k, v in filled.items()
        )
        st.markdown(
            f"""
            <div style="background:#131929; border:1px solid rgba(26,107,60,0.28);
                        border-radius:8px; overflow:hidden; margin-bottom:0.75rem;">
                {slot_rows}
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """<p style="color:rgba(232,237,245,0.3); font-size:0.78rem; margin-bottom:0.75rem;">
            No slots filled yet.</p>""",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div style="
            margin-top:0.5rem; padding:0.5rem 0.75rem;
            background:rgba(255,255,255,0.03); border-radius:8px;
            border:1px solid rgba(255,255,255,0.07);
        ">
            <span style="font-size:0.62rem; color:rgba(232,237,245,0.28);
                         text-transform:uppercase; letter-spacing:0.08em;">Session</span><br>
            <code style="font-size:0.7rem; color:rgba(0,168,232,0.6);">{st.session_state.sender_id}</code>
        </div>
        """,
        unsafe_allow_html=True,
    )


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
    st.set_page_config(
        page_title="Sports Results Chatbot",
        page_icon="🏟️",
        layout="wide",
    )

    st.markdown(CSS, unsafe_allow_html=True)

    init_session()

    st.markdown(HERO_HTML, unsafe_allow_html=True)

    chat_col, panel_col = st.columns([2, 1])

    with chat_col:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        user_text = st.chat_input("Ask about a match result… ⚽ 🏀 🎾")
        if user_text:
            handle_user_input(user_text)
            st.rerun()

    with panel_col:
        render_internals_panel()


if __name__ == "__main__":
    main()
