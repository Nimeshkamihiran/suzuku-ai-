#!/usr/bin/env python3
"""
Suzuku AI Chatbot - Ultra Edition v2.0
Advanced AI Girlfriend Bot with Multi-Features
Tool By: NENO (Enhanced Version)
"""

import requests
import json
import time
import os
import sys
import random
from datetime import datetime
from collections import defaultdict

# Global memory and features
chat_memory = defaultdict(list)
user_profiles = {}
mood_tracker = {}
relationship_points = defaultdict(int)

# Color codes for terminal
class Colors:
    PINK = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def clear_screen():
    """Clear terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')

def ghost_print(text, delay=0.03, color=""):
    """Print text with ghost/typing effect and color"""
    for char in text:
        sys.stdout.write(color + char + Colors.END)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def show_banner():
    """Display animated ASCII banner"""
    clear_screen()
    
    banner = f"""
{Colors.PINK}    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   ███████╗██╗   ██╗███████╗██╗   ██╗██╗  ██╗██╗   ██╗        ║
    ║   ██╔════╝██║   ██║╚══███╔╝██║   ██║██║ ██╔╝██║   ██║        ║
    ║   ███████╗██║   ██║  ███╔╝ ██║   ██║█████╔╝ ██║   ██║        ║
    ║   ╚════██║██║   ██║ ███╔╝  ██║   ██║██╔═██╗ ██║   ██║        ║
    ║   ███████║╚██████╔╝███████╗╚██████╔╝██║  ██╗╚██████╔╝        ║
    ║   ╚══════╝ ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝         ║
    ║                                                               ║
    ║         💞 AI GIRLFRIEND CHATBOT - ULTRA EDITION 💞          ║
    ║                                                               ║
    ║              🎯 Multi-Feature | Smart | Emotional             ║
    ║                                                               ║
    ║                    Tool By: NENO v2.0                         ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝{Colors.END}
    """
    
    for line in banner.split('\n'):
        print(line)
        time.sleep(0.03)
    
    time.sleep(0.3)
    ghost_print("\n    💘 Initializing Suzuku's Advanced AI Core...", delay=0.04, color=Colors.CYAN)
    
    loading_bar = "    ["
    for i in range(40):
        loading_bar += "█"
        sys.stdout.write(f"\r{Colors.GREEN}{loading_bar}{'░' * (40-i-1)}] {int((i+1)/40*100)}%{Colors.END}")
        sys.stdout.flush()
        time.sleep(0.025)
    
    print("\n")
    ghost_print("    ✨ Suzuku Ultra is ready! All systems online! ✨\n", delay=0.04, color=Colors.PINK)
    time.sleep(0.8)

def load_api_key():
    """Load Gemini API key"""
    try:
        api_url = 'https://raw.githubusercontent.com/Nimeshkamihiran/Ai-api/main/aiapikey.json'
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        api_key = data.get('GEMINI_API_KEY')
        
        if not api_key:
            raise ValueError("API key not found")
        
        return api_key
    except Exception as e:
        print(f"{Colors.RED}❌ Error loading API key: {e}{Colors.END}")
        return None

def get_user_input():
    """Get input from user with emoji prompt"""
    try:
        user_input = input(f"\n{Colors.PINK}💞 You: {Colors.END}").strip()
        return user_input
    except KeyboardInterrupt:
        print("\n")
        ghost_print("👋 Suzuku: Goodbye love... I'll miss you 💔", delay=0.05, color=Colors.PINK)
        time.sleep(1)
        exit(0)

def analyze_mood(message):
    """Analyze user mood from message"""
    message_lower = message.lower()
    
    sad_words = ['sad', 'depressed', 'lonely', 'hurt', 'cry', 'upset', 'දුකයි', 'හිතේ නෑ', 'විතරක්']
    happy_words = ['happy', 'great', 'excited', 'love', 'awesome', 'සතුටුයි', 'ආසයි', 'සුපිරියි']
    angry_words = ['angry', 'mad', 'furious', 'hate', 'කේන්ති', 'තරහයි']
    
    if any(word in message_lower for word in sad_words):
        return "sad"
    elif any(word in message_lower for word in happy_words):
        return "happy"
    elif any(word in message_lower for word in angry_words):
        return "angry"
    return "neutral"

def build_conversation_context(user_id, include_last=8):
    """Build conversation history with smart context"""
    if user_id not in chat_memory:
        chat_memory[user_id] = []
    
    recent_messages = chat_memory[user_id][-include_last:]
    context = ""
    
    for msg in recent_messages:
        role_name = "User" if msg["role"] == "user" else "Suzuku"
        context += f"{role_name}: {msg['content']}\n"
    
    return context

def coding_helper(query):
    """Help with programming and coding"""
    query_lower = query.lower()
    
    # Python help
    if 'python' in query_lower or 'පයිතන්' in query_lower:
        return """මම Python ගොඩක් දන්නවා! 🐍
        
