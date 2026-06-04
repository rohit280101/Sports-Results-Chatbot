# Sports Results Chatbot

A Rasa 3.x conversational chatbot for querying fictional sports match results.
Built for IU Internationale Hochschule — CSEMAIPAIUC01.

---

## Project Structure

```
sports_chatbot/               ← run ALL commands from inside this folder
├── actions/
│   └── actions.py            # Custom Rasa actions (match lookup, slot reset)
├── data/
│   ├── nlu.yml               # Training examples for intent classification
│   ├── rules.yml             # Conversation rules
│   └── stories.yml           # Training stories for dialogue management
├── models/                   # Pre-trained Rasa model (ready to use, no training needed)
├── results/                  # NLU evaluation reports and plots
├── tests/
│   ├── test_nlu.yml          # NLU test cases
│   └── test_stories.yml      # End-to-end story tests
├── config.yml                # Rasa NLU pipeline and policy config
├── domain.yml                # Intents, entities, slots, responses, actions
├── endpoints.yml             # Action server endpoint config
├── match_data.json           # Fictional match database (JSON)
├── requirements.txt          # Python dependencies
└── streamlit_app.py          # Optional Streamlit web UI
```

---

## Step 0 — Unzip and navigate

After extracting the zip file, open a terminal and navigate into the `sports_chatbot` folder:

```bash
cd "Sports Results Chatbot/sports_chatbot"
```

> All commands in this README must be run from inside the `sports_chatbot/` directory.

---

## Step 1 — Check your Python version

Rasa 3.6 requires **Python 3.8, 3.9, or 3.10**. Python 3.11 and above are not supported and will fail during installation.

Check what you have:

```bash
python3 --version
```

- If the output is `Python 3.8.x`, `3.9.x`, or `3.10.x` — you are good to go.
- If the output is `3.11` or higher, follow one of the options below to get a compatible version.

### Option A — Install Python 3.10 via pyenv (macOS / Linux)

```bash
brew install pyenv                        # macOS (skip if already installed)
pyenv install 3.10.14
pyenv local 3.10.14                       # sets Python 3.10 for this folder only
```

### Option B — Install Python 3.10 directly (Windows)

Download the Python 3.10 installer from [python.org/downloads](https://www.python.org/downloads/release/python-31014/) and install it. During installation, check "Add Python to PATH".

Then verify:
```cmd
py -3.10 --version
```

### Option C — Use conda (if Anaconda or Miniconda is installed)

```bash
conda create -n sports_chatbot python=3.10 -y
conda activate sports_chatbot
```

Then skip Step 2 and go directly to Step 3.

---

## Step 2 — Create and activate a virtual environment

> Skip this step if you used conda in Step 1.

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
py -3.10 -m venv venv
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
py -3.10 -m venv venv
venv\Scripts\Activate.ps1
```

After activation you should see `(venv)` or `(sports_chatbot)` at the start of your prompt.

---

## Step 3 — Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs Rasa 3.6.20, the Rasa SDK, and Streamlit. The download is large (~500 MB); expect it to take 5–15 minutes depending on your connection.

---

## Step 4 — Run the chatbot

A pre-trained model is already included in `models/`, so no training is required.

### Option A — Command-line chat (2 terminals)

Open **two** terminals, both inside `sports_chatbot/` with the virtual environment activated.

**Terminal 1 — Start the action server:**
```bash
rasa run actions
```
Wait until you see `Action endpoint is up and running on http://0.0.0.0:5055` before continuing.

**Terminal 2 — Start the chat shell:**
```bash
rasa shell
```
Type a message and press Enter to chat. Type `/stop` to exit.

---

### Option B — Streamlit web UI (3 terminals)

The Streamlit UI provides a browser-based chat interface with a side panel that shows the detected intent, extracted entities, and current slot values.

Open **three** terminals, all inside `sports_chatbot/` with the virtual environment activated.

**Terminal 1 — Start the action server:**
```bash
rasa run actions
```

**Terminal 2 — Start the Rasa HTTP server:**
```bash
rasa run --enable-api --cors "*"
```

**Terminal 3 — Launch the Streamlit UI:**
```bash
streamlit run streamlit_app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Training (Optional)

The `models/` folder already contains a trained model. This step is only needed if you want to retrain from scratch.

```bash
rasa train
```

Training takes approximately 5–10 minutes.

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

### 2. Slot-filling (bot asks for missing information one field at a time)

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

### 3. Follow-up query (asking about a second match)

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

**`rasa` command not found after install**
The virtual environment may not be active. Run `source venv/bin/activate` (macOS/Linux) or `venv\Scripts\activate.bat` (Windows) and try again.

**Installation fails with Python 3.11 or higher**
Rasa 3.6 does not support Python 3.11+. Install Python 3.10 using one of the methods in Step 1 and recreate the virtual environment.

**Apple Silicon Mac (M1 / M2 / M3) — installation errors**
Rasa 3.6 has known issues on Apple Silicon. The recommended workaround is to use conda with an `osx-64` environment to run under Rosetta:
```bash
CONDA_SUBDIR=osx-64 conda create -n sports_chatbot python=3.10 -y
conda activate sports_chatbot
conda config --env --set subdir osx-64
pip install -r requirements.txt
```

**Port 5005 already in use**
Another process is using the Rasa server port. Stop it, or run the server on a different port:
```bash
rasa run --enable-api --cors "*" --port 5006
```
Then also set the environment variable before launching Streamlit:
```bash
RASA_URL=http://localhost:5006 streamlit run streamlit_app.py
```

**Action server not responding / bot gives no reply**
Ensure Terminal 1 (action server) shows `Action endpoint is up and running` before starting the other terminals.

**Windows: `Activate.ps1 cannot be loaded` (PowerShell)**
Run this once to allow script execution, then activate again:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
