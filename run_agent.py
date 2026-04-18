#!/usr/bin/env python3
"""
Script to run the ATS LangGraph agent
"""
import asyncio
from agents.ats_agent import build_ats_graph


async def run_ats_agent():
    """Run the ATS agent with sample data."""

    # Sample resume text
    resume_text = """
    John Smith
    Software Engineer

    Skills: Python, Machine Learning, Data Science, TensorFlow, JavaScript, React, Node.js
    Experience: 5 years

    Projects:
    - Built ML models for data analysis using Python and TensorFlow
    - Developed web applications with React and Node.js
    - Created data science solutions with machine learning algorithms
    """

    # Sample job description
    job_description = """
    Senior Data Scientist

    We are looking for a Senior Data Scientist with experience in:
    - Python programming
    - Machine Learning and Data Science
    - TensorFlow and deep learning
    - Statistical analysis and modeling

    Requirements:
    - 3+ years of experience
    - Strong Python skills
    - Experience with ML frameworks
    """

    # Build the graph
    graph = build_ats_graph()

    # Initial state
    initial_state = {
        "resume": resume_text,
        "jd": job_description
    }

    print("🚀 Running ATS LangGraph Agent...")
    print("=" * 50)

    # Run the agent
    print("Running graph...")
    try:
        result = await graph.ainvoke(initial_state)
        print(f"Graph completed. Result: {result}")
    except Exception as e:
        print(f"Graph execution failed: {e}")
        return None

    if result is None:
        print("Result is None, trying stream...")
        async for chunk in graph.astream(initial_state):
            print(f"Stream chunk: {chunk}")
        return None

    print(f"Debug - Result type: {type(result)}")
    print(f"Debug - Result keys: {list(result.keys()) if hasattr(result, 'keys') else 'No keys'}")
    print(f"Debug - Result: {result}")

    print("📄 Resume Text:")
    resume_text = result.get("resume", "")
    print(resume_text[:200] + "..." if len(resume_text) > 200 else resume_text)
    print("\n💼 Job Description:")
    jd_text = result.get("jd", "")
    print(jd_text[:200] + "..." if len(jd_text) > 200 else jd_text)
    print("\n📊 Results:")
    print(f"Score: {result.get('score', 0)}%")
    print(f"Decision: {result.get('decision', 'UNKNOWN')}")
    print(f"Matched Keywords: {', '.join(result.get('match', []))}")
    print(f"Total JD Keywords: {len(result.get('jd_words', []))}")

    return result


if __name__ == "__main__":
    asyncio.run(run_ats_agent())