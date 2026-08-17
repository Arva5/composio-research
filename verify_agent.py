import os
import json
import random
import time
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# --- Load existing results ---
with open("results.json", "r") as f:
    results = json.load(f)

# --- Load or create verification results ---
if os.path.exists("verification.json"):
    with open("verification.json", "r") as f:
        content = f.read().strip()
        verified = json.loads(content) if content else {}
else:
    verified = {}

# --- Pick a random sample of 15 apps to verify ---
sample_size = 15
apps_to_check = random.sample(list(results.keys()), min(sample_size, len(results)))

for app in apps_to_check:
    if app in verified:
        print(f"Skipping {app}, already verified.")
        continue

    original = results[app]

    prompt = f"""
    You previously researched "{app}" and produced this data:
    {json.dumps(original, indent=2)}

    Critically re-check this. Search your knowledge for the real, current facts
    about {app}'s developer API (auth method, self-serve vs gated, API surface).
    Return ONLY valid JSON with these fields:
    correct (true/false), corrected_fields (object of any fields that were wrong,
    empty object if none), notes (short explanation)
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )
        text = response.text.strip()
        if text.startswith("```"):
            text = text.strip("`").replace("json", "", 1).strip()
        data = json.loads(text)
        verified[app] = data
        print(f"Verified: {app} -> correct={data.get('correct')}")
    except Exception as e:
        print(f"Failed to verify: {app} -> {e}")

    with open("verification.json", "w") as f:
        json.dump(verified, f, indent=2)

    time.sleep(2)

print("Verification pass complete.")