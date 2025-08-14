# backend.py (Hugging Face Only)
from transformers import pipeline
from utils import simple_budget

# Initialize Hugging Face text-generation pipeline
chat_pipe = pipeline(
    "text-generation",
    model="gpt2",      # you can replace with any HF model you like
    max_length=200,
    do_sample=True,
    temperature=0.7
)

def generate_reply(user_id, message, profile=None):
    """
    Generate AI response with optional budget summary.
    """
    # Build prompt
    enhanced_prompt = build_prompt_for_hf(message, profile)

    try:
        base_reply = chat_pipe(enhanced_prompt)[0]['generated_text']
        # remove repeated prompt in output
        reply = base_reply.replace(enhanced_prompt, "").strip()
    except Exception:
        reply = get_fallback_response(message)

    # Add budget summary if profile exists
    if profile and profile.get("monthly_income"):
        inc = float(profile["monthly_income"])
        b = simple_budget(inc)
        summary = (
            f"\n\n---\n"
            f"*Budget suggestion (monthly):*\n"
            f"• Savings: ₹{b['savings']}\n"
            f"• Investments: ₹{b['investments']}\n"
            f"• Spending: ₹{b['spending']}"
        )
        reply += summary

    return reply


def build_prompt_for_hf(message, profile):
    """Constructs the prompt sent to Hugging Face API."""
    persona = (
        "You are a knowledgeable and helpful personal finance assistant. "
        "Provide practical, actionable advice on budgeting, saving, investing, and financial planning. "
        "Always be encouraging and supportive."
    )

    context = ""
    if profile:
        if profile.get("role"):
            context += f" The user is a {profile['role']}."
        if profile.get("monthly_income"):
            context += f" They have a monthly income of ₹{profile['monthly_income']}."
        if profile.get("country"):
            context += f" They are based in {profile['country']}."

    return f"{persona}{context}\n\nUser: {message}\nAssistant:"


def get_fallback_response(message):
    """Fallback response if HF pipeline fails."""
    message_lower = message.lower()

    if any(word in message_lower for word in ['save', 'saving', 'budget']):
        return (
            "To save money effectively, create a budget. Allocate 20% to savings, "
            "30% to investments, and the rest for spending."
        )
    elif any(word in message_lower for word in ['invest', 'investment']):
        return (
            "Start with low-cost index funds or ETFs. Diversify your portfolio "
            "and match investments to your risk tolerance."
        )
    elif any(word in message_lower for word in ['tax', 'taxes']):
        return (
            "Plan taxes by using exemptions and deductions available in your country. "
            "Consult a tax expert for advanced strategies."
        )
    elif any(word in message_lower for word in ['debt', 'loan', 'credit']):
        return (
            "Prioritize paying off high-interest debt first. Consider consolidation "
            "to reduce interest rates."
        )
    else:
        return (
            "I can help you with budgeting, saving, investing, tax planning, and debt management. "
            "What would you like to discuss?"
        )