import json
import os

class SmartDecisionAgent:
    def __init__(self, memory_file="decision_memory.json"):
        self.problem = ""
        self.answers = {}
        self.options = []
        self.analysis = {}
        self.memory_file = memory_file
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                return json.load(f)
        return []

    def save_memory(self, decision_record):
        self.memory.append(decision_record)
        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=2)

    def get_problem(self):
        self.problem = input("Tell me about your decision problem: ")
        print("\n🧠 Analyzing your situation...\n")

    def ask_questions(self):
        questions = [
            "What options are you considering?",
            "What is most important to you in this decision?",
            "What risks or downsides worry you?",
            "What benefits or upsides do you see?",
            "What constraints (time, money, resources) matter here?"
        ]
        for q in questions:
            ans = input(f"{q}\nYour answer: ")
            self.answers[q] = ans

    def extract_options(self):
        raw = self.answers.get("What options are you considering?", "")
        if " vs " in raw.lower():
            self.options = [opt.strip() for opt in raw.split("vs") if opt.strip()]
        elif "," in raw:
            self.options = [opt.strip() for opt in raw.split(",") if opt.strip()]
        else:
            single = raw.strip()
            if single:
                self.options = [single, f"Not choosing {single}"]
            else:
                self.options = ["Option A", "Option B"]

        if len(self.options) < 2:
            self.options.append("Alternative choice")

    def analyze_options(self):
        print("📊 Scoring each option...\n")

        factor_keywords = {
            "career impact": {
                "placements": {"DSA": 9, "Internship": 6},
                "experience": {"Internship": 8, "DSA": 6}
            },
            "time efficiency": {
                "time constraint": {"DSA": 4, "Internship": 8}
            },
            "skill growth": {
                "learning": {"DSA": 9, "Internship": 7},
                "skills": {"DSA": 9, "Internship": 7}
            },
            "risk": {
                "uncertain": {"DSA": 6, "Internship": 4},
                "risky": {"DSA": 5, "Internship": 5}
            }
        }

        for opt in self.options:
            scores = {"career impact": 5, "time efficiency": 5, "skill growth": 5, "risk": 5}
            pros, cons = [], []

            for q, ans in self.answers.items():
                for factor, mapping in factor_keywords.items():
                    for kw, effects in mapping.items():
                        if kw in ans.lower():
                            val = effects.get(opt, scores[factor])
                            scores[factor] = val
                            if val >= 7:
                                pros.append(f"Strong {factor} ({val}/10)")
                            elif val <= 4:
                                cons.append(f"Weak {factor} ({val}/10)")

            while len(pros) < 3:
                pros.append(f"General advantage of {opt}")
            while len(cons) < 3:
                cons.append(f"Possible drawback of {opt}")

            total_score = sum(scores.values())
            self.analysis[opt] = {"pros": pros, "cons": cons, "scores": scores, "total": total_score}

    def recommend(self):
        print("📌 Problem:")
        print(f" {self.problem}\n")

        print("⚖️ Options Compared:")
        for i, opt in enumerate(self.options, 1):
            print(f" Option {i}: {opt}")
        print()

        print("📊 Scoring Breakdown:")
        for opt, data in self.analysis.items():
            avg_score = data["total"] / len(data["scores"])
            print(f" {opt}: {avg_score:.1f}/10")
        print()

        best = max(self.analysis.items(), key=lambda x: x[1]["total"])
        confidence = min(100, 50 + best[1]["total"] * 2)

        print("✅ Final Decision:")
        print(f" I recommend **{best[0]}**.\n")

        print("📊 Confidence:")
        print(f" {confidence}%\n")

        print("🛠 Action Plan:")
        steps = [
            f"- Step 1: Define the exact scope of {best[0]} clearly.",
            "- Step 2: List resources you’ll need (time, money, people, tools).",
            "- Step 3: Identify potential risks and prepare mitigation strategies.",
            "- Step 4: Break the decision into smaller milestones with deadlines.",
            "- Step 5: Review progress regularly and adjust if needed."
        ]
        for step in steps:
            print(step)

        decision_record = {
            "problem": self.problem,
            "recommendation": best[0],
            "confidence": confidence,
            "analysis": self.analysis,
            "action_plan": steps
        }
        self.save_memory(decision_record)

    def run(self):
        print("Hello! I’m your smart decision advisor. Let’s work through this together.\n")
        self.get_problem()
        self.ask_questions()
        self.extract_options()
        self.analyze_options()
        self.recommend()


if __name__ == "__main__":
    agent = SmartDecisionAgent()
    agent.run()