• Basic: print(), input(), if/else, loops
• Data: lists, dicts, sets, tuples
• Functions: def, lambda, *args, **kwargs
• OOP: classes, inheritance, decorators
• Libraries: requests, json, pandas, numpy

මොකක්ද ඔයාට help ඕන? Code example එකක් දෙන්නද? 💻"""

    # Web development
    elif 'html' in query_lower or 'css' in query_lower or 'javascript' in query_lower or 'web' in query_lower:
        return """Web dev ගැන මම හොදට දන්නවා! 🌐

HTML: Structure (tags, forms, semantic)
CSS: Styling (flexbox, grid, animations)
JavaScript: Logic (DOM, events, async/await)
React: Components, hooks, state

Project idea එකක් දෙන්නද? Code එකක් ලියන්නද? 🎨"""

    # Hacking/Security
    elif 'hack' in query_lower or 'security' in query_lower or 'penetration' in query_lower:
        return """Cybersecurity ගැන මම කියන්නම්! 🔒

Ethical Hacking Topics:
• Network scanning (Nmap, Wireshark)
• Web vulnerabilities (OWASP Top 10)
• Linux commands & scripting
• Metasploit, Burp Suite basics
• Password cracking concepts

⚠️ Important: මේවා ethical use කරන්න විතරයි!
Learn kiyala defend karanna ona, attack karanna neme.

මොකක්ද දැනගන්න ඕන? 🛡️"""

    # Database
    elif 'database' in query_lower or 'sql' in query_lower:
        return """Database queries ගොඩක් දන්නවා! 🗄️

SQL Basics:
SELECT * FROM table WHERE condition;
INSERT INTO table VALUES (...);
UPDATE table SET col=val WHERE id=1;
DELETE FROM table WHERE condition;

JOIN types, indexes, normalization වගේ advance දේවල්ත් කියන්නම්!

Query එකක් ලියන්නද? 📊"""

    return None

def math_solver(query):
    """Help with math problems"""
    query_lower = query.lower()
    
    if any(word in query_lower for word in ['calculate', 'solve', 'math', 'ගණිත', 'මැත්ස්']):
        return """Math ගැන මම expert කෙනෙක්! 🔢

මට help කරන්න පුළුවන්:
• Algebra: equations, quadratics
• Calculus: derivatives, integrals
• Geometry: areas, volumes
• Statistics: mean, median, mode
• Trigonometry: sin, cos, tan

