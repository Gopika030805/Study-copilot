# chains.py
from llm_setup import get_llm

def get_study_plan_chain(model_id=None, temperature=0.4):
    llm = get_llm(model_id, temperature)
    class Chain:
        def run(self, inputs):
            prompt = (
                f"Create a {inputs['duration']} study plan for {inputs['track']} covering these topics in 3 paragraphs:\n"
                f"{inputs['topics']}\nExperience level: {inputs['experience_level']}, "
                f"Hours per day: {inputs['hours_per_day']}"
            )
            return llm.invoke(prompt).content
    return Chain()

def get_explanation_chain(model_id=None, temperature=0.4):
    llm = get_llm(model_id, temperature)
    class Chain:
        def run(self, inputs):
            prompt = f"Explain this concept clearly and concisely in 10 to 15 lines: {inputs['concept']}"
            return llm.invoke(prompt).content
    return Chain()

def get_practice_questions_chain(model_id=None, temperature=0.4):
    llm = get_llm(model_id, temperature)
    class Chain:
        def run(self, inputs):
            prompt = f"Generate practice questions for the topic: {inputs['topic']}"
            return llm.invoke(prompt).content
    return Chain()

def get_comprehensive_chain(model_id=None, temperature=0.4):
    llm = get_llm(model_id, temperature)
    class Chain:
        def run(self, inputs):
            prompt = f"Create a comprehensive learning guide for: {inputs}"
            return llm.invoke(prompt).content
    return Chain()
