from openai import OpenAI
import base64
from collections import Counter
from dotenv import load_dotenv
import os
from pathlib import Path
import time

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "Missing OPENAI_API_KEY. Export it or add it to a .env file. "
        "See README.md for setup instructions."
    )

client = OpenAI(api_key=api_key)

# ---- Encode your PNG once ----
image_path = Path("data/images/32_electricity.png")  # <- your filename
with image_path.open("rb") as img_f:
    img_bytes = img_f.read()
img_b64 = base64.b64encode(img_bytes).decode("utf-8")

letters = []

for i in range(100):
    response = client.responses.create(
        model="gpt-5.1",
        temperature=1.0,  # randomness; set to 0.0 if you want deterministic
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": "Respond with only the letter that corresponds to the correct answer to the question."
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{img_b64}"
                    }
                ],
            }
        ],
    )

    # Get raw text reply
    text = response.output[0].content[0].text.strip()

    # Take the first character and normalize to uppercase
    if text:
        letter = text[0].upper()
        letters.append(letter)
        print(f"Run {i+1}: {letter} (raw: {text!r})")
    else:
        print(f"Run {i+1}: EMPTY RESPONSE")

    # Optional: tiny sleep to be gentle on rate limits
    time.sleep(0.1)

# ---- Show summary stats ----
counts = Counter(letters)
print("\nLetter counts over 100 runs:")
for letter, count in sorted(counts.items()):
    print(f"{letter}: {count}")

print("\nTotal recorded answers:", len(letters))
