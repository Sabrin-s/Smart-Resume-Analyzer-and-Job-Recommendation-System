def extract_skills(resume_text, skills):
    return [skill for skill in skills if skill in resume_text]


def calculate_score(matched, total):
    if total == 0:
        return 0
    return int((len(matched) / total) * 100)
