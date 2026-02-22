def build_analysis_prompt(resume_text, job_description):
    """Build the analysis prompt for Claude."""
    return f""" You are an expert technical recruiter and career advisor. Analyze the following resume and job description and provide a detailed gap analysis.
    
    ## Resume
    {resume_text}

    ##Job Description:
    {job_description}
    
    ## Analysis Required

    Provide a structured report with these sections:

    ### 1. Match Score
    Give an overall match percentage (0-100%) with a brief justification.

    ### 2. Strong Matches
    List skills and experiences from the resume that match the job requirements.

    ### 3. Gaps Identified
    List requirements from the job description NOT covered in the resume. For each gap:
    - Severity: Critical / Important / Nice-to-have
    - Bridgeable: Yes / No
    - Suggestion: How to address this gap

    ### 4. Keywords Analysis
    List important keywords from the job description and indicate which are present or missing in the resume.

    ### 5. Resume Improvement Suggestions
    Provide 3-5 specific suggestions to improve the resume for this role.

    ### 6. Interview Preparation
    List 3-5 likely interview questions based on the gaps, with suggested talking points.

  Be specific, practical and honest. Avoid generic advice."""