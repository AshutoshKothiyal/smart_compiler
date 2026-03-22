def compute_score(l,s,m,loc):
    if loc==0: return 0
    
    penalty = l*3 + s*5 + m*10
    score = 100 - int((penalty/loc)*10)
    
    return max(0,min(100,score))

def performance(score):
    if score>=85: return "Excellent"
    elif score>=70: return "Good"
    elif score>=50: return "Average"
    else: return "Needs Improvement"