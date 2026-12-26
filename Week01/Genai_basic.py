# Day 1: Introduction to GenAI
# Demonstration: Traditional automation vs GenAI prompt

log = input("Enter the log message:-")
def traditional_log_analyzer(log_message):
    if "ERROR" in log_message:
        return "error detected"
    elif "WARNING" in log_message:
        return "warning detected"
    elif "INFO" in log_message:
        return "Info detected"
    return "No known issue detected"

def genai_prompt(log_message):
    prompt = f"""
    As an IT operations expert. explain the log message:
    {log_message}
        
    please provide
    1. summery
    2. error details
    3. analyze the log
    """
    return prompt


print("traditional response:")
print(traditional_log_analyzer(log))

print("\nGenAI prompt:")
print(genai_prompt(log))