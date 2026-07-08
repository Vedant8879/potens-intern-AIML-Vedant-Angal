import json
from agent_v2 import AdvancedBugTriageAgent

# Mocking single prompt text logic structure (Baseline approach)
def baseline_single_prompt_classifier(text: str) -> dict:
    # Simulates passing raw blobs to a standard classification template without tool pipelines
    text_lower = text.lower()
    if "login" in text_lower:
        return {"category": "Authentication", "priority": "P1", "tool_called": "None"}
    return {"category": "General", "priority": "P2", "tool_called": "None"}

test_suite = [
    ("The app drops with a NullPointerException as soon as I press login!", {"premium_tier": False}),
    ("Data sync fails consistently midway through uploading my project files.", {"premium_tier": False}),
    ("The submission button color is purple instead of teal in dark mode.", {"premium_tier": False}),
    ("The page loading speed is incredibly slow, it lags for over a minute.", {"premium_tier": False}),
    ("I get a clean app crash out of memory error during database file export.", {"premium_tier": True}),
    ("The sign in token is throwing an expired error message on every boot up.", {"premium_tier": True}),
    ("My profile pictures overlap awkwardly with the user text fields.", {"premium_tier": True}),
    ("I can't change my email preferences, the setting toggle won't work.", {"premium_tier": False}),
    ("The app just randomly closed on me when doing nothing specific.", {"premium_tier": False}),
    ("Cloud sync is completely broken, login session token cleared out instantly.", {"premium_tier": True}) # Ambiguous Cross-domain target
]

print(f"{'ID':<3} | {'Input Fragment':<35} | {'Baseline (Cat/Pri)':<20} | {'Agent Loop (Cat/Pri/Tool Called)':<45}")
print("-" * 115)

agent = AdvancedBugTriageAgent()
for idx, (text, meta) in enumerate(test_suite, 1):
    base_res = baseline_single_prompt_classifier(text)
    agent_res = agent.evaluate_report(text, meta)
    
    trunc_txt = text[:32] + "..."
    base_out = f"{base_res['category']}/{base_res['priority']}"
    agent_out = f"{agent_res.category.value}/{agent_res.priority.value} -> {agent_res.next_tool.value}"
    
    print(f"{idx:<3} | {trunc_txt:<35} | {base_out:<20} | {agent_out:<45}")