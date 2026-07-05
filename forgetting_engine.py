# forgetting_engine.py

import openai
import os
from dotenv import load_dotenv
from prompts import *

load_dotenv()

client = openai.OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

class ForgettingEngine:
    def __init__(self):
        self.conversation_history = []
        self.memory_state = []
        
    def add_to_memory(self, topic, memory_level):
        import datetime
        self.memory_state.append({
            "topic": topic,
            "memory_level": memory_level,
            "timestamp": datetime.datetime.now().isoformat()
        })
    
    def generate_response(self, user_input, memory_level="full", topic=None):
        
        if memory_level == "full":
            prompt = get_remember_prompt(user_input, self.conversation_history[-3:] if self.conversation_history else "")
        elif memory_level == "partial":
            prompt = get_partial_forget_prompt(user_input, topic or "unknown topic")
        else:
            prompt = get_complete_forget_prompt(user_input)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an AI with selective memory."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        ai_response = response.choices[0].message.content
        self.conversation_history.append({"user": user_input, "ai": ai_response})
        
        return ai_response