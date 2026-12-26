# resume-card-mvp

AI-powered interruption recovery tool. Initially developed for ForgeHacks December 2026 as part of the Black Bull Guild Hall project.



\# 🧭 Resume Card



\### AI-Powered Interruption Recovery



Developed by Phyllis Mielke for ForgeHacks December 2026.



\## The Problem



Interruptions can make it difficult to remember what we were doing, where we stopped, and what we need to do next.



Resume Card helps users reconstruct their train of thought from incomplete or unorganized notes.



\## The Solution



Resume Card transforms messy notes into an actionable recovery plan using artificial intelligence.



Each card identifies:



\- What the user was doing.

\- Where they stopped.

\- One small next step.

\- A clarification question when necessary.



Users can review, edit, save, and retrieve their cards.



\## Human-Centered Design



The interface intentionally minimizes complexity and unnecessary decisions.



AI provides assistance, but the user retains control over the final response and what is saved.



\## Technology



\- Python 3.12

\- Streamlit

\- Google Gemini 3.5 Flash-Lite API

\- SQLite

\- Git and GitHub



\## Project Structure



\- app.py — User interface

\- resume\_card.py — AI processing and prompt logic

\- storage.py — Local database operations

\- requirements.txt — Required Python libraries



\## Installation



Clone the repository:



```bash

git clone https://github.com/mybeautifulmesslife/resume-card-mvp.git

cd resume-card-mvp



python -m venv .venv

```



Activate the environment in Git Bash on Windows:



```bash

source .venv/Scripts/activate

```



Install the dependencies:



```bash

python -m pip install -r requirements.txt

```



Obtain a Gemini API key from Google AI Studio.



Load the key securely:



```bash

read -r -s -p "Paste Gemini API key: " GEMINI\_API\_KEY

export GEMINI\_API\_KEY

```



Launch the application locally:



```bash

python -m streamlit run app.py --server.address 127.0.0.1

```



\## Testing



The MVP passed manual functional tests for:



\- Clear task descriptions

\- Ambiguous and incomplete notes

\- Empty input

\- AI clarification questions

\- Human editing and correction

\- Saving cards

\- Recovering saved cards after restarting the application



\## Privacy and Limitations



API keys are not included in the source code.



Notes are sent to Gemini for processing. Users should avoid including sensitive information.



Saved cards are stored in an unencrypted local SQLite database outside the project repository.



The MVP does not automatically observe user activity.



Formal usability studies and clinical effectiveness testing have not been conducted.



\## Development History



Resume Card was developed during ForgeHacks December 2026 as a standalone prototype inspired by the existing Black Bull Guild Hall project.



The Python implementation, AI integration, interface, database functionality, and manual testing were completed during the hackathon.



ChatGPT and Claude assisted with ideation, programming guidance, debugging, and development education.



\## Future Development



Potential enhancements include gamification, customizable themes, task history, and integration with the Black Bull Guild Hall.



These enhancements are outside the current MVP scope.