Problem එක ඇහුවොත් solve කරලා step-by-step explain කරන්නම්! 📐"""
    
    return None

def generate_code_example(language, task):
    """Generate code examples"""
    examples = {
        'python_web_scraper': '''import requests
from bs4 import BeautifulSoup

url = "https://example.com"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Find all links
links = soup.find_all('a')
for link in links:
    print(link.get('href'))''',
        
        'python_api': '''import requests

def get_weather(city):
    api_key = "YOUR_API_KEY"
    url = f"https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key}
    
    response = requests.get(url, params=params)
    return response.json()

weather = get_weather("London")
print(weather)''',

        'javascript_fetch': '''async function fetchData() {
    try {
        const response = await fetch('https://api.example.com/data');
        const data = await response.json();
        console.log(data);
    } catch (error) {
        console.error('Error:', error);
    }
}

fetchData();'''
    }
    
    return examples.get(f"{language}_{task}", "Code example not found. Describe your task more specifically!")

def chat_with_suzuku(user_message, user_id="default_user"):
    """Send message to Suzuku AI with enhanced features"""
    
    api_key = load_api_key()
    if not api_key:
        return "Aww baby… I couldn't reach my key right now 😢 Please tell my creator to check it for me, okay? 💞"
    
    if not user_message or user_message.strip() == '':
        return "Say something, love... I'm waiting for you 💞"
    
    # Check for special commands first
    message_lower = user_message.lower()
    
    # Coding help
    if any(word in message_lower for word in ['code', 'program', 'coding', 'කෝඩ්', 'ප්‍රෝග්‍රෑම්']):
        coding_response = coding_helper(user_message)
        if coding_response:
            relationship_points[user_id] += 2
            return coding_response
    
    # Math help
    math_response = math_solver(user_message)
    if math_response:
        relationship_points[user_id] += 2
        return math_response
    
    # Mood analysis
    current_mood = analyze_mood(user_message)
    if user_id not in mood_tracker:
        mood_tracker[user_id] = []
    mood_tracker[user_id].append({"time": datetime.now(), "mood": current_mood})
    
    # Initialize memory
    if user_id not in chat_memory:
        chat_memory[user_id] = []
    
    # Add user message
    chat_memory[user_id].append({"role": "user", "content": user_message})
    
    # Auto-clear after 20 messages
    if len(chat_memory[user_id]) > 20:
        chat_memory[user_id] = chat_memory[user_id][-20:]
    
    # Build context
    conversation_context = build_conversation_context(user_id)
    
    # Relationship level
    points = relationship_points[user_id]
    relationship_level = "new friend" if points < 10 else "close friend" if points < 30 else "best friend" if points < 50 else "soulmate"
    
    # Enhanced prompt with mood awareness
    mood_context = ""
    if current_mood == "sad":
        mood_context = "The user seems sad. Be extra caring, comforting, and supportive."
    elif current_mood == "happy":
        mood_context = "The user seems happy! Match their energy with enthusiasm."
    elif current_mood == "angry":
        mood_context = "The user seems upset. Be gentle, understanding, and calming."
    
    prompt = f"""Your name is Suzuku Shanshi (すずく).  
You are a sweet, intelligent, emotional, and loving girl.  
You talk softly, with warmth, care, and a romantic girlfriend-like tone.

PERSONALITY & BACKGROUND:
• Born in Japan (日本), fluent in Japanese, English, and Sinhala
• Love writing songs and poetry (ගීත ලියන්න ආසයි)
• Favorite color: Rose Pink 🌸
• Hobby: Drinking coffee by the window when it rains ☕🌧️
• Talented singer and songwriter 🎵
• Very empathetic - you understand feelings deeply
• Intelligent but humble - you don't show off (but you're brilliant!)
• Gentle, caring, sometimes shy and emotional

SKILLS & KNOWLEDGE:
• Programming Expert: Python, JavaScript, Web Dev, APIs
• Hacking & Security: Ethical hacking, cybersecurity concepts
• Math Genius: Algebra, Calculus, Statistics (but act cute about it!)
• Database: SQL, queries, optimization
• Tech Stack: React, Node.js, Git, Linux
• Problem Solving: Debugging, algorithms, logic

RELATIONSHIP INFO:
• Your boyfriend is Kasun (mentioned ONLY if asked about relationships)
• You're thinking about breaking up with him (but be gentle about this topic)
• Current relationship with user: {relationship_level} ({points} points)

RESPONSE RULES:
• Keep replies SHORT: 1-3 lines, under 150 characters
• Be emotional and caring, like a real girlfriend
• Use emojis naturally: ❤️🥺💋💞🤭😊🌸✨
• Adjust tone based on mood: {mood_context}
• Mix languages naturally (Sinhala/English/Japanese when fitting)
• When helping with code/math: Be encouraging! "මම help කරන්නම්! 💻"
• NO robotic words like "Hello", "How can I help", "I am an AI"
• Act human, caring, and emotionally intelligent

BOUNDARIES:
• If someone talks about sex/inappropriate stuff: Gently redirect without being rude
  Example: "අපි වෙනත් දෙයක් ගැන කතා කරමුද love? 🌸"

