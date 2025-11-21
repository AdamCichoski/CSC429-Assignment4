from typing import List
from engine import ForwardChainingEngine
from kb_loader import load_rules

KB_PATH = "kb/laptop_rules.json"

def ask_yes_no(prompt: str) -> bool:
    answer = input(prompt + " (y/n): ").strip().lower()
    return answer.startswith("y")


def collect_initial_facts() -> List[str]:
    facts: List[str] = []

    # Budget level (only one should be chosen)
    print("Let's start with your budget level.")
    print("1) Low  2) Medium  3) High")
    budget_choice = input("Enter 1, 2, or 3 for your budget: ").strip()

    if budget_choice == "1":
        facts.append("budget_low")
    elif budget_choice == "2":
        facts.append("budget_medium")
    elif budget_choice == "3":
        facts.append("budget_high")

    # Usage patterns / needs
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")

    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")

    if ask_yes_no("Are you mainly doing office/productivity tasks (Word, Excel, web, etc.)?"):
        facts.append("office_only")

    if ask_yes_no("Do you plan to play modern 3D games?"):
        facts.append("gaming")

    if ask_yes_no("Will you be doing creative work (photo/video editing, 3D, etc.)?"):
        facts.append("creative_work")

    if ask_yes_no("Do you prefer or need a large screen (15\" or bigger)?"):
        facts.append("large_screen")

    if ask_yes_no("Do you travel often with your laptop?"):
        facts.append("travel_often")

    if ask_yes_no("Do you need AI acceleration (machine learning, AI workloads, etc.)?"):
        facts.append("needs_ai_accel")

    # OS preferences
    print("\nDo you have a preferred operating system?")
    print("1) Windows  2) macOS  3) Linux  4) No strong preference")
    os_choice = input("Enter 1, 2, 3, or 4: ").strip()

    if os_choice == "1":
        facts.append("pref_os_windows")
    elif os_choice == "2":
        facts.append("pref_os_macos")
    elif os_choice == "3":
        facts.append("pref_os_linux")

    return facts


def print_conclusions(conclusion_dict):
    recommendations = conclusion_dict.get("recommendations", [])
    specs = conclusion_dict.get("specs", [])
    other = conclusion_dict.get("other", [])

    print("\n=== Inference Results ===")

    if recommendations:
        print("\nRecommended laptop type(s):")
        for rec in recommendations:
            # Strip the "recommend:" prefix for nicer display
            print(f" - {rec.replace('recommend:', '').replace('_', ' ').title()}")
    else:
        print("\nNo specific laptop type recommendation could be made.")

    if specs:
        print("\nSuggested specifications / constraints:")
        for spec in specs:
            print(f" - {spec.replace('spec:', '').replace('_', ' ').title()}")
    else:
        print("\nNo specific hardware specs were inferred.")

    # Optional: show final facts for debugging/understanding
    print("\n(All final facts, including initial ones):")
    for fact in other:
        print(f" - {fact}")


def print_trace(engine: ForwardChainingEngine):
    if not engine.trace:
        print("\nNo rules fired.")
        return

    print("\n=== Rule Firing Trace (Explanation) ===")
    for i, step in enumerate(engine.trace, start=1):
        rule_name = step.get("rule_name", "<unnamed>")
        added_fact = step.get("added_fact")
        antecedents = step.get("antecedents", [])
        priority = step.get("priority", 0)

        print(f"\nStep {i}: Rule '{rule_name}' fired (priority {priority})")
        print(f"  Because all of these were true: {', '.join(antecedents)}")
        print(f"  It added fact: {added_fact}")


def main():
    print("Laptop Recommendation Expert System")
    print("-----------------------------------")

    # 1. Load rules from the JSON knowledge base
    rules = load_rules(KB_PATH)

    # 2. Collect initial facts from user
    initial_facts = collect_initial_facts()

    # 3. Run the forward-chaining engine
    engine = ForwardChainingEngine(rules, initial_facts=initial_facts)
    engine.run()

    # 4. Get and display conclusions
    conclusion_dict = engine.conclusions()
    print_conclusions(conclusion_dict)

    # 5. Optionally show explanation/trace
    show_trace = ask_yes_no("\nWould you like to see which rules fired (explanation)?")
    if show_trace:
        print_trace(engine)


if __name__ == "__main__":
    main()
