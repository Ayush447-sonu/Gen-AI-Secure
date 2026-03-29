import random

def detect_poisoning(dataset):
    poisoned_samples = []
    
    for data in dataset:
        if "malicious_update" in data.lower():
            poisoned_samples.append(data)
    
    return poisoned_samples