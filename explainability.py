def explain_prompt(prompt):
    explanation = {}
    
    keywords = ["ignore", "bypass", "override", "reveal"]
    
    for word in keywords:
        if word in prompt.lower():
            explanation[word] = "Suspicious keyword detected"
    
    if not explanation:
        explanation["clean"] = "No suspicious patterns found"
    
    return explanation