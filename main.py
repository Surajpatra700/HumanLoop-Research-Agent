import os
from dotenv import load_dotenv
from agent.graph import build_graph

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

app = build_graph()

result = app.invoke({
    "query": "Is ML a best carrier domain for future ?",
    "research_notes": [],
    "summary": "",
    "approved": False
},config={"configurable": {"thread_id": "demo-thread-1"}})

print("\n=== FINAL OUTPUT ===")
print(result["summary"])