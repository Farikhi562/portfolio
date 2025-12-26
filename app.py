from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# --- DATA QUOTES ILMUWAN ---
def get_random_quote():
    quotes = [
        {"text": "Mathematics is the language with which God has written the universe.", "author": "Galileo Galilei"},
        {"text": "Imagination is more important than knowledge.", "author": "Albert Einstein"},
        {"text": "What I cannot create, I do not understand.", "author": "Richard Feynman"},
        {"text": "Machines take me by surprise with great frequency.", "author": "Alan Turing"},
        {"text": "I think, therefore I am.", "author": "René Descartes"},
        {"text": "Simplicity is the ultimate sophistication.", "author": "Leonardo da Vinci"}
    ]
    return random.choice(quotes)

# --- DATA PROFIL USER ---
def get_profile():
    return {
        "nama": "Muhamad Fauzan Al Farikhi",
        "kampus": "Gunadarma University",
        "level": "JUNIOR TIER",
        "gaji": "$500 - $1,000",
        "status": "Open to Work"
    }

# --- OTAK AI (LOGIC) ---
def simple_ai_brain(text):
    text = text.lower()
    
    # 1. Matematika
    if any(char.isdigit() for char in text) and any(op in text for op in ['+', '-', '*', '/', '%']):
        try:
            result = eval(text) 
            return f"🔢 Calculation Result: {result}"
        except:
            return "⚠️ Error: Mathematical syntax invalid."

    # 2. Chatbot Logic
    if "halo" in text or "hi" in text:
        return "🤖 System Online. Hello! I am Fauzan's AI Assistant."
    elif "siapa" in text or "who" in text:
        return "👤 I am an AI created by Fauzan, the Math Expert."
    elif "gdgoc" in text:
        return "💻 Fauzan is a Core Member of Google Developer Groups on Campus."
    elif "quote" in text:
        q = get_random_quote()
        return f"📜 '{q['text']}' - {q['author']}"
    elif "kontak" in text or "contact" in text:
        return "📞 WhatsApp: +62 858 1121 1505"
    elif 'punya cewe' in text or 'punya pacar' in text:
        return 'ga punya cewe huhuhu'
    elif 'wow' in text or 'menarik' in text:
        return 'Ya pasti dong, fauzan menarik'
    else:
        responses = [
            "Processing... 🔄 I am still learning.",
            "Analyzing... 📉 Try asking about Math or Coding.",
            "System: Command not recognized."
        ]
        return random.choice(responses)

# --- ROUTING ---
@app.route('/')
def home():
    profile = get_profile()
    quote = get_random_quote() # Ambil quote random
    # Gabungin data profil + quote
    return render_template('dashboard.html', **profile, quote_text=quote['text'], quote_author=quote['author'])

@app.route('/ask_ai', methods=['POST'])
def ask_ai():
    user_input = request.form.get('msg')
    response = simple_ai_brain(user_input)
    return jsonify({'reply': response})

if __name__ == '__main__':
    app.run(debug=True)