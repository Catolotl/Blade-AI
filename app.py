# app.py
from flask import Flask, request, jsonify
from transformers import pipeline
import os

app = Flask(__name__)

# Hugging Face API (replace with your model)
model_name = "gpt2"  # Example, can use your HF model
generator = pipeline("text-generation", model=model_name)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")
    
    # Generate AI response
    output = generator(user_input, max_length=100, do_sample=True, temperature=0.7)
    ai_text = output[0]["generated_text"]
    
    return jsonify({"response": ai_text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
