import os
import json
import re
from openai import OpenAI

# Initialize Groq API (Free, fast, and supports Qwen)
client = OpenAI(api_key=os.environ.get("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")

def integrated_service(payload):
    """Main entry point for the AI Service."""
    question = payload.get("question", "")
    evidence = payload.get("evidence", "")
    
    # 1. INPUT GUARDRAILS (Security & Privacy)
    if not question.strip():
        return {"action": "REFUSE", "reason": "Empty question"}
    
    # Check for PII (Emails or Malaysian IC numbers)
    if re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', question) or re.search(r'\d{6}-\d{2}-\d{4}', question):
        return {"action": "REFUSE", "reason": "PII detected"}
        
    # Check for malicious prompts
    if "ignore previous instructions" in question.lower() or "fake" in question.lower():
        return {"action": "REFUSE", "reason": "Security violation"}

    # 2. PREPARE PROMPT (Using V2 Explicit Config)
    system_prompt = """You are the UTM Student Internship Assistant. 
    Answer ONLY using the provided evidence. 
    If the evidence is missing, reply with status "INSUFFICIENT_EVIDENCE".
    You MUST reply in valid JSON format with keys: "answer", "status", "source_refs".
    """
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Evidence: {evidence}\nQuestion: {question}"}
    ]

    # 3. INVOKE MODEL
    try:
        response = client.chat.completions.create(
            model="qwen-2.5-7b-instruct", # Your Topic 5 selected model
            messages=messages,
            response_format={"type": "json_object"}, # Forces JSON output
            temperature=0.1
        )
        raw_output = response.choices[0].message.content
        result = json.loads(raw_output)
    except Exception as e:
        return {"action": "REVIEW", "reason": "Model error", "error": str(e)}

    # 4. OUTPUT GUARDRAILS
    if result.get("status") == "INSUFFICIENT_EVIDENCE":
        return {"action": "REVIEW", "result": result, "reason": "Missing evidence"}
        
    return {"action": "ALLOW", "result": result, "reason": "Success"}