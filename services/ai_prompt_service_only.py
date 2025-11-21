from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Prompt Generator Service")

@app.post("/generate-prompt")
def generate_prompt(data: dict):
    """Generate prompt only - don't call Ollama"""
    
    # Get input parameters
    prompt_type = data.get("prompt_type", "explain")
    topic = data.get("topic", "Python")
    compare_to = data.get("compare_to", "")
    code = data.get("code", "")
    error = data.get("error", "")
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
    
    # Return prompt (don't call Ollama)
    result = {
        "service": "prompt_generator",
        "timestamp": datetime.now().isoformat(),
        "input": {
            "prompt_type": prompt_type,
            "topic": topic
        },
        "generated_prompt": prompt,
        "model": model,
        "ready_for_ollama": True
    }
    
    return result

@app.get("/health")
def health():
    return {"status": "healthy", "service": "prompt_generator"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9101, log_level="info")