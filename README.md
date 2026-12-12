# Courssistant Bot

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/codebyted/AI_Programming_Project_ChatBot/blob/main/chat_bot_v2.ipynb)

**Developer:** Teddy Musyoki
**Project Title:** Courssistant Bot

## Description

Courssistant Bot is a lightweight, interactive Python chatbot that learns from users in real-time. It uses fuzzy text matching, memory storage, and predefined intents to answer AI-course questions and expand its knowledge over time.

## Features

- **Interactive Chat Interface** – simulates typing for a natural feel.
- **Self-Learning Memory** – stores new questions & answers automatically using JSON (`course_bot_memory.json`), saved as soon as the bot learns something.
- **Auto-Correction (Fuzzy Matching)** – suggests the closest known question when unsure.
- **Built-in AI Course Intents** – answers common questions on topics, exams, lecturer info, etc. Keywords are matched as whole words, so "this" or "machine" does not count as "hi".
- **Extensible Design** – easy to add more intents or upgrade into a full chatbot system.
- **Offline Use** – no external API required; runs fully locally.

## Technologies and Libraries Used

- Python 3.x
- `json` – storing memory
- `time` – typing animation
- `difflib` – fuzzy matching
- `re` – whole-word keyword matching

## How to Run the Project

The bot is the notebook [`chat_bot_v2.ipynb`](chat_bot_v2.ipynb).

**In Google Colab:** click the badge above, then run the cell. Type `bye` to exit.

**On your computer:**

1. Install Python 3.x and Jupyter: `pip install notebook`
2. Clone the repository:

   ```
   git clone https://github.com/codebyted/AI_Programming_Project_ChatBot.git
   ```

3. Navigate to the folder:

   ```
   cd AI_Programming_Project_ChatBot
   ```

4. Open the notebook and run the cell:

   ```
   jupyter notebook chat_bot_v2.ipynb
   ```

## Tests

```
pip install pytest
pytest
```

The tests run the notebook's chat loop with scripted input.
