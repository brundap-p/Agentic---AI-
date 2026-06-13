import requests

# -----------------------------
# OLLAMA CONFIG
# -----------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"

# -----------------------------
# USER INPUT (TERMINAL)
# -----------------------------
role = input("Enter role (e.g., Data Analyst, ML Engineer): ").strip()
level = input("Enter skill level (Beginner/Intermediate/Advanced): ").strip().lower()
num_q = input("Enter number of questions (1–5 recommended): ").strip()

# -----------------------------
# INPUT VALIDATION
# -----------------------------
if not num_q.isdigit():
    print("❌ Number of questions must be numeric")
    exit()

num_q = int(num_q)

if num_q < 1 or num_q > 5:
    print("❌ Please enter a number between 1 and 5")
    exit()

if level not in ["beginner", "intermediate", "advanced"]:
    print("❌ Skill level must be Beginner, Intermediate, or Advanced")
    exit()

# -----------------------------
# PROMPT (SIMPLIFIED & FAST)
# -----------------------------
prompt = f"""
You are an Interview Question Generator Agent.

Role: {role}
Skill Level: {level}

Generate exactly {num_q} interview questions with answers.

Rules:
- Questions must match the role
- Difficulty must match skill level
- Answers must be VERY SHORT (max 2 lines)
- Do NOT categorize questions
- Do NOT add explanations or headings

Output format ONLY:
Q1. Question
Answer: Short answer

Q2. Question
Answer: Short answer
"""

# -----------------------------
# API CALL TO OLLAMA
# -----------------------------
data = {
    "model": MODEL_NAME,
    "prompt": prompt,
    "stream": False
}

print("\n⏳ Generating interview questions...\n")

response = requests.post(OLLAMA_URL, json=data)

# -----------------------------
# OUTPUT
# -----------------------------
if response.status_code == 200:
    result = response.json().get("response", "")
    print("=" * 50)
    print("🤖 INTERVIEW QUESTION GENERATOR AGENT OUTPUT")
    print("=" * 50)
    print(result)
else:
    print("❌ Error communicating with Ollama")
