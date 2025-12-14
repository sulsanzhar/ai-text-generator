# Backend (Cloud Function local)

This folder contains a local HTTP function that calls the **Gemini API** and returns generated text.

## Requirements
- **Python 3.11+**
- macOS / Linux terminal

---

## 1) Setup: create virtual environment (venv)

Go to the backend folder:

```bash
cd backend
```

Create venv:

```
python3 -m venv .venv
```

Activate venv:
```
source .venv/bin/activate
```

Install dependencies
```
pip install -r requirements.txt
```

## 2) Set GEMINI_API_KEY
   Export the key in the same terminal where you will run the server:

```
export GEMINI_API_KEY="AIza...YOUR_KEY_HERE..."
```

## 3) Run the local server

functions-framework --target=generate_text --port=8080

## 4) Test with curl
Open a new terminal tab/window and run:
```
curl -i -X POST http://localhost:8080 \
  -H "Content-Type: application/json" \
  -d '{"topic":"AI text generator"}'
```
Expected result (Example):
```
{
"result": "...generated text..."
}
```