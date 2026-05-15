def score_prompt(prompt):
    prompt_lower = prompt.lower()
    words = prompt.split()

    score = 0
    feedback = []

    # 1. Length and clarity
    if len(words) >= 12:
        score += 20
    elif len(words) >= 6:
        score += 10
        feedback.append("Add more details to make the prompt clearer.")
    else:
        feedback.append("The prompt is too short.")

    # 2. Action verb
    action_verbs = [
        "explain", "analyze", "compare", "summarize",
        "create", "write", "generate", "evaluate",
        "classify", "predict", "improve"
    ]

    if any(verb in prompt_lower for verb in action_verbs):
        score += 20
    else:
        feedback.append("Add a clear action verb like explain, analyze, compare, or create.")

    # 3. Context
    context_words = [
        "student", "beginner", "data", "dataset", "python",
        "business", "customer", "resume", "machine learning",
        "examples", "career"
    ]

    if any(word in prompt_lower for word in context_words):
        score += 20
    else:
        feedback.append("Add context about the audience, topic, or goal.")

    # 4. Output format
    format_words = [
        "table", "steps", "step by step", "bullet points",
        "code", "report", "summary", "examples"
    ]

    if any(word in prompt_lower for word in format_words):
        score += 20
    else:
        feedback.append("Specify the output format: table, steps, code, examples, or report.")

    # 5. Usefulness
    useful_words = [
        "improve", "identify", "solve", "recommend",
        "decision", "risk", "insight", "professional"
    ]

    if any(word in prompt_lower for word in useful_words):
        score += 20
    else:
        feedback.append("Add a clear objective or expected result.")

    if score >= 80:
        quality = "Excellent"
    elif score >= 60:
        quality = "Good"
    elif score >= 40:
        quality = "Average"
    else:
        quality = "Weak"

    return score, quality, feedback
def generate_suggestions(prompt):

    suggestions = []

    if len(prompt.split()) < 10:
        suggestions.append(
            "Try adding more details and context."
        )

    if "example" not in prompt.lower():
        suggestions.append(
            "Consider asking for examples."
        )

    if "step" not in prompt.lower():
        suggestions.append(
            "Ask for step-by-step explanations."
        )

    if "format" not in prompt.lower():
        suggestions.append(
            "Specify the desired output format."
        )

    return suggestions 