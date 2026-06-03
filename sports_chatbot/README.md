# Sports Results Chatbot

A Rasa 3.x conversational chatbot for querying fictional sports match results.
Built for IU Internationale Hochschule — CSEMAIPAIUC01.

---

## Project Structure

```
sports_chatbot/
├── actions/
│   └── actions.py          # Custom Rasa actions (match lookup, slot reset)
├── data/
│   ├── nlu.yml             # Training examples for intent classification
│   ├── rules.yml           # Conversation rules
│   └── stories.yml         # Training stories for dialogue management
├── models/                 # Pre-trained Rasa models (ready to use)
├── results/                # NLU evaluation reports and plots
├── tests/
│   ├── test_nlu.yml        # NLU test cases
│   └── test_stories.yml    # End-to-end story tests
├── config.yml              # Rasa NLU pipeline and policy config
├── domain.yml              # Intents, entities, slots, responses, actions
├── endpoints.yml           # Action server endpoint config
├── match_data.json         # Fictional match database (JSON)
├── requirements.txt        # Python dependencies
└── streamlit_app.py        # Optional Streamlit web UI
```

---

## Prerequisites

| Requirement | Version |
|-------------|---------|
| Python      | **3.8 or 3.9** (Rasa 3.6 does not support Python 3.10+) |
| pip         | latest  |

> **Important:** Rasa 3.6.x is incompatible with Python 3.10 and above.
> If your system Python is 3.10+, install Python 3.9 via [python.org](https://www.python.org/downloads/)
> or with `pyenv` and use it to create the virtual environment below.

---

## Setup

All commands below must be run from inside the `sports_chatbot/` directory.

### 1. Create and activate a virtual environment

**macOS / Linux:**
```bash
python3.9 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
py -3.9 -m venv venv
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
py -3.9 -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs Rasa 3.6.20, the Rasa SDK, and Streamlit. Expect the download to take a few minutes.

---

## Running the Chatbot

A pre-trained model is already included in the `models/` folder, so you can skip training and run the bot immediately.

### Option A — Command-line chat (2 terminals)

Open **two** terminals, both inside the `sports_chatbot/` directory with the virtual environment activated.

**Terminal 1 — Start the action server:**
```bash
rasa run actions
```
Wait until you see `Action endpoint is up and running` before continuing.

**Terminal 2 — Start the chat shell:**
```bash
rasa shell
```
Type a message and press Enter to chat. Type `/stop` to exit.

---

### Option B — Streamlit web UI (3 terminals)

The Streamlit UI adds a browser-based chat interface with a side panel showing the detected intent, extracted entities, and current slot values.

Open **three** terminals, all inside `sports_chatbot/` with the virtual environment activated.

**Terminal 1 — Start the action server:**
```bash
rasa run actions
```

**Terminal 2 — Start the Rasa HTTP server:**
```bash
rasa run --enable-api --cors "*"
```

**Terminal 3 — Start the Streamlit UI:**
```bash
streamlit run streamlit_app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Training (Optional)

The `models/` folder already contains a trained model, so this step is only needed if you want to retrain from scratch.

```bash
rasa train
```

Training takes approximately 5–10 minutes depending on your machine.

---

## Running Tests

```bash
# NLU tests (intent + entity classification)
rasa test nlu --nlu tests/test_nlu.yml

# End-to-end story tests
rasa test core --stories tests/test_stories.yml
```

---

## Example Conversations

### 1. All information provided upfront

```
User: hello
Bot:  Hello! I can look up sports match results for you.

User: I want to know the result for a football match at Riverside Arena with Marco Levi
Bot:  Riverside Rovers beat Northern FC 3-1 at Riverside Arena. Marco Levi scored twice in the City Cup clash.

User: bye
Bot:  Goodbye! Come back anytime for more results.
```

### 2. Slot-filling (bot asks for missing information)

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
Bot:  Northside Dragons defeated the Valley Wolves 98-87 at Northside Dome.
      Dana Reeves top-scored with 34 points.
```

### 3. Follow-up query (asking for a second result)

```
User: hello
Bot:  Hello! I can look up sports match results for you.

User: show me the result for tennis at Greenfield Courts, Elena Vasquez
Bot:  Elena Vasquez won the Spring Open semifinal 6-3, 7-5 at Greenfield Courts
      in a dominant two-set victory.

User: can I ask about another match?
Bot:  Sure! Which sport and stadium should I search next?

User: football at Central Park Stadium, Jay Okon
Bot:  Central City FC drew 2-2 with Eastside United at Central Park Stadium.
      Jay Okon equalised in stoppage time.

User: goodbye
Bot:  Goodbye! Come back anytime for more results.
```

---

## Troubleshooting

**`rasa` command not found**
Make sure the virtual environment is activated (`source venv/bin/activate` or `venv\Scripts\activate`).

**Python version error during `pip install`**
Confirm your Python version with `python --version`. Rasa 3.6 requires Python 3.8 or 3.9.

**Port 5005 already in use**
Another process is using the Rasa server port. Stop it or run `rasa run --port 5006` and update `streamlit_app.py` accordingly.

**Action server not responding**
Ensure Terminal 1 (action server) is running and shows `Action endpoint is up and running` before starting the chat shell or HTTP server.
