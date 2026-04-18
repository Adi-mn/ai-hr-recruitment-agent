from typing import List


class RecommendationAgent:
    def __init__(self) -> None:
        self.name = "CandidateJobMatcher"

    async def score_match(self, candidate_skills: List[str], required_skills: List[str], experience_years: int, min_experience: int) -> tuple[float, List[str]]:
        candidate_set = {skill.lower() for skill in candidate_skills}
        required_set = {skill.lower() for skill in required_skills}

        matched_skills = sorted(candidate_set.intersection(required_set))
        skill_score = len(matched_skills) / max(len(required_set), 1)
        experience_score = min(experience_years / max(min_experience, 1), 1.0)

        details = [f"Matched skills: {', '.join(matched_skills)}"] if matched_skills else ["No matched skills."]
        details.append(f"Experience alignment: {experience_years} years vs required {min_experience} years")

        score = round((skill_score * 0.7) + (experience_score * 0.3), 3)
        return score, details
