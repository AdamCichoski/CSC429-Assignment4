from dataclasses import dataclass
from typing import List, Set, Dict, Any, Iterable

@dataclass
class Rule:
    antecedents: List[str]
    consequent: str
    priority: int = 0
    name: str = ""

class ForwardChainingEngine:
    def __init__(self, rules: List[Rule], initial_facts: Iterable[str] | None = None):
        self.rules: List[Rule] = rules
        self.facts: Set[str] = set()
        self.trace: List[Dict[str, Any]] = []

        # If any initial facts are provided, assert them using the helper
        if initial_facts:
            self.assert_facts(initial_facts)

    def assert_facts(self, facts: Iterable[str]) -> None:
        """Store initial facts into the working memory."""
        for f in facts:
            self.facts.add(f)

    def can_fire(self, rule: Rule) -> bool:
        """TODO: Return True if all antecedents are true and consequent not yet known."""   
        # Check that all antecedents are present
        if not all(ant in self.facts for ant in rule.antecedents):
            return False

        # Do not fire if the consequent is already known
        if rule.consequent in self.facts:
            return False

        return True

    def run(self) -> None:
        """TODO: Implement the forward chaining loop."""
        # while there are rules that can fire:
        #     select one rule (students decide tie-breaking)
        #     add its consequent to facts
        #     record in trace
        while True:
            applicable_rules = [r for r in self.rules if self.can_fire(r)]

            if not applicable_rules:
                break

            # Highest priority first, then by rule name for deterministic behavior
            applicable_rules.sort(key=lambda r: (-r.priority, r.name))

            rule_to_fire = applicable_rules[0]

            # Add the new fact
            self.facts.add(rule_to_fire.consequent)

            # Record trace for explanation/debugging
            self.trace.append(
                {
                    "rule_name": rule_to_fire.name,
                    "added_fact": rule_to_fire.consequent,
                    "antecedents": list(rule_to_fire.antecedents),
                    "priority": rule_to_fire.priority,
                }
            )

    def conclusions(self) -> Dict[str, List[str]]:
        """TODO: Return separated results (recommendations, specs, other facts)."""
        recommendations = sorted(
            [f for f in self.facts if f.startswith("recommend:")]
        )
        specs = sorted(
            [f for f in self.facts if f.startswith("spec:")]
        )
        other = sorted(
            [
                f
                for f in self.facts
                if not (f.startswith("recommend:") or f.startswith("spec:"))
            ]
        )

        return {
            "recommendations": recommendations,
            "specs": specs,
            "other": other,
        }
