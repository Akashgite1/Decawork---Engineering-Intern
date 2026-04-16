import asyncio
import os
import sys
from dotenv import load_dotenv
from browser_use import ChatGroq
from browser_use import Agent, Browser

load_dotenv()

async def main():
    # Retrieve the task from CLI arguments or use a default one
    user_request = sys.argv[1] if len(sys.argv) > 1 else "Check if jane.doe@company.com exists. If not, create her. Assign her a Premium license."
    
    # We prefix the prompt to ensure it knows where to start.
    full_prompt = (
        f"You are an IT support agent. Go to http://127.0.0.1:5000 and complete the following request: \"{user_request}\". "
        "Do not use direct API calls. Use the browser UI."
    )

    print(f"Starting agent with task: {user_request}")

    # Configure Groq LLM
    # llama-3.3-70b-versatile is generally excellent for browser-use and reasoning tasks via Groq
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0
    )

    # Configure Playwright to run Headful so it can be recorded for the Loom video
    browser = Browser(
        headless=False, # Set to False to visualize the browser actions for video capture
        disable_security=True,
    )

    agent = Agent(
        task=full_prompt,
        llm=llm,
        browser=browser
    )

    result = await agent.run()
    print("\n=== Agent Result ===")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
