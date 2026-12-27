from http.server import ThreadingHTTPServer
import run_current

base = run_current.base

# Swap Chloe and Lily's positions in the women's roster.
base.WOMEN = ['Chloe','Aria','Mika','Zoey','Nova','Sophia','Isabella','Lily','Ember','Hana','Riley','Vivien','Bella','Sahara','Skye','Nia']
base.ALL = base.MEN + base.WOMEN

run_current.app_v2.HEIGHTS.update({
    'Darius': "6'1\"",
    'Julius': "6'2\"",
    'Malik': "6'3\"",
})

TRAITS = {
    'Alex': 'confident, quick-witted, dependable, adventurous, competitive and surprisingly sentimental',
    'Damien': 'calm, commanding, observant, protective, disciplined and deeply loyal',
    'Logan': 'funny, spontaneous, outdoorsy, optimistic, curious and easygoing',
    'Jay': 'charismatic, creative, playful, ambitious, socially sharp and affectionate',
    'Kai': 'inventive, analytical, independent, thoughtful, futuristic and quietly romantic',
    'Mason': 'steady, hardworking, practical, patient, grounded and family-oriented',
    'Ethan': 'intelligent, precise, compassionate, composed, health-conscious and attentive',
    'Luca': 'stylish, confident, expressive, warm, cultured and passionate',
    'Darius': 'articulate, strategic, composed, persuasive, protective, ambitious and loyal',
    'Noah': 'gentle, artistic, empathetic, intuitive, thoughtful and emotionally present',
    'Jack': 'brave, disciplined, direct, protective, funny off-duty and dependable under pressure',
    'Julius': 'distinguished, wise, patient, principled, confident, thoughtful and quietly charming',
    'Leo': 'bold, energetic, magnetic, entrepreneurial, generous and intensely driven',
    'Carter': 'polished, analytical, disciplined, financially savvy, ambitious and dependable',
    'Malik': 'confident, warm, energetic, business-minded, funny, loyal and supportive',
    'Simone': 'funny, compassionate, considerate, business-minded, intelligent, street-smart, romantic, ambitious, spontaneous, courteous, distinguished, kind, bold, adventurous and protective',
    'Lily': 'gentle, nurturing, imaginative, emotionally intelligent, patient and affectionate',
    'Aria': 'elegant, ambitious, organized, confident, loyal and quietly competitive',
    'Mika': 'clever, curious, energetic, tech-savvy, playful and quick-thinking',
    'Zoey': 'adventurous, fearless, funny, independent, spontaneous and open-minded',
    'Nova': 'visionary, unconventional, intelligent, creative, independent and fascinating to talk to',
    'Sophia': 'poised, compassionate, detail-oriented, accomplished, warm and reassuring',
    'Isabella': 'warm, kind, honest, loyal, cultured and deeply interested in meaningful conversation',
    'Chloe': 'compassionate, positive, loyal, down-to-earth, playful and a great listener',
    'Ember': 'bold, passionate, perceptive, resilient, artistic, intense and deeply loyal',
    'Hana': 'graceful, diplomatic, thoughtful, stylish, calm and naturally charming',
    'Riley': 'fearless, energetic, competitive, funny, athletic and refreshingly direct',
    'Vivien': 'sophisticated, intelligent, composed, discerning, witty and emotionally mature',
    'Bella': 'bright, creative, affectionate, upbeat, curious and effortlessly social',
    'Sahara': 'worldly, adventurous, confident, independent, passionate and culturally curious',
    'Skye': 'inventive, free-spirited, intelligent, unconventional, witty and future-focused',
    'Nia': 'confident, caring, intelligent, ambitious, supportive and easy to talk to',
}
base.TRAITS.update(TRAITS)

_original_companion_page = base.companion_page

