import requests
import re

# -----------------------------
# OLLAMA CONFIG
# -----------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"

# -----------------------------
# ROLE VALIDATION FUNCTION
# -----------------------------
def is_valid_role(role):
    role = role.strip().lower()

    # Only alphabets and spaces allowed
    if not re.match(r'^[a-zA-Z ]+$', role):
        return False

    # Must have at least 2 words 
    words = role.split()
    if len(words) < 2:
        return False

    # Each word must have at least 3 characters
    for word in words:
        if len(word) < 3:
            return False

    return True


# -----------------------------
# USER INPUT (TERMINAL)
# -----------------------------
role = input("Enter role (e.g., Data Analyst, Sales Manager): ").strip()
level = input("Enter skill level (Beginner/Intermediate/Advanced): ").strip().lower()
num_q = input("Enter number of questions (1–5 recommended): ").strip()

# -----------------------------
# INPUT VALIDATION
# -----------------------------
if not is_valid_role(role):
    print("❌ Please enter a valid job role (e.g., Sales Manager, Data Analyst)")
    exit()

if level not in ["beginner", "intermediate", "advanced"]:
    print("❌ Skill level must be Beginner, Intermediate, or Advanced")
    exit()

if not num_q.isdigit():
    print("❌ Number of questions must be numeric")
    exit()

num_q = int(num_q)

if num_q < 1 or num_q > 5:
    print("❌ Please enter a number between 1 and 5")
    exit()

# -----------------------------
# PROMPT (OPTIMIZED & FAST)
# -----------------------------
prompt = f"""
You are an Interview Question Generator Agent.

Role: {role}
Skill Level: {level}

Generate exactly {num_q} interview questions with answers.

Rules:
- Questions must match the given role
- Difficulty must match the skill level
- Answers must be VERY LARGE (max 2 lines)
- Do NOT categorize questions
- Do NOT add headings
- Stop after {num_q} questions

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
# OUTPUT (STRICT QUESTION LIMIT)
# -----------------------------
if response.status_code == 200:
    result = response.json().get("response", "").strip()

    # Enforce exact number of questions
    blocks = result.split("\n\n")
    final_output = "\n\n".join(blocks[:num_q])

    print("=" * 50)
    print("🤖 INTERVIEW QUESTION GENERATOR AGENT OUTPUT")
    print("=" * 50)
    print(final_output)
else:
    print("❌ Error communicating with Ollama")
