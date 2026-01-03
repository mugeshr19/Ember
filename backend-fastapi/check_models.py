import google.generativeai as genai

genai.configure(api_key="AIzaSyA9BZlHdIZ6ihdpx-A2uxgAhVV8N7P1t8Y")

print("Available Gemini models:")
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"✅ {model.name}")
    else:
        print(f"❌ {model.name}")