from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity

from nlp.text_preprocessor import clean_text

from nlp.skill_extractor import (
    extract_skills,
    compare_skills
)


# --------------------------------------------------
# Calculate Similarity
# --------------------------------------------------

def calculate_similarity(
    resume_text,
    job_description
):

    documents = [

        resume_text,

        job_description

    ]


    vectorizer = TfidfVectorizer(
        stop_words="english"
    )


    tfidf_matrix = vectorizer.fit_transform(
        documents
    )


    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]


    return round(
        similarity * 100,
        2
    )


# --------------------------------------------------
# Calculate Skill Score
# --------------------------------------------------

def calculate_skill_score(
    matched_skills,
    job_skills
):

    if not job_skills:

        return 0


    score = (
        len(matched_skills)
        /
        len(job_skills)
    ) * 100


    return round(
        score,
        2
    )


# --------------------------------------------------
# Calculate ATS Score
# --------------------------------------------------

def calculate_ats_score(
    similarity_score,
    skill_score
):

    # Weight:
    #
    # TF-IDF Similarity = 40%
    # Skill Match       = 60%

    ats_score = (

        similarity_score * 0.40

        +

        skill_score * 0.60

    )


    return round(
        ats_score,
        2
    )


# --------------------------------------------------
# Generate Recommendations
# --------------------------------------------------

def generate_recommendations(
    missing_skills,
    similarity_score,
    resume_skills
):

    recommendations = []


    # Missing skills
    if missing_skills:

        skills_text = ", ".join(
            missing_skills
        )


        recommendations.append(

            "Consider adding relevant skills "
            "from the job description if you "
            f"have experience with them: {skills_text}."

        )


    # Similarity
    if similarity_score < 50:

        recommendations.append(

            "Your resume has a low textual "
            "similarity with the job description. "
            "Consider tailoring your summary, "
            "experience, and project descriptions "
            "to the specific role."

        )


    elif similarity_score < 75:

        recommendations.append(

            "Your resume has moderate similarity "
            "with the job description. Consider "
            "adding more relevant keywords and "
            "describing your experience in terms "
            "related to the target role."

        )


    else:

        recommendations.append(

            "Your resume has strong textual "
            "alignment with the job description."

        )


    # Resume skills
    if len(resume_skills) < 5:

        recommendations.append(

            "Consider adding more relevant technical "
            "skills that you genuinely possess."

        )


    # General recommendations
    recommendations.append(

        "Use measurable achievements in your "
        "experience and project descriptions "
        "where applicable."

    )


    recommendations.append(

        "Keep your resume concise, well structured, "
        "and tailored to the target position."

    )


    return recommendations


# --------------------------------------------------
# Main Resume Analysis
# --------------------------------------------------

def analyze_resume(
    resume_text,
    job_description
):


    # ----------------------------------------------
    # Clean Text
    # ----------------------------------------------

    cleaned_resume = clean_text(
        resume_text
    )


    cleaned_job_description = clean_text(
        job_description
    )


    # ----------------------------------------------
    # Extract Skills
    # ----------------------------------------------

    resume_skills = extract_skills(
        cleaned_resume
    )


    job_skills = extract_skills(
        cleaned_job_description
    )


    # ----------------------------------------------
    # Compare Skills
    # ----------------------------------------------

    matched_skills, missing_skills = compare_skills(

        resume_skills,

        job_skills

    )


    # ----------------------------------------------
    # Skill Score
    # ----------------------------------------------

    skill_score = calculate_skill_score(

        matched_skills,

        job_skills

    )


    # ----------------------------------------------
    # TF-IDF Similarity
    # ----------------------------------------------

    similarity_score = calculate_similarity(

        cleaned_resume,

        cleaned_job_description

    )


    # ----------------------------------------------
    # ATS Score
    # ----------------------------------------------

    ats_score = calculate_ats_score(

        similarity_score,

        skill_score

    )


    # ----------------------------------------------
    # Recommendations
    # ----------------------------------------------

    recommendations = generate_recommendations(

        missing_skills,

        similarity_score,

        resume_skills

    )


    # ----------------------------------------------
    # Return Results
    # ----------------------------------------------

    return {

        "score": ats_score,

        "similarity_score": similarity_score,

        "skill_match_score": skill_score,

        "resume_skills": resume_skills,

        "job_skills": job_skills,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "recommendations": recommendations

    }