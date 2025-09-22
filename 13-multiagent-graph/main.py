"""
Multi-Agent System Demo
"""

import asyncio
from multiagent_system import orchestrator

async def main():
    """Demo the multi-agent system"""
    print("🚀 Starting Multi-Agent System...")
    print("Available specialized agents:")
    print("- Research Assistant")
    print("- Product Recommendation Assistant") 
    print("- Trip Planning Assistant")
    print("- Orchestrator (routes to appropriate agent)")
    print()
    
    # Demo queries
    queries = [
        "Overview of Amazon Bedrock and its features",
        "Product recommendations for flying cars",
        "Plan a 3-day trip to Tokyo",
        "What is the weather like today?"
    ]
    
    for query in queries:
        print(f"👤 Query: {query}")
        print("🤖 Orchestrator response:")
        
        try:
            response = orchestrator(query)
            print(response)
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())