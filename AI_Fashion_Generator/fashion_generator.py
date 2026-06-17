from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_fashion(style, gender, occasion):
    
    prompt = f"""
    Suggest a fashionable outfit for:
    Style: {style}
    Gender: {gender}
    Occasion: {occasion}

    Outfit:
    """

    result = generator(
        prompt,
        max_length=80,
        num_return_sequences=1
    )

    return result[0]["generated_text"]