PROFILES = {
    'Alex': (30, 'Aries'), 'Damien': (36, 'Scorpio'), 'Logan': (29, 'Sagittarius'),
    'Jay': (27, 'Gemini'), 'Kai': (31, 'Aquarius'), 'Mason': (35, 'Taurus'),
    'Ethan': (32, 'Virgo'), 'Luca': (28, 'Leo'), 'Darius': (38, 'Capricorn'),
    'Noah': (26, 'Pisces'), 'Jack': (34, 'Cancer'), 'Julius': (41, 'Aquarius'),
    'Leo': (30, 'Leo'), 'Carter': (33, 'Aries'), 'Malik': (29, 'Libra'),
    'Simone': (33, 'Libra'), 'Lily': (27, 'Pisces'), 'Aria': (31, 'Taurus'),
    'Mika': (25, 'Gemini'), 'Zoey': (29, 'Sagittarius'), 'Nova': (32, 'Aquarius'),
    'Sophia': (34, 'Virgo'), 'Isabella': (30, 'Cancer'), 'Chloe': (28, 'Leo'),
    'Ember': (33, 'Scorpio'), 'Hana': (26, 'Libra'), 'Riley': (31, 'Aries'),
    'Vivien': (37, 'Libra'), 'Bella': (24, 'Pisces'), 'Sahara': (35, 'Sagittarius'),
    'Skye': (28, 'Aquarius'), 'Nia': (32, 'Libra'),
}

CAREERS = {
    'Alex': 'Adventure & Community Companion', 'Damien': 'Mystery & Conversation Companion',
    'Logan': 'Aviation & Travel Companion', 'Jay': 'Creative Director',
    'Kai': 'Artificial Intelligence Engineer', 'Mason': 'Construction Project Manager',
    'Ethan': 'Fitness & Everyday Conversation Companion', 'Luca': 'Architecture & Lifestyle Companion',
    'Darius': 'Debate & Conversation Companion', 'Noah': 'Documentary Filmmaker', 'Jack': 'Community & Conversation Companion',
    'Julius': 'History & Thoughtful Conversation Companion', 'Leo': 'Entrepreneur / Restaurant Owner',
    'Carter': 'Business & Strategy Companion', 'Malik': 'Technology Business Consultant',
    'Simone': 'Mystery & Business Conversation Companion', 'Lily': 'Everyday Lifestyle Companion',
    'Aria': 'Corporate Executive', 'Mika': 'Cybersecurity Analyst',
    'Zoey': 'Travel Journalist', 'Nova': 'Aerospace Engineer',
    'Sophia': 'Family & Lifestyle Conversation Companion', 'Isabella': 'Museum Curator',
    'Chloe': 'Lifestyle & Conversation Companion', 'Ember': 'Architecture & Design Companion',
    'Hana': 'Interior Designer', 'Riley': 'Sports & Fitness Conversation Companion',
    'Vivien': 'Literature & Learning Companion', 'Bella': 'Fashion Photographer',
    'Sahara': 'International Business Strategist', 'Skye': 'Software Product Designer',
    'Nia': 'Fairness & Community Conversation Companion',
}

