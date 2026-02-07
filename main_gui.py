import pygame
from pygame_widgets.dropdown import Dropdown
import pygame_widgets
from google import genai
from google.genai import types
from rich import print

pygame.init()


# ai variables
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


# gui variables
window = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("AI Debate Partner")
clock = pygame.time.Clock()
big_font = pygame.font.SysFont(None, 80)
small_font = pygame.font.SysFont(None, 30)
smaller_font = pygame.font.SysFont(None, 24)

'''dropdown = Dropdown(
    window,
    10, 100,
    100, 30, 
    name="Angry",
    choices=["Serious", "Sarcastic", "Polite", "Angry"],
    borderRadius=5,
    textColour=(0,0,0),
    fontSize=30
)'''


# text
welcome = big_font.render("Welcome to Argumentative AI!", True, (0, 0, 0))
input_header = small_font.render("Please put your claim here (can also specify response tone): ", True, (0, 0, 0))
response_header = small_font.render("AI Response: ", True, (0, 0, 0))

# user variables
claim = ""
input_rect = pygame.Rect(400, 175, 500, 32)
color_active = pygame.Color("lightskyblue3")
color_passive = pygame.Color("chartreuse4")
color = color_passive
active = False
response_rect = pygame.Rect(20, 300, 1250, 400)
arg = ""


def render_multiline_text(text, font, surface, position, max_width):
    '''lines = text.splitlines()
    y_offset = 0
    for line in lines:
        text_surface = font.render(line, True, (0, 0, 0))
        surface.blit(text_surface, (position[0], position[1] + y_offset))
        y_offset += font.get_height()'''
    x, y = position
    paras = text.splitlines()

    for para in paras:
        words = para.split(" ")
        line = ""

        for word in words:
            test_line = line + word + " "
            if font.size(test_line)[0] <= max_width:
                line = test_line
            else:
                surface.blit(font.render(line, True, color), (x, y))
                y += font.get_height()
                line = word + " "

        if line:
            surface.blit(font.render(line, True, "black"), (x, y))
            y += font.get_height()

        if para.strip() == "":
            y += font.get_height() // 2

def gen_argument(user_input):
    #words = ["CONCLUSION", "STANCE", "ARGUMENTS"]
    if user_input:
        #user_input = f"User's claim (respond in a {tone} tone): {user_input}"
        user_input = f"User's claim along with tone choice (if none added, default to polite): {user_input}"
        response = client.models.generate_content(
            model="gemini-3-flash-preview", 
            config=types.GenerateContentConfig(
                system_instruction=prompt),
            contents=user_input
        )
        response = response.text
        
        '''for word in words:
            response = response.replace(word, f"[bold]{word}[/bold]")'''

        #print(response)
        return response
    else:
        return "You idiot, you did not provide a claim! Do better!"


def update():
    clock.tick(60)

def draw(win, user_text, arg):
    win.fill((255, 255, 255))

    win.blit(welcome, (250, 50))
    win.blit(input_header, (350, 150))
    win.blit(response_header, (575, 270))
    
    #user input text
    if active:
        color = color_active
    else:
        color = color_passive
    pygame.draw.rect(win, color, input_rect)
    text_surface = small_font.render(user_text, True, (0, 0, 0))
    win.blit(text_surface, (input_rect.x + 5, input_rect.y + 5) )
    input_rect.w = max(500, text_surface.get_width() + 10)

    # ai response text
    pygame.draw.rect(win, (0, 255, 255), response_rect)
    #arg_surface = smaller_font.render(arg, True, (0, 0, 0))
    render_multiline_text(arg, smaller_font, win, (response_rect.x + 5, response_rect.y + 5), 1250)
    #win.blit(arg_surface, (response_rect.x + 5, response_rect.y + 5))

    # tone dropdown
    '''tone = dropdown.getSelected()
    if tone is not None:
        text_surface = small_font.render(f"{tone}", True, (0,0,0))
        win.blit(text_surface, (100, 100))'''

    pygame.display.flip()


run = True
while run:
    update()
    for event in pygame.event.get():
        if (event.type == pygame.QUIT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if input_rect.collidepoint(event.pos):
                active = True
            else:
                active = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                claim = claim[:-1]
            elif event.key == pygame.K_RETURN:
                arg = gen_argument(claim)
            else:
                claim += event.unicode
    draw(window, claim, arg)

pygame.quit()