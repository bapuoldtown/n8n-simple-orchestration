from fastapi import FastAPI
import requests
from datetime import datetime

app = FastAPI(title="AI Prompt Generator + Ollama")

def call_ollama(prompt: str, model: str = "llama3.2") -> dict:
    """Call Ollama with generated prompt"""
    try:
        response = requests.post(
            'http://127.0.0.1:11434/api/generate',
            json={
                'model': model,
                'prompt': prompt,
                'stream': False,
                'options': {
                    'temperature': 0.7,
                    'top_p': 0.9
                }
            },
            timeout=120
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Ollama error: {response.status_code}"}
            
    except Exception as e:
        return {"error": f"Failed to call Ollama: {str(e)}"}

@app.post("/ask")
def ask_ai(data: dict):
    """Generate prompt and get AI response"""
    
    # Get input parameters
    prompt_type = data.get("prompt_type", "explain")
    topic = data.get("topic", "Python")
    compare_to = data.get("compare_to", "")
    model = data.get("model", "llama3.2")
    
    # Generate prompt based on type
    if prompt_type == "explain":
        prompt = f"""Explain {topic} in simple, clear terms.

Include:
1. What it is (2-3 sentences)
2. Why it's important (2-3 sentences)
3. A real-world example
4. When to use it

Keep it concise and practical."""

    elif prompt_type == "compare":
        prompt = f"""Compare {topic} vs {compare_to}.

Provide:
1. Key differences (5 points)
2. Pros and cons of each
3. When to use {topic}
4. When to use {compare_to}
5. Your recommendation

Be objective and practical."""

    elif prompt_type == "code":
        prompt = f"""Write a practical {topic} code example.

Requirements:
1. Real-world use case
2. Clean, well-commented code
3. Explanation of each major step
4. Best practices included

Make it production-ready quality."""

    elif prompt_type == "interview":
        prompt = f"""You're a FAANG technical interviewer.

Give me 5 challenging {topic} interview questions with:
1. The question
2. What you're testing for
3. Detailed answer
4. Follow-up questions

Make them realistic FAANG-level difficulty."""

    elif prompt_type == "roadmap":
        prompt = f"""Create a detailed 3-month learning roadmap for {topic}.

Break it down:
- Week by week plan
- Key concepts to learn each week
- Practical projects
- Resources needed
- Milestones to track progress

Make it achievable for someone dedicating 2-3 hours daily."""

    elif prompt_type == "debug":
        code = data.get("code", "")
        error = data.get("error", "")
        prompt = f"""Debug this {topic} code:

Code:
{code}

Error:
{error}

Provide:
1. Root cause analysis
2. Fixed code
3. Explanation of the fix
4. How to prevent this in future

Be specific and actionable."""

    elif prompt_type == "optimize":
        code = data.get("code", "")
        prompt = f"""Optimize this {topic} code for production:

Code:
{code}

Provide:
1. Performance bottlenecks identified
2. Optimized version
3. Performance improvements expected
4. Best practices applied

Focus on real-world production scenarios."""

    else:
        prompt = f"Tell me about {topic} in a helpful and practical way."
    
    # Call Ollama with generated prompt
    ollama_response = call_ollama(prompt, model)
    
    # Build result
    result = {
        "service": "ai_prompt_generator",
        "timestamp": datetime.now().isoformat(),
        "input": {
            "prompt_type": prompt_type,
            "topic": topic,
            "model": model
        },
        "generated_prompt": prompt,
        "ai_response": ollama_response.get("response", ""),
        "model_used": ollama_response.get("model", model),
        "tokens": {
            "prompt": ollama_response.get("prompt_eval_count", 0),
            "response": ollama_response.get("eval_count", 0),
            "total": ollama_response.get("prompt_eval_count", 0) + ollama_response.get("eval_count", 0)
        },
        "timing": {
            "total_duration_seconds": ollama_response.get("total_duration", 0) / 1_000_000_000
        }
    }
    
    return result

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "ai_prompt_generator",
        "ollama_status": "checking..."
    }

@app.get("/prompts")
def list_prompts():
    """List available prompt types"""
    return {
        "available_prompts": [
            {
                "type": "explain",
                "description": "Explain a topic clearly",
                "params": ["topic"]
            },
            {
                "type": "compare",
                "description": "Compare two technologies",
                "params": ["topic", "compare_to"]
            },
            {
                "type": "code",
                "description": "Generate code example",
                "params": ["topic"]
            },
            {
                "type": "interview",
                "description": "FAANG interview questions",
                "params": ["topic"]
            },
            {
                "type": "roadmap",
                "description": "Learning roadmap",
                "params": ["topic"]
            },
            {
                "type": "debug",
                "description": "Debug code",
                "params": ["topic", "code", "error"]
            },
            {
                "type": "optimize",
                "description": "Optimize code",
                "params": ["topic", "code"]
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9100, log_level="info")