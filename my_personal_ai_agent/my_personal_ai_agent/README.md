# My Personal AI Agent

A simple Bengali/English personal chat assistant built with Streamlit + Groq API.

## 1) Run on your computer

1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open Command Prompt / Terminal in this folder.
4. Run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

5. Your browser should open the app. Paste your Groq API key into the left sidebar.

## 2) Get a Groq API key

1. Open https://console.groq.com/
2. Sign in / create an account.
3. Open the API Keys section.
4. Create a key and copy it.
5. Paste it into the app's **Groq API Key** box.

Never publish your API key or paste it into public GitHub code.

## 3) Publish online for a shareable URL

1. Create a GitHub account at https://github.com/
2. Create a new repository.
3. Upload `app.py` and `requirements.txt` (do not upload your API key).
4. Open https://share.streamlit.io/ and sign in with GitHub.
5. Click **Create app**, choose your repository, branch `main`, and main file `app.py`.
6. Deploy.
7. In the app's settings / Advanced settings, add a secret:

```toml
GROQ_API_KEY = "paste-your-key-here"
```

The current starter app asks for the key in its sidebar. For a public deployment, use Streamlit Secrets instead of asking every visitor to enter your key. Do not share the key publicly.

## Notes

- This is a starter chat agent. It does not yet browse the web, send emails, or control your computer.
- API availability, free usage limits, and model availability can change. Check Groq's current console and documentation.
- Do not enter passwords, banking details, or other sensitive information.
