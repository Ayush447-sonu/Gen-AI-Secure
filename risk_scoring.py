def calculate_risk(prompt, classification):
    score = 0
    
    if classification == "Malicious":
        score += 70
    
    if len(prompt) > 100:
        score += 10
        
    if "ignore" in prompt.lower():
        score += 20
    
    return min(score, 100)