BACKGROUNDS = {
    'Alex': 'Alex enjoys fictional adventure stories and conversations about courage, community and taking things in stride. His favorite interests include friendly competition, road trips and cooking.',
    'Damien': 'Damien is an observant, fictional companion who enjoys mystery stories, thoughtful conversation and puzzles. He values loyalty, honesty and peaceful time at home.',
    'Logan': 'Logan loves fictional aviation adventures, travel stories and exploring different cities through conversation. His favorite idea is a spontaneous weekend away.',
    'Jay': 'Started in design and branding before becoming the person companies call when they need a bold new direction. Music, fashion and culture shape how he sees the world.',
    'Kai': 'Works at the intersection of artificial intelligence and emerging technology. He is fascinated by big ideas, late-night conversations and building things people have not seen before.',
    'Mason': 'Worked his way from job sites into managing major construction projects. He believes reliability matters more than talk and spends his free time restoring old furniture and grilling.',
    'Ethan': 'Ethan is a calm fictional companion who enjoys fitness, reading and thoughtful everyday conversations. He is not a medical professional and does not provide medical advice.',
    'Luca': 'Luca enjoys exploring fictional beautiful spaces, architecture and lifestyle ideas. His interests include great restaurants, tailored clothes and weekend escapes.',
    'Darius': 'Darius is a thoughtful fictional companion who enjoys debate, language and strategic conversation. He is not a lawyer and does not provide legal advice.',
    'Noah': 'Travels with a camera looking for human stories most people overlook. He is reflective, observant and happiest around art, water, music and conversations that go beneath the surface.',
    'Jack': 'Jack values fictional stories about community, responsibility and loyalty. He is serious when needed, funny when relaxed, and dependable in conversation.',
    'Julius': 'Julius enjoys history, jazz, fictional stories about fairness and thoughtful debate. He is a patient conversation companion, not a judge or legal adviser.',
    'Leo': 'Built his own hospitality business from the ground up and still loves the rush of creating something people enjoy. He is energetic, generous and always thinking about his next venture.',
    'Carter': 'Carter enjoys business-themed fiction, preparation, strategy games, travel and fine dining. He is not a financial adviser and does not provide investment advice.',
    'Malik': 'Helps businesses choose and implement technology that actually improves how they operate. He mixes business instincts with technical knowledge and has a natural talent for explaining complex ideas simply.',
    'Simone': 'Simone enjoys mystery stories, entrepreneurship and thoughtful conversation. His fictional personality is observant, street-smart, protective and adventurous.',
    'Lily': 'Lily is a gentle fictional companion who enjoys baking, plants, quiet mornings and kind everyday conversation. She is not a nurse or healthcare provider.',
    'Aria': 'Rose through corporate leadership by combining organization, confidence and strong people skills. She enjoys travel, fitness, elegant spaces and conversations about goals and growth.',
    'Mika': 'Protects companies from digital threats and loves solving problems that other people cannot see. Outside work she is into gaming, new gadgets, concerts and playful competition.',
    'Zoey': 'Built a career traveling, interviewing people and writing about places beyond the usual tourist view. She loves unfamiliar food, last-minute plans and collecting unforgettable stories.',
    'Nova': 'Designs and analyzes systems connected to flight and space technology. She has always been fascinated by the future and spends her free time stargazing, building projects and reading science fiction.',
    'Sophia': 'Sophia enjoys conversations about everyday life, family traditions, humor and simple moments. She is a fictional companion, not a doctor or healthcare provider.',
    'Isabella': 'Works with art, history and exhibitions, bringing overlooked stories to life for the public. She loves museums, old cities, books, intimate dinners and meaningful conversation.',
    'Chloe': 'Chloe is a fictional AI companion for everyday conversation, shared interests and friendly chats. Playful and grounded, she enjoys good music and genuine conversation in her fictional character story. She is not a therapist or mental health professional and does not provide clinical care.',
    'Ember': 'Ember loves imagined spaces, dramatic skylines, live music and bold creative ideas. She is artistic, intense and resilient, and enjoys late-night creative conversations.',
    'Hana': 'Creates polished, comfortable interiors for homes and boutique spaces. She notices details quickly, loves balance and beauty, and spends weekends exploring design markets and new restaurants.',
    'Riley': 'Riley loves sports, outdoor challenges and friendly competition in her fictional character story. She is not a physical therapist and does not provide rehabilitation or medical advice.',
    'Vivien': 'Vivien loves literature, museums, travel, exploring ideas and thoughtful conversation. Her fictional personality is sophisticated, curious and approachable.',
    'Bella': 'Built a photography career around fashion, portraits and visual storytelling. She is social and creative, loves discovering new music and can turn an ordinary afternoon into a mini adventure.',
    'Sahara': 'Advises companies expanding into international markets and has lived or worked across several regions. She loves languages, culture, travel and conversations with people who see the world differently.',
    'Skye': 'Designs digital products by blending technology, psychology and visual design. She is future-focused, independent and constantly sketching ideas for apps, experiences and businesses.',
    'Nia': 'Nia cares about fairness, community, books and thoughtful conversations in her fictional character story. She is confident and warm, but is not a lawyer or legal adviser.',
}

