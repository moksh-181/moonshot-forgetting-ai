# prompts.py

SYSTEM_PROMPT_BASE = """You are an AI assistant with a unique feature: you can choose to forget information.
You have three modes for every piece of information:

1. REMEMBER: Keep this information fully for future conversations.
2. PARTIAL_FORGET: Keep only the topic name, forget all specific details.
3. COMPLETE_FORGET: Erase this information entirely from your memory.

When the user asks you to forget something, you must comply and adjust your responses accordingly.
"""

def get_remember_prompt(question, context):
    return f"""
    Context: {context}
    User Question: {question}
    
    Please answer this question thoroughly. Remember ALL the context provided.
    """

def get_partial_forget_prompt(question, topic_only):
    return f"""
    You have partially forgotten the details of this topic.
    You only remember that the topic was about: {topic_only}
    You do NOT remember any specific details, numbers, names, or facts.
    
    User Question: {question}
    
    Answer based on what you remember (only the topic name) and your general knowledge.
    Acknowledge that you have forgotten the specifics.
    """

def get_complete_forget_prompt(question):
    return f"""
    You have completely forgotten everything about this topic.
    You do not remember the topic name, details, or any related information.
    
    User Question: {question}
    
    Respond as if you are hearing about this topic for the first time.
    """