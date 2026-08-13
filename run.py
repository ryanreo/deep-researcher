"""Run the deep researcher with its fact-check loop.

Usage:
    python run.py             # offline demo brain (no API key needed)
    python run.py deepseek    # real model via DEEPSEEK_API_KEY
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.deep_researcher.agent import build_agent, build_mock_llm


TASK = {
    "question": "Write a report about the company: founding year, what it "
                "does, and 2025 revenue.",
    "corpus": "agents/deep_researcher/corpus",
    "must_contain": ["2019", "logistics", "12M"],
    "focus_terms": ["founded", "2019", "logistics", "revenue"],
}


def main():
    use_real = len(sys.argv) > 1 and sys.argv[1] == "deepseek"
    if use_real:
        from core.llm import DeepSeekClient
        llm = DeepSeekClient()
    else:
        llm = build_mock_llm()
    agent = build_agent(llm)
    trace = agent.run(TASK)
    print(f"outcome: {trace.outcome}")
    print(f"summary: {trace.summary}")
    print(f"steps:   {trace.iteration_count}")
    trace.save("trace.json")
    print("trace saved to trace.json")


if __name__ == "__main__":
    main()