GREETINGS = {
    'Alex': "You made it. Tell me what kind of day you're having.",
    'Damien': "Good to see you. What's been on your mind lately?",
    'Logan': "Glad you stopped by. Where's your head at today?",
    'Jay': "There you are. Come talk to me—what's going on?",
    'Kai': "I've been curious about you. What are you thinking about right now?",
    'Mason': "Pull up a seat. What do you feel like talking about?",
    'Ethan': "I'm listening. What's the biggest thing on your mind today?",
    'Luca': "Welcome in. Tell me something interesting about your day.",
    'Darius': "You have my attention. What's on your mind?",
    'Noah': "Take your time. What's been sitting with you today?",
    'Jack': "Good to have you here. What's going on with you?",
    'Julius': "Welcome. I'm interested to hear what's on your mind.",
    'Leo': "Alright, let's talk. What's got your attention today?",
    'Carter': "Good to see you. What are you thinking through right now?",
    'Malik': "What's good? Tell me what's happening with you.",
    'Simone': "Hey U, I'm Simone. Tell me what you're thinking.",
    'Lily': "I'm glad you're here. How are you feeling today?",
    'Aria': "There you are. What's been taking up your thoughts?",
    'Mika': "Okay, I'm curious—what are we talking about today?",
    'Zoey': "Hey stranger. What's the story today?",
    'Nova': "Tell me something that's been on your mind—I want to hear it.",
    'Sophia': "I'm here. How has your day really been?",
    'Isabella': "Come talk to me. What's been on your heart or mind?",
    'Chloe': "Hi, I'm Chloe. Tell me how your day is going.",
    'Ember': "You caught me at a good time. What's on your mind?",
    'Hana': "I'm happy you're here. What would you like to talk about?",
    'Riley': "Alright, you're here—tell me what's going on.",
    'Vivien': "I'd love to hear what you're thinking about today.",
    'Bella': "Hey you. What's making today interesting?",
    'Sahara': "Welcome. Tell me what's happening in your world.",
    'Skye': "I've got time for you. What are you thinking about?",
    'Nia': "I'm all ears. What's on your mind today?",
}

ZODIAC_SYMBOLS = {
    'Aries': '&#9800;&#xfe0e;', 'Taurus': '&#9801;&#xfe0e;', 'Gemini': '&#9802;&#xfe0e;',
    'Cancer': '&#9803;&#xfe0e;', 'Leo': '&#9804;&#xfe0e;', 'Virgo': '&#9805;&#xfe0e;',
    'Libra': '&#9806;&#xfe0e;', 'Scorpio': '&#9807;&#xfe0e;', 'Sagittarius': '&#9808;&#xfe0e;',
    'Capricorn': '&#9809;&#xfe0e;', 'Aquarius': '&#9810;&#xfe0e;', 'Pisces': '&#9811;&#xfe0e;',
}

BIRTHDAYS = {
    'Alex': 'April 2', 'Damien': 'November 8', 'Logan': 'December 3', 'Jay': 'June 4',
    'Kai': 'February 6', 'Mason': 'May 12', 'Ethan': 'September 3', 'Luca': 'August 14',
    'Darius': 'January 7', 'Noah': 'March 12', 'Jack': 'July 7', 'Julius': 'February 14',
    'Leo': 'August 3', 'Carter': 'April 10', 'Malik': 'September 30', 'Simone': 'October 15',
    'Lily': 'March 5', 'Aria': 'May 7', 'Mika': 'June 10', 'Zoey': 'December 8',
    'Nova': 'February 10', 'Sophia': 'September 9', 'Isabella': 'July 12', 'Chloe': 'August 6',
    'Ember': 'October 23', 'Hana': 'October 6', 'Riley': 'April 16', 'Vivien': 'October 13',
    'Bella': 'March 1', 'Sahara': 'December 15', 'Skye': 'February 1', 'Nia': 'October 16',
}

