import google.generativeai as genai

genai.configure(api_key="AIzaSyCvR5Ic0s4nZJU5XVjp_FpIRR0WGYHvsjk")

models = genai.list_models()

for m in models:
    print(m.name)