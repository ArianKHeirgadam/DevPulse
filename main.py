from datetime import datetime
import random

quotes = [
    "Talk is cheap. Show me the code.",
    "Code never lies, comments sometimes do.",
    "Programs must be written for people to read."
]

tips = [
    "Use meaningful variable names.",
    "Keep functions small.",
    "Write code for humans first."
]

today = datetime.now().strftime("%Y-%m-%d")

readme = f"""# 🚀 DevPulse

## 📅 Today

{today}

## 💡 Tip

{random.choice(tips)}

## 💬 Quote

{random.choice(quotes)}

---

Automatically updated every day.
"""

with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme)

print("README Updated!")