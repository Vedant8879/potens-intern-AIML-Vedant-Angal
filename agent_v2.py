import json
from enum import Enum
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

# ==========================================
# 1. CORE PRODUCTION SYSTEM TOOLS
# ==========================================
CRASH_LOG_DATABASE = [
    {"issue_id": "BUG-404", "error_sym": "NullPointerException", "file": "auth_service.py"},
    {"issue_id": "BUG-500", "error_sym": "OutOfMemoryError", "file": "image_processor.py"}
]

def query_crash_history(error_signature: str) -> str:
    matches = [bug for bug in CRASH_LOG_DATABASE if error_signature.lower() in bug["error_sym"].lower()]
    if matches:
        return f"Tool Action Successful: Found bug pattern ID {matches[0]['issue_id']} inside file system file '{matches[0]['file']}'."
    return f"Tool Action Successful: Scan clear. Signature variant '{error_signature}' is clean."

def routing_lookup_team(component: str) -> str:
    return f"Tool Action Successful: Dispatched system request alerts to internal engineering team for sector: '{component}'."

def generate_developer_ticket(summary: str, severity: str) -> str:
    return f"Tool Action Successful: Tracking artifact recorded as ticket level [{severity}]."

def escalate_to_human_operator(ticket_text: str, contextual_clues: str) -> str:
    """Invoked automatically when triage algorithms hit low confidence boundaries."""
    return f"HITL ROUTE INITIATED: Issue queued for human intervention. Diagnostics: '{contextual_clues}'."

# ==========================================
# 2. DESIGN SCHEMAS
# ==========================================
class AppCategory(str, Enum):
    AUTH = "Authentication"
    SYNC = "Data Sync"
    PERF = "Performance"
    UI = "UI/UX Visuals"
    HUMAN_REVIEWTARGET = "Escalated for Human Review"

class BugPriority(str, Enum):
    P0 = "P0"
    P1 = "P1"
    P2 = "P2"

class AvailableTools(str, Enum):
    CRASH_LOOKUP = "query_crash_history"
    TEAM_ROUTING = "routing_lookup_team"
    CREATE_TICKET = "generate_developer_ticket"
    ESCALATE_HITL = "escalate_to_human_operator"

class TriageResult(BaseModel):
    category: AppCategory
    priority: BugPriority
    next_tool: AvailableTools
    tool_arguments: Dict[str, Any]
    reasoning: List[str]
    why: str
    confidence_score: float

# ==========================================
# 3. ADVANCED TRIAGE AGENT CORE
# ==========================================
class AdvancedBugTriageAgent:
    def __init__(self):
        self.tool_registry = {
            "query_crash_history": query_crash_history,
            "routing_lookup_team": routing_lookup_team,
            "generate_developer_ticket": generate_developer_ticket,
            "escalate_to_human_operator": escalate_to_human_operator
        }

    def evaluate_report(self, bug_text: str, metadata: Optional[Dict[str, Any]] = None) -> TriageResult:
        meta = metadata or {}
        text_lower = bug_text.lower()
        trace = ["Step 1: Commencing triage validation lifecycle."]
        
        # Calculate matching overlap across target conditions
        matching_sectors = 0
        if any(w in text_lower for w in ["login", "password", "auth"]): matching_sectors += 1; category = AppCategory.AUTH
        if any(w in text_lower for w in ["sync", "download", "upload"]): matching_sectors += 1; category = AppCategory.SYNC
        if any(w in text_lower for w in ["slow", "lag", "freeze"]): matching_sectors += 1; category = AppCategory.PERF
        if any(w in text_lower for w in ["color", "font", "button"]): matching_sectors += 1; category = AppCategory.UI
        
        if matching_sectors == 0:
            category = AppCategory.HUMAN_REVIEWTARGET
            confidence = 0.30
            trace.append("Warning: Unrecognized issue pattern structure. Category unassigned.")
        elif matching_sectors > 1:
            category = AppCategory.HUMAN_REVIEWTARGET
            confidence = 0.45
            trace.append("Warning: Cross-domain conflict detected. Overlapping keywords present.")
        else:
            confidence = 0.95
            trace.append(f"Confirmed sector matching rules: Category set to {category.value}.")

        # Handle priority mapping
        if any(w in text_lower for w in ["crash", "nullpointer", "oom"]):
            priority = BugPriority.P0
            trace.append("Priority assessed as high critical (P0).")
        elif any(w in text_lower for w in ["error", "fail"]) or meta.get("premium_tier"):
            priority = BugPriority.P1
            trace.append("Priority assessed as major feature blocker (P1).")
        else:
            priority = BugPriority.P2
            trace.append("Priority assessed as standard low-tier issue (P2).")

        # Evaluate execution vectors using confidence thresholds
        if confidence < 0.60:
            next_tool = AvailableTools.ESCALATE_HITL
            tool_args = {"ticket_text": bug_text, "contextual_clues": f"Score {confidence} below human-in-the-loop threshold."}
            why = "Confidence score dropped below boundary limits due to structural vocabulary ambiguity. Diverting payload routing loop to human agents."
        else:
            if priority == BugPriority.P0:
                next_tool = AvailableTools.CRASH_LOOKUP
                tool_args = {"error_signature": "NullPointerException" if "null" in text_lower else "GeneralCrash"}
                why = "Urgent infrastructure failure profile. Running targeted historical database error search."
            elif priority == BugPriority.P1:
                next_tool = AvailableTools.TEAM_ROUTING
                tool_args = {"component": category.value}
                why = "System features functional but degraded. Locating correct engineering directory for immediate ticket routing."
            else:
                next_tool = AvailableTools.CREATE_TICKET
                tool_args = {"summary": bug_text, "severity": priority.value}
                why = "Low systemic impact. Formatting automated ticket artifact for normal queue backlog refinement cycles."

        return TriageResult(
            category=category, priority=priority, next_tool=next_tool,
            tool_arguments=tool_args, reasoning=trace, why=why, confidence_score=confidence
        )

    def run_live(self, bug_text: str, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        decision = self.evaluate_report(bug_text, metadata)
        python_function = self.tool_registry[decision.next_tool.value]
        execution_output = python_function(**decision.tool_arguments)
        return {"agent_triage_decision": decision.model_dump(), "real_tool_execution_result": execution_output}