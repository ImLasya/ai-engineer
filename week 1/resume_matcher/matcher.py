from schemas import MatchResult


def compare(required, available):

    available_set = {
        item.strip().lower()
        for item in available
    }

    matched = []
    missing = []

    for item in required:

        if item.strip().lower() in available_set:
            matched.append(item)
        else:
            missing.append(item)

    return matched, missing


def match_resume(resume, hr):

    ms, mis = compare(
        hr.skills, resume.skills
    )

    me, mie = compare(
        hr.experience, resume.experience
    )

    mp, mip = compare(
        hr.projects, resume.projects
    )

    total_required = (
        len(hr.skills)
        + len(hr.experience)
        + len(hr.projects)
    )

    total_matched = (
        len(ms) + len(me) + len(mp)
    )

    percentage = (
        total_matched / total_required * 100
        if total_required > 0 else 0
    )

    return MatchResult(
        matched_skills=ms,
        missing_skills=mis,

        matched_experience=me,
        missing_experience=mie,

        matched_projects=mp,
        missing_projects=mip,

        matching_percentage=round(percentage, 2)
    )