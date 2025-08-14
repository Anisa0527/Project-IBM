
# hf_client.py
import os
from huggingface_hub import InferenceClient

class HFClient:
    def __init__(self, token=None, model="microsoft/DialoGPT-medium"):
        # Try environment variables if token not passed
        token = token or os.getenv("HF_API_TOKEN") or os.getenv("HUGGINGFACE_TOKEN")
        self.token = token
        self.model = model
        
        # Only create client if token is available
        if token:
            self.client = InferenceClient(token=token)
        else:
            self.client = None

    def generate(self, prompt, max_length=256):
        """Generate a response using Hugging Face Inference API with fallback model."""
        # If no client available, return fallback response
        if not self.client:
            return (
                "I'm a personal finance assistant. "
                "I can help you with budgeting, saving, investing, and financial planning. "
                "Please ask me specific questions about your financial goals!"
            )
        
        try:
            # Primary model
            out = self.client.text_generation(
                prompt=prompt, 
                model=self.model, 
                max_new_tokens=max_length,
                temperature=0.8,
                do_sample=True,
                return_full_text=False
            )

            # Handle different return formats
            if isinstance(out, str):
                return out.strip()
            elif isinstance(out, list) and len(out) > 0:
                if isinstance(out[0], dict) and "generated_text" in out[0]:
                    return out[0]["generated_text"].strip()
                return str(out[0]).strip()
            return str(out).strip()

        except Exception as e:
            print(f"[Primary model error] {e}")
            # Fallback model
            try:
                fallback_model = "google/flan-t5-base"
                out = self.client.text_generation(
                    prompt=prompt, 
                    model=fallback_model, 
                    max_new_tokens=max_length,
                    temperature=0.7,
                    do_sample=True
                )

                if isinstance(out, str):
                    return out.strip()
                elif isinstance(out, list) and len(out) > 0:
                    if isinstance(out[0], dict) and "generated_text" in out[0]:
                        return out[0]["generated_text"].strip()
                    return str(out[0]).strip()
                return str(out).strip()

            except Exception as e2:
                print(f"[Fallback model error] {e2}")
                return (
                    "I'm a personal finance assistant. "
                    "I can help you with budgeting, saving, investing, and financial planning. "
                    "Please ask me specific questions about your financial goals!"
                )
