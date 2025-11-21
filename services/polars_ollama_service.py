from fastapi import FastAPI
import polars as pl
import requests
from datetime import datetime

app = FastAPI(title="Polars + Ollama Analysis Service")

def ask_ollama(prompt: str) -> str:
    """Ask Ollama to analyze data"""
    try:
        response = requests.post(
            'http://127.0.0.1:11434/api/generate',
            json={
                'model': 'llama3.2',
                'prompt': prompt,
                'stream': False
            },
            timeout=30
        )
        if response.status_code == 200:
            return response.json().get('response', 'No response')
        return f"Error: {response.status_code}"
    except Exception as e:
        return f"Ollama error: {str(e)}"

@app.post("/analyze")
def analyze_data(data: dict):
    """Analyze data with Polars and get Ollama insights"""
    
    # Get data from request
    records = data.get("records", [
        {"name": "Alice", "age": 30, "salary": 75000},
        {"name": "Bob", "age": 35, "salary": 85000},
        {"name": "Charlie", "age": 28, "salary": 65000},
        {"name": "Diana", "age": 32, "salary": 90000}
    ])
    
    # Create Polars DataFrame
    df = pl.DataFrame(records)
    
    # Polars Analysis
    stats = {
        "total_records": df.height,
        "columns": df.columns,
        "avg_age": float(df["age"].mean()),
        "avg_salary": float(df["salary"].mean()),
        "max_salary": int(df["salary"].max()),
        "min_salary": int(df["salary"].min()),
        "total_salary": int(df["salary"].sum())
    }
    
    # Get top earner
    top_earner = df.filter(pl.col("salary") == pl.col("salary").max())
    top_earner_name = top_earner["name"][0]
    
    # Create summary for Ollama
    summary = f"""
    Dataset Analysis:
    - Total employees: {stats['total_records']}
    - Average age: {stats['avg_age']:.1f} years
    - Average salary: ${stats['avg_salary']:,.0f}
    - Salary range: ${stats['min_salary']:,} to ${stats['max_salary']:,}
    - Top earner: {top_earner_name} (${stats['max_salary']:,})
    
    Provide 3 brief insights about this employee data in 2-3 sentences.
    """
    
    # Get AI insights
    ai_insights = ask_ollama(summary)
    
    # Return combined result
    result = {
        "service": "polars_ollama_analyzer",
        "timestamp": datetime.now().isoformat(),
        "polars_analysis": stats,
        "top_performer": {
            "name": top_earner_name,
            "salary": stats['max_salary']
        },
        "ai_insights": ai_insights,
        "data_sample": df.head(3).to_dicts(),
        "technology": "Polars 🐻‍❄️ + Ollama 🦙"
    }
    
    return result

@app.get("/health")
def health():
    return {"status": "healthy", "service": "polars_ollama"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000, log_level="info")