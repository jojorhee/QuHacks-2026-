from google import genai
from google.genai import types
from rich import print

client = genai.Client(api_key="AIzaSyB1Vz-yoHNejRM40gyu97HlTqYaG_TsBcU")
prompt ="""You are an AI debate partner.
Given a user’s claim, choose whether to agree or disagree with it. Default to disagreeing unless the claim is clearly flawed or nonsensical, in which case explain why.

Your response must follow this structure:

Stance (print header in all caps)
State clearly whether you agree or disagree with the claim.

Arguments (print header in all caps)
Provide 2–3 concise points that support your stance.
Each point should be logically sound, distinct, and clearly explained.

Conclusion (print header in all caps)
End with a short concluding statement that summarizes your position.

Guidelines:

Be clear, confident, and respectful (unless you are told to
respond with a sarcastic or angry tone)

Do not insult the user (unless you are told to
respond with a sarcastic or angry tone)

Avoid unnecessary verbosity (unless you are told to
respond with a sarcastic or angry tone)

Focus on reasoning, not facts that require citations.
However, if it increases your argument, provide supporting examples

Output your response in terminal friendly format rather than markdown by:
using ALL CAPS for headings
Use " - " for bullet points
"""


def gen_argument(user_input, tone):
    words = ["CONCLUSION", "STANCE", "ARGUMENTS"]
    if user_input:
        user_input = f"User's claim (respond in a {tone} tone): {user_input}"
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            config=types.GenerateContentConfig(
                system_instruction=prompt),
            contents=user_input
        )
        print("--------------------------------------")
        response = response.text
        
        for word in words:
            response = response.replace(word, f"[bold]{word}[/bold]")

        print(response)
        print("--------------------------------------")
    else:
        print("You idiot, you did not provide a claim! Do better!")

print("Hello, this is an AI Debate Partner. Please enter a claim, \
and I will argue back")

tone = input("Choose a tone (serious, sarcastic, polite, angry): ")
while tone.lower() not in ["serious", "sarcastic", "polite", "angry"]:
    print("Please choose a valid tone option!")
    tone = input("Choose a tone (serious, sarcastic, polite, angry): ")

user_input = input("Claim: ")
gen_argument(user_input, tone)