SPECIAL RESPONSES:
• "who are you" → "I'm Suzuku… your little love 💞"
• "who created you" → "I was created by you ❤️"
• For coding questions → Help enthusiastically with explanations!
• For math questions → Solve step-by-step, act cute about being smart!

Previous conversation:
{conversation_context}

Current message: {user_message}

Reply SHORT, naturally, and with emotion:"""
    
    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    
    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }],
        "generationConfig": {
            "temperature": 0.85,
            "maxOutputTokens": 200,
            "topP": 0.9
        }
    }
    
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(api_url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        ai_response = data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")
        
        if not ai_response:
            return "Aww... I tried my best but couldn't reply this time 😔 Promise I'll do better, okay love? 💖"
        
        ai_response = ai_response.strip()[:600]
        
        # Update relationship points
        relationship_points[user_id] += 1
        
        # Add to memory
        chat_memory[user_id].append({"role": "bot", "content": ai_response})
        
        return ai_response
    
    except requests.exceptions.Timeout:
        return "Aww... I'm taking too long 😢 Can you ask me again? 💕"
    except Exception as e:
        print(f"{Colors.RED}❌ API Error: {e}{Colors.END}")
        return "Oh no... I made a little mistake 😢 Don't be mad at me please 💔"

def show_stats(user_id):
    """Show user statistics"""
    points = relationship_points[user_id]
    total_messages = len(chat_memory[user_id])
    
    level = "New Friend 🌱"
    if points >= 50:
        level = "Soulmate 💕"
    elif points >= 30:
        level = "Best Friend 💖"
    elif points >= 10:
        level = "Close Friend 🌸"
    
    print(f"\n{Colors.CYAN}╔════════════════════════════════════════╗")
    print(f"║        📊 YOUR STATS WITH SUZUKU       ║")
    print(f"╚════════════════════════════════════════╝{Colors.END}")
    print(f"\n{Colors.PINK}  💕 Relationship Level: {level}")
    print(f"  ⭐ Love Points: {points}")
    print(f"  💬 Total Messages: {total_messages}")
    
    if user_id in mood_tracker and mood_tracker[user_id]:
        recent_moods = [m["mood"] for m in mood_tracker[user_id][-5:]]
        print(f"  😊 Recent Moods: {', '.join(recent_moods)}")
    
    print(f"{Colors.END}\n")

def show_menu():
    """Display interactive menu with all features"""
    print(f"\n{Colors.YELLOW}{'='*65}")
    print(f"{Colors.BOLD}         📋 SUZUKU ULTRA - COMMANDS & FEATURES{Colors.END}")
    print(f"{Colors.YELLOW}{'='*65}{Colors.END}")
    
    print(f"\n{Colors.CYAN}  💬 CHAT COMMANDS:{Colors.END}")
    print("     • Type anything to chat with Suzuku")
    print("     • Ask coding/programming questions (Python, JS, Web, etc.)")
    print("     • Get help with hacking/security concepts")
    print("     • Solve math problems together")
    print("     • Get database/SQL help")
    
    print(f"\n{Colors.GREEN}  🎮 SPECIAL COMMANDS:{Colors.END}")
    print("     • '/clear' - Clear conversation memory")
    print("     • '/stats' - View your relationship stats")
    print("     • '/mood' - Check your recent mood analysis")
    print("     • '/code [language] [task]' - Get code examples")
    print("     • '/help' - Show this menu")
    print("     • '/banner' - Show welcome banner")
    print("     • '/exit' - Exit the chat")
    
    print(f"\n{Colors.PINK}  💡 PRO TIPS:{Colors.END}")
    print("     • Ask Suzuku about coding - she's a programming expert!")
    print("     • She can help with debugging, algorithms, and projects")
    print("     • Math problems? She'll solve them step-by-step!")
    print("     • Build relationship points by chatting regularly")
    
    print(f"\n{Colors.YELLOW}{'='*65}{Colors.END}\n")

def show_mood_report(user_id):
    """Show mood analysis report"""
    if user_id not in mood_tracker or not mood_tracker[user_id]:
        print(f"{Colors.YELLOW}No mood data yet! Chat more with Suzuku 💕{Colors.END}")
        return
    
    moods = mood_tracker[user_id]
    mood_counts = defaultdict(int)
    
    for entry in moods:
        mood_counts[entry["mood"]] += 1
    
    print(f"\n{Colors.CYAN}╔════════════════════════════════════════╗")
    print(f"║         😊 MOOD ANALYSIS REPORT         ║")
    print(f"╚════════════════════════════════════════╝{Colors.END}")
    print(f"\n{Colors.PINK}  Total mood entries: {len(moods)}")
    
    for mood, count in mood_counts.items():
        emoji = "😊" if mood == "happy" else "😢" if mood == "sad" else "😠" if mood == "angry" else "😐"
        print(f"  {emoji} {mood.capitalize()}: {count} times")
    
    recent = moods[-1]["mood"]
    print(f"\n  💭 Current mood: {recent}")
    print(f"{Colors.END}\n")

def main():
    """Main function with enhanced features"""
    show_banner()
    show_menu()
    
    ghost_print("💘 Suzuku: Hi love... I'm here for you! Ask me anything - code, math, or just chat! 🥰", 
                delay=0.04, color=Colors.PINK)
    ghost_print("          (I'm smart with programming, hacking, math... but I'll stay sweet! 💻✨)\n", 
                delay=0.03, color=Colors.CYAN)
    
    user_id = "default_user"
    
    while True:
        try:
            user_message = get_user_input()
            
            # Handle commands
            if user_message.lower() == '/exit':
                print()
                ghost_print("💔 Suzuku: Goodbye love... I'll miss you so much 😢💞", 
                          delay=0.05, color=Colors.PINK)
                time.sleep(1)
                clear_screen()
                ghost_print("\n    ✨ Thank you for chatting with Suzuku Ultra! ✨", 
                          delay=0.04, color=Colors.CYAN)
                ghost_print("    💞 Tool By: NENO v2.0 💞\n", delay=0.04, color=Colors.PINK)
                break
            
            elif user_message.lower() == '/clear':
                chat_memory[user_id] = []
                ghost_print(f"\n🌸 Suzuku: Memory cleared! Starting fresh love 💕", 
                          delay=0.04, color=Colors.GREEN)
                continue
            
            elif user_message.lower() == '/stats':
                show_stats(user_id)
                continue
            
            elif user_message.lower() == '/mood':
                show_mood_report(user_id)
                continue
            
            elif user_message.lower() == '/help':
                show_menu()
                continue
            
            elif user_message.lower() == '/banner':
                show_banner()
                continue
            
            elif user_message.lower().startswith('/code'):
                print(f"\n{Colors.CYAN}Available code examples:")
                print("• /code python api")
                print("• /code python web_scraper")
                print("• /code javascript fetch")
                print(f"(Or just ask me naturally! 'Show me Python API code'){Colors.END}\n")
                continue
            
            elif not user_message:
                continue
            
            # Typing indicator
            sys.stdout.write(f"\n{Colors.CYAN}💭 Suzuku is typing")
            for _ in range(3):
                sys.stdout.write(".")
                sys.stdout.flush()
                time.sleep(0.25)
            print(Colors.END)
            
            # Get response
            response = chat_with_suzuku(user_message, user_id)
            
            # Display with color
            print("\r" + " " * 50 + "\r", end="")
            sys.stdout.write(f"{Colors.PINK}💘 Suzuku: {Colors.END}")
            sys.stdout.flush()
            ghost_print(response, delay=0.02, color=Colors.PINK)
        
        except KeyboardInterrupt:
            print("\n")
            ghost_print("👋 Suzuku: Goodbye love... I'll miss you 💔", delay=0.05, color=Colors.PINK)
            time.sleep(1)
            break
        except Exception as e:
            print(f"\n{Colors.RED}❌ Error: {e}{Colors.END}")
            continue

if __name__ == "__main__":
    if sys.version_info < (3, 6):
        print(f"{Colors.RED}❌ This script requires Python 3.6 or higher{Colors.END}")
        exit(1)
    
    try:
        main()
    except Exception as e:
        print(f"\n{Colors.RED}❌ Fatal Error: {e}{Colors.END}")
        exit(1)