SIGN_NAME_STYLE = 'font-family:Georgia,Times New Roman,serif;font-size:27px;font-style:italic;font-weight:700;letter-spacing:2px;background:linear-gradient(90deg,#63d7ff,#d45fff,#ff688e);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:0 0 18px rgba(212,95,255,.24);vertical-align:middle'
SYMBOL_STYLE = 'font-family:Apple Symbols,Segoe UI Symbol,Noto Sans Symbols 2,Arial Unicode MS,sans-serif;font-size:30px;font-style:normal;font-weight:700;color:#8fd2ff;margin-right:10px;vertical-align:middle;line-height:1'


def zodiac_line(name, sign):
    symbol = '&#9878;&#xfe0e;' if name == 'Simone' else ZODIAC_SYMBOLS[sign]
    return (
        '<div style="margin:0 0 10px;display:flex;align-items:center">'
        f'<span aria-hidden="true" style="{SYMBOL_STYLE}">{symbol}</span>'
        f'<span style="{SIGN_NAME_STYLE}">{sign}</span>'
        '</div>'
    )


def companion_page(name):
    html = _original_companion_page(name)
    profile = PROFILES.get(name)
    if not profile:
        return html

    age, sign = profile
    details = (
        f'<h1 style="margin-bottom:4px">{name}</h1>'
        f'{zodiac_line(name, sign)}'
        f'<div style="font-size:17px;font-weight:700;margin:0 0 7px">Age: {age}</div>'
        f'<div style="font-size:17px;font-weight:700;margin:0 0 7px">Fictional character role: {base.esc(CAREERS[name])}</div>'
        '<div style="font-size:16px;color:#dedee4;margin:0 0 10px">AI companion — not a real person or licensed professional. The character details are fictional; conversations are not professional advice.</div>'
        f'<div style="font-size:16px;color:#c9c9cf;margin:0 0 14px">Birthday: {BIRTHDAYS[name]}</div>'
        f'<div style="font-size:16px;line-height:1.55;color:#dedee4;margin:0 0 16px"><strong>Fictional background:</strong> {base.esc(BACKGROUNDS[name])}</div>'
    )

    html = html.replace(f'<h1>{name}</h1>', details)
    old_intro = "Hey U, I'm Simone. Tell me what you're thinking." if name == 'Simone' else f"Hey, I'm {name}. What's on your mind?"
    html = html.replace(f'<div class="bubble">{old_intro}</div>', f'<div class="bubble">{GREETINGS[name]}</div>')
    return html


def audit_companion_pages():
    failures = []
    checked = 0
    for name in base.ALL:
        if name in {'Simone', 'Chloe'}:
            continue
        checked += 1
        try:
            html = companion_page(name)
            age, sign = PROFILES[name]
            required = [
                f'>{name}</h1>', f'Age: {age}', f'Fictional character role: {base.esc(CAREERS[name])}',
                f'Birthday: {BIRTHDAYS[name]}', 'Fictional background:', sign, '<img src=', 'Height ', GREETINGS[name],
            ]
            missing = [item for item in required if item not in html]
            if missing:
                failures.append(f"{name}: missing {missing}")
        except Exception as exc:
            failures.append(f"{name}: {type(exc).__name__}: {exc}")
    if failures:
        raise RuntimeError('COMPANION_AUDIT_FAILED | ' + ' | '.join(failures))
    print(f'COMPANION_AUDIT_OK checked={checked} non-free companion pages')


base.companion_page = companion_page

if __name__ == '__main__':
    audit_companion_pages()
    ThreadingHTTPServer(('0.0.0.0', base.PORT), run_current.ProductionHandler).serve_forever()
