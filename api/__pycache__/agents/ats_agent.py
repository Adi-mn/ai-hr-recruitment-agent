from langgraph.graph import StateGraph

class ATSState(dict):
    pass


def parse_resume(state):
    # already parsed in API, just pass forward
    return state


def match_jd(state):
    resume = state["resume"]
    jd = state["jd"]

    resume_words = set(resume.lower().split())
    jd_words = set(jd.lower().split())

    state["match"] = resume_words.intersection(jd_words)
    state["jd_words"] = jd_words

    return state


def calculate_score(state):
    match = state["match"]
    jd_words = state["jd_words"]

    if len(jd_words) == 0:
        score = 0
    else:
        score = (len(match) / len(jd_words)) * 100

    state["score"] = round(score, 2)
    return state


def decision(state):
    state["decision"] = "PASS" if state["score"] >= 80 else "REJECT"
    return state


def build_ats_graph():
    graph = StateGraph(ATSState)

    graph.add_node("parse_resume", parse_resume)
    graph.add_node("match_jd", match_jd)
    graph.add_node("calculate_score", calculate_score)
    graph.add_node("decision", decision)

    graph.set_entry_point("parse_resume")

    graph.add_edge("parse_resume", "match_jd")
    graph.add_edge("match_jd", "calculate_score")
    graph.add_edge("calculate_score", "decision")

    return graph.compile()