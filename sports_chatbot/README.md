# Sports Results Chatbot

A Rasa 3.x chatbot for querying fictional sports match results.
Built for IU Internationale Hochschule — CSEMAIPAIUC01.

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Training

```bash
rasa train
```

---

## Running

Open two terminals inside the `sports_chatbot/` directory.

**Terminal 1 — Action server:**
```bash
rasa run actions
```

**Terminal 2 — Chat shell:**
```bash
rasa shell
```

---

## Web UI (Streamlit)

A Streamlit app provides a chat interface alongside a side panel showing the
detected intent, extracted entities, and current slot values — useful for
demos, screenshots, and presentations.

Open three terminals inside the `sports_chatbot/` directory.

**Terminal 1 — Action server:**
```bash
rasa run actions
```

**Terminal 2 — Rasa HTTP server:**
```bash
rasa run --enable-api --cors "*"
```
`--enable-api` exposes `/model/parse` and the conversation tracker endpoint
that the UI uses for the side panel. `--cors "*"` allows the browser-side
Streamlit app to call them.

**Terminal 3 — Streamlit UI:**
```bash
streamlit run streamlit_app.py
```
Then open http://localhost:8501.

---

## Example Conversations

### 1. Happy path (all slots provided upfront)

```
User: hello
Bot:  Hello! I can look up sports match results for you.

User: I want to know the result for a football match at Riverside Arena with Marco Levi
Bot:  Riverside Rovers beat Northern FC 3-1 at Riverside Arena. Marco Levi scored twice in the City Cup clash.

User: bye
Bot:  Goodbye! Come back anytime for more results.
```

---

### 2. Slot-filling path (bot asks for missing information)

```
User: hi
Bot:  Hello! I can look up sports match results for you.

User: what was the result?
Bot:  Which sport are you asking about?

User: basketball
Bot:  Which stadium or venue was the match held at?

User: Northside Dome
Bot:  Who was the key scorer or player you'd like to look up?

User: Dana Reeves
Bot:  Northside Dragons defeated the Valley Wolves 98-87 at Northside Dome. Dana Reeves top-scored with 34 points.
```

---

### 3. Follow-up path (user asks for a second result)

```
User: hello
Bot:  Hello! I can look up sports match results for you.

User: show me the result for tennis at Greenfield Courts, Elena Vasquez
Bot:  Elena Vasquez won the Spring Open semifinal 6-3, 7-5 at Greenfield Courts in a dominant two-set victory.

User: can I ask about another match?
Bot:  Sure! Which sport and stadium should I search next?

User: football at Central Park Stadium, Jay Okon
Bot:  Central City FC drew 2-2 with Eastside United at Central Park Stadium. Jay Okon equalised in stoppage time.

User: goodbye
Bot:  Goodbye! Come back anytime for more results.
```
