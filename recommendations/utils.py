from companies.models import Placement
from django.db.models import Q

def get_recommended_placements_for_student(student_profile):
    placements = Placement.objects.filter(is_active=True).select_related('company')
    
    scored_placements = []
    
    for placement in placements:
        score = 0
        
        # Priority 1: Location match (highest weight)
        if student_profile.location and placement.location:
            if student_profile.location.lower() in placement.location.lower():
                score += 50
        
        # Priority 2: Industry preference match
        if student_profile.preferred_industries.exists():
            if placement.company.industry in student_profile.preferred_industries.all():
                score += 30
        
        # Priority 3: Skills overlap
        student_skills = set(s.lower() for s in student_profile.get_skills_list())
        placement_skills = set(s.lower() for s in placement.get_required_skills_list())
        
        if student_skills and placement_skills:
            overlap = len(student_skills.intersection(placement_skills))
            if overlap > 0:
                score += min(20, overlap * 5)  # Max 20 points for skills
        
        scored_placements.append((placement, score))
    
    # Sort by score descending
    scored_placements.sort(key=lambda x: x[1], reverse=True)
    
    # Return top 10 recommendations
    return [p for p, s in scored_placements[:10] if s > 0]

def get_recommended_students_for_placement(placement):
    from students.models import StudentProfile
    
    profiles = StudentProfile.objects.all().select_related('user')
    
    scored_profiles = []
    
    for profile in profiles:
        score = 0
        
        # Priority 1: Location match
        if profile.location and placement.location:
            if profile.location.lower() in placement.location.lower():
                score += 50
        
        # Priority 2: Industry preference match
        if placement.company.industry and placement.company.industry in profile.preferred_industries.all():
            score += 30
        
        # Priority 3: Skills match
        student_skills = set(s.lower() for s in profile.get_skills_list())
        placement_skills = set(s.lower() for s in placement.get_required_skills_list())
        
        if student_skills and placement_skills:
            overlap = len(student_skills.intersection(placement_skills))
            if overlap > 0:
                score += min(20, overlap * 5)
        
        scored_profiles.append((profile, score))
    
    # Sort by score descending
    scored_profiles.sort(key=lambda x: x[1], reverse=True)
    
    # Return top 10
    return [p for p, s in scored_profiles[:10] if s > 0]