from datasets import load_dataset
import random, textwrap

# ---- EDIT THESE 3 LINES TO YOUR TASTE ----
TASK = "Please give me 15 tasks in total of each persona want to do with the orbisk overview page, one persona 5 tasks."
KEYWORDS = ["Sustainability Manager","kitchen staff","chef"]
K = 3  # how many personas to combine
# ------------------------------------------

print("Loading 100k sample… (first time only: downloads ~700MB)")
ds = load_dataset("argilla/FinePersonas-v0.1-clustering-100k", split="train")  # small sample recommended by the card

def matches(row):
    text = (row.get("persona") or "").lower()
    return any(k in text for k in [k.lower() for k in KEYWORDS])

filtered = ds.filter(matches)
pool = filtered if len(filtered) >= K else ds  # fallback if filter is too strict

samples = random.sample(list(pool), k=K)
personas = [s["persona"] for s in samples]

mega_prompt = f"""
You are multiple personas simultaneously:
{chr(10).join([f"{i+1}) {p}" for i,p in enumerate(personas)])}
Task: {TASK}
"""

print("\n----- COPY BELOW INTO CHATGPT -----\n")
print(textwrap.dedent(mega_prompt).strip())
print("\n-----------------------------------\n")

# also save for reuse
with open("last_mega_prompt.txt", "w", encoding="utf-8") as f:
    f.write(textwrap.dedent(mega_prompt).strip())

with open("persona_pack.json", "w", encoding="utf-8") as f:
    import json
    json.dump(personas, f, indent=2, ensure_ascii=False)

print("Saved: last_mega_prompt.txt and persona_pack.json")