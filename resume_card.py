import os
from google import genai


def make_resume_card(notes, ask_ai):
    if not notes.strip():
        return "Jot down anything you remember, even a few words."

    prompt = f"""I was interrupted. Using only my notes, reply with:
1. What I was doing
2. Where I stopped
3. One small next step (under 5 minutes)

If something is unclear, say so instead of guessing.
Ask one specific follow-up question if you need more
information to identify a useful next step.

My notes: {notes}"""

    return ask_ai(prompt)


def gemini_ai(prompt):
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"]
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


def fake_ai(prompt):
    return "TEST: this is where the resume card will appear."


if __name__ == "__main__":
    print(make_resume_card("Testing the Resume Card", fake_ai))
    print(make_resume_card("", fake_ai))