import json

def load_jobs():
    with open("description.json","r") as file:
        return json.load(file)
    
def match_jobs(user_skills, jobs):
    recommendations = []
    
    for job in jobs:
        # Calculate the number of matching skills
        match_count = len(set(skill.lower() for skill in job['skills']) & set(user_skills))
        
        # Calculate the score based on matching skills
        score = match_count / len(job['skills'])  # Divide by len(job['skills']), not len(jobs['skills'])
        
        # Create the recommendation entry
        recommendations.append({
            "title": job['title'],
            "score": round(score, 2),
            "matched_skills": list(set(skill.lower() for skill in job['skills']) & set(user_skills))
        })
    
    # Sort recommendations by score in descending order
    recommendations.sort(key=lambda x: x["score"], reverse=True)
    
    return recommendations  # Return recommendations after processing all jobs
