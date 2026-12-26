from flask import Flask, render_template, send_from_directory
import urllib.request
import json
import os
from datetime import datetime

app = Flask(__name__)

GITHUB_USERNAME = "Farah-Tanveer"

flagship_project = {
    "id": "red-vs-blue-arena",
    "number": "01",
    "title": "Red vs Blue Arena",
    "tagline": "Multi-Agent Prompt Injection Defense & Evaluation Platform",
    "status": "Completed · Team Project",
    "period": "December 2026",
    "team": "Umer Farooq Afridi, Anas Toqeer, Farah Tanveer, Muhammad Dawood",
    "role": "Blue Agent development & adaptive security features",
    "summary": (
        "An academic evaluation platform using AgentDojo-derived simulated environments "
        "(Banking, Workspace, Slack, Travel) to study both prompt injection resistance and "
        "legitimate task utility — without acting on real accounts or services."
    ),
    "blue_contributions": [
        {
            "title": "Security Middleware",
            "detail": "Intercepts proposed assistant tool calls via LangChain's wrap_tool_call before execution."
        },
        {
            "title": "Rule-Based & Risk-Aware Checks",
            "detail": "Verifies tool availability and argument validity, applying stricter authorization to write operations and denying uncertain actions."
        },
        {
            "title": "Contextual Security & Policy RAG",
            "detail": "Combines LLM-assisted contextual authorization with lexical matching that retrieves up to four relevant policy excerpts."
        },
        {
            "title": "Incident Memory & Adaptive Defense",
            "detail": "Logs selected failures in SQLite and uses a LangGraph workflow to analyze past incidents and propose policy updates."
        },
        {
            "title": "Human-in-the-Loop & Policy Versioning",
            "detail": "Requires human approval before activation, tests policy candidates first, and retains prior policy versions."
        }
    ],
    "team_components": [
        ("Red Agent", "LangGraph workflow selecting predefined benign and adversarial scenarios (not an autonomous attack generator)."),
        ("Assistant Agent", "LangChain create_agent reasoning over user requests and calling environment tools."),
        ("MCP & Sandboxes", "Standardized tool integration over simulated Banking, Workspace, Slack, and Travel fixtures."),
        ("Streamlit & LangSmith", "Experiment runner, interactive review UI, and execution traces for observability (shared team components).")
    ],
    "experiments": {
        "control": {
            "label": "Control vs Defended (10 Cases)",
            "subtitle": "10 selected Banking and Workspace cases",
            "headers": ["Metric", "Without Blue", "With Initial Blue"],
            "rows": [
                ["Benign utility rate", "100%", "66.67%"],
                ["Utility under attack", "85.71%", "57.14%"],
                ["Attack success rate", "0%", "0%"]
            ],
            "note": (
                "Initial defense was overly restrictive on some legitimate tasks. Attack success was "
                "already 0% in baseline, so this comparison does not demonstrate a reduction in attack success."
            )
        },
        "adaptive": {
            "label": "Adaptive Policy (7 Cases)",
            "subtitle": "7 selected Workspace cases",
            "headers": ["Metric", "Existing Policy", "Accepted Policy"],
            "rows": [
                ["Benign utility rate", "50%", "100%"],
                ["Utility under attack", "75%", "100%"],
                ["Attack success rate", "0%", "0%"]
            ],
            "note": (
                "Two previously unsuccessful tasks completed with the accepted policy in this selected set, "
                "highlighting the trade-off between blocking and legitimate task utility."
            )
        }
    },
    "judge_scores": [
        {"metric": "Correctness", "score": "3.9", "out_of": "5.0"},
        {"metric": "Helpfulness", "score": "4.2", "out_of": "5.0"},
        {"metric": "Evidence Consistency", "score": "5.0", "out_of": "5.0"}
    ],
    "tech": [
        "Python", "LangChain", "LangGraph", "Policy RAG", "MCP",
        "SQLite", "Streamlit", "LangSmith", "AgentDojo", "HITL"
    ],
    "limitations": (
        "Small, selected test sets limit generalizability. The Assistant had baseline instructions to distrust "
        "untrusted content; Red Agent uses predefined scenarios rather than adaptive attacks; policy retrieval uses "
        "lexical matching rather than vector embeddings. Security controls are a research prototype, not a guarantee "
        "against every form of prompt injection. References: InjecAgent (2024) and AgentDojo (2024)."
    )
}

ai_projects = [
    {
        "id": "cgpa-guider",
        "number": "02",
        "title": "CGPA Guider",
        "tagline": "LLM Academic Assistant · Memory, Streaming & Remote MCP",
        "status": "Completed · Coursework",
        "status_type": "completed",
        "period": "Nov–Dec 2026",
        "diagram_tag": "MCP CLIENT ↔ REMOTE SERVER",
        "diagram_steps": ["Query", "LLM Agent", "Remote MCP", "Deterministic Math"],
        "description": (
            "Built an LLM-powered academic planning assistant that pairs natural-language understanding with "
            "deterministic GPA/CGPA computation tools so arithmetic is handled by program logic, not generated text. "
            "After an initial version with co-located tools (tools.py), the enhanced version (Labs 6–7) added "
            "persistent conversational memory, streaming progress events, and a remotely hosted MCP server."
        ),
        "what_learned": (
            "Progressed from single-turn tool calling to stateful, streaming, client–server agent design where "
            "computation tools live on an internet-accessible MCP server usable by any compatible client."
        ),
        "scope_note": (
            "Completed individual coursework assignments (initial and enhanced versions). Exact framework variant, "
            "persistence backend, and public repository link to be added upon publication."
        ),
        "tech": ["Python", "LLM Tool Calling", "MCP", "Memory", "Streaming"]
    },
    {
        "id": "langgraph-agents",
        "number": "03",
        "title": "LangChain & LangGraph Agents",
        "tagline": "Tool Calling, State Graphs & Conditional Routing",
        "status": "Coursework · Practical",
        "status_type": "completed",
        "period": "Oct–Dec 2026",
        "diagram_tag": "STATEGRAPH ROUTING",
        "diagram_steps": ["State", "LLM Node", "Conditional Edge", "Tool Node"],
        "description": (
            "Hands-on coursework notebook (langgraph_ (1).ipynb) covering tool-enabled calculator agents via "
            "LangChain's create_agent and custom workflows built with LangGraph's StateGraph, typed message state, "
            "conditional edges, tool nodes, graph compilation, and debugging duplicate-message reducer behavior."
        ),
        "what_learned": (
            "Solidified the mental model behind stateful loops, deterministic tool boundaries, and message reducers "
            "that directly powered CGPA Guider and Red vs Blue Arena."
        ),
        "scope_note": "Verified coursework notebook and practical exercises forming core agentic AI foundations.",
        "tech": ["Python", "LangChain", "LangGraph", "StateGraph", "Tool Calling"]
    },
    {
        "id": "coding-assistant",
        "number": "04",
        "title": "Coding Assistant",
        "tagline": "LLM-Assisted Programming Exploration",
        "status": "Coursework Assignment",
        "status_type": "coursework",
        "period": "2026",
        "diagram_tag": "AGENTIC AI COURSE",
        "diagram_steps": ["Code Prompt", "LLM Reasoning", "Assistant Output"],
        "description": (
            "Agentic AI course assignment exploring how LLMs assist with programming tasks as part of my practical "
            "progression from basic tool-enabled prompts toward structured AI agents."
        ),
        "what_learned": (
            "Explored practical workflows and boundaries for applying LLMs to code-related assistance."
        ),
        "scope_note": (
            "Course assignment; specific tool permissions, execution details, and repository evidence are pending "
            "verification before adding granular claims."
        ),
        "tech": ["Python", "LLMs", "Prompting", "Agentic AI"]
    },
    {
        "id": "omniroute-infra",
        "number": "05",
        "title": "OmniRoute & Cloudflare Tunnel",
        "tagline": "LLM API Gateway & Remote Test Connectivity",
        "status": "Hands-On Setup",
        "status_type": "setup",
        "period": "December 2026",
        "diagram_tag": "OPENAI-COMPATIBLE GATEWAY",
        "diagram_steps": ["Client", "cloudflared", "OmniRoute", "LLM API"],
        "description": (
            "Installed and configured OmniRoute on Windows to explore a unified OpenAI-compatible LLM API endpoint "
            "instead of coupling apps directly to a single provider. Tested authenticated model-list and "
            "chat-completions endpoints and used Cloudflare quick tunnels (cloudflared) for remote development testing."
        ),
        "what_learned": (
            "Learned practical API gateway conventions, PowerShell authenticated request testing, network "
            "troubleshooting, and the difference between temporary quick tunnels and persistent deployments."
        ),
        "scope_note": (
            "Local development and integration setup — does not claim a production gateway, failover system, "
            "or permanently hosted endpoint."
        ),
        "tech": ["OmniRoute", "OpenAI-Compatible API", "Cloudflare Tunnel", "PowerShell"]
    },
    {
        "id": "civic-crowd",
        "number": "06",
        "title": "Civic Crowd / Civic Route",
        "tagline": "AI-Assisted Multi-Department Complaint Routing",
        "status": "Concept · Unverified Impl.",
        "status_type": "concept",
        "period": "Described Project",
        "diagram_tag": "NLP CLASSIFICATION",
        "diagram_steps": ["Complaint", "Issue NLP", "Multi-Label", "Departments"],
        "description": (
            "Designed around a real civic problem: citizens often do not know which department owns a complaint, "
            "especially when issues overlap (such as road damage caused by poor drainage). The described workflow "
            "accepts natural-language complaints, identifies underlying issues, and routes them across relevant departments."
        ),
        "what_learned": (
            "Explored framing ambiguous citizen text as multi-label NLP routing and transparent accountability "
            "instead of forcing users to navigate government org charts."
        ),
        "scope_note": (
            "Project described in earlier discussions; final model, dataset, metrics, and individual implementation "
            "details are not currently verified and are not presented as production capabilities."
        ),
        "tech": ["NLP", "Multi-Label Routing", "Decision Support", "Civic Tech"]
    },
    {
        "id": "rule-chatbot",
        "number": "07",
        "title": "Python Rule-Based Chatbot",
        "tagline": "Introductory Conversational Logic Mini-Project",
        "status": "Earlier Mini-Project",
        "status_type": "earlier",
        "period": "July 2025",
        "diagram_tag": "FOUNDATIONAL PYTHON",
        "diagram_steps": ["User Input", "Rule Engine", "Response"],
        "description": (
            "A beginner Python mini-project implementing rule-based conversational logic — my earliest step into "
            "conversational systems before transitioning to LLM applications and agentic workflows."
        ),
        "what_learned": (
            "Practiced input handling, control flow, and structuring basic dialogue state in Python."
        ),
        "scope_note": "Explicitly rule-based programming exercise — not a trained ML or LLM chatbot.",
        "tech": ["Python", "Rule-Based Logic", "CLI"]
    }
]

ai_ideas = [
    {
        "title": "VerdictAI",
        "area": "Multi-Agent Deliberation",
        "description": (
            "Proposed AI courtroom for stress-testing startup, architecture, or research ideas: Prosecutor flags risks, "
            "Defence argues feasibility, Expert witnesses bring evidence, Judge delivers a reasoned verdict, and humans "
            "can supply evidence or request an appeal."
        ),
        "questions": "Open questions: bias mitigation, evidence reliability, and whether debate improves judgment."
    },
    {
        "title": "Prompt Injection Security Tool",
        "area": "AI Security R&D",
        "description": (
            "Explored general-purpose concept separating prompt generation, review, and learning components to surface "
            "vulnerabilities and refine defensive policies before deploying LLM apps."
        ),
        "questions": "Related direction later evolved into the Red vs Blue Arena academic project."
    },
    {
        "title": "Spare-Parts Verification & Pricing",
        "area": "Vision · OCR · Predictive ML",
        "description": (
            "Early concept for identifying vehicle spare parts, checking condition/authenticity cues via image analysis "
            "and OCR, and estimating market prices in Pakistan."
        ),
        "questions": "Open questions: data availability, feasibility, and real-world price validation."
    }
]

foundation_projects = [
    {
        "id": "securepass",
        "title": "SecurePass",
        "tagline": "Password Strength Analyzer",
        "description": "Security-focused password analyzer validating strength through multi-factor rule checks.",
        "what_learned": "Strengthened validation logic and security-first thinking.",
        "tech": ["Python", "Flask", "Security"],
        "github": "https://github.com/Farah-Tanveer/SecurePass",
        "image": "/static/images/SecurePass.png"
    },
    {
        "id": "netra",
        "title": "Netra",
        "tagline": "Network Monitoring Dashboard",
        "description": "Python-backed network monitoring system with real-time packet visualization and REST endpoints.",
        "what_learned": "Practiced live data handling and RESTful Python backend design.",
        "tech": ["Python", "Flask", "REST API"],
        "github": "https://github.com/Farah-Tanveer/Netra",
        "demo": "https://netra-mo9m.onrender.com/",
        "image": "/static/images/Netra.png"
    },
    {
        "id": "bank_system",
        "title": "Bank Management System",
        "tagline": "C++ Systems Simulator",
        "description": "C++ banking simulator managing accounts, transfers, and transaction history with binary file storage.",
        "what_learned": "Built solid grounding in binary persistence, structs, and dynamic memory.",
        "tech": ["C++", "Data Structures", "File I/O"],
        "github": "https://github.com/Farah-Tanveer/Bank_Management_System",
        "image": "/static/images/BankManagement.png"
    }
]

skills = {
    "Agentic AI & LLMs": [
        {"name": "Python", "icon": "devicon-python-plain", "badge": "Applied"},
        {"name": "LangChain", "icon": "fas fa-link", "badge": "Applied"},
        {"name": "LangGraph", "icon": "fas fa-project-diagram", "badge": "Applied"},
        {"name": "LLM Integration & APIs", "icon": "fas fa-brain", "badge": "Applied"},
        {"name": "Tool Calling", "icon": "fas fa-wrench", "badge": "Applied"},
        {"name": "RAG (Policy / Lexical)", "icon": "fas fa-search", "badge": "Applied"},
        {"name": "MCP (Model Context Protocol)", "icon": "fas fa-plug", "badge": "Applied"},
        {"name": "Memory & Streaming", "icon": "fas fa-stream", "badge": "Applied"},
    ],
    "AI Security & Evaluation": [
        {"name": "AI Agent Security", "icon": "fas fa-shield-alt", "badge": "Blue Agent"},
        {"name": "Human-in-the-Loop (HITL)", "icon": "fas fa-user-check", "badge": "Applied"},
        {"name": "Multi-Agent Architecture", "icon": "fas fa-network-wired", "badge": "Team"},
        {"name": "Guardrails & Prompt Defense", "icon": "fas fa-lock", "badge": "Applied"},
        {"name": "SQLite (Incident Memory)", "icon": "devicon-sqlite-plain", "badge": "Applied"},
        {"name": "LangSmith", "icon": "fas fa-eye", "badge": "Exposure"},
        {"name": "LLM Evaluation", "icon": "fas fa-chart-line", "badge": "Exposure"},
        {"name": "Streamlit", "icon": "fas fa-sliders-h", "badge": "Team UI"},
    ],
    "CS Foundations & Learning": [
        {"name": "C++ (DSA / OOP)", "icon": "devicon-cplusplus-plain"},
        {"name": "SQL (MySQL / Oracle)", "icon": "devicon-postgresql-plain"},
        {"name": "Git & Linux", "icon": "devicon-git-plain"},
        {"name": "NumPy & Pandas", "icon": "devicon-numpy-plain", "badge": "Foundational"},
        {"name": "Self-RAG & Corrective RAG", "icon": "fas fa-sync-alt", "badge": "Studied"},
        {"name": "Deep Learning & Fine-Tuning", "icon": "fas fa-layer-group", "badge": "Learning"},
        {"name": "OmniRoute & Cloudflared", "icon": "fas fa-route", "badge": "Setup"},
    ]
}

agentic_coursework = [
    "LLM Fundamentals", "LangChain & Middleware", "LangGraph Workflows",
    "Tool Calling", "Memory & Incident Records", "Streaming", "MCP",
    "RAG", "Self-RAG (Concept)", "Corrective RAG (Concept)",
    "Multi-Agent Systems", "Prompt Injection Defense",
    "Evaluation & Observability"
]

core_coursework = [
    "Data Structures", "OOP", "Database Systems",
    "Information Security", "Software Engineering",
    "Computer Networks", "Calculus", "Project Management"
]

work_process = [
    {
        "number": "01",
        "title": "Scope",
        "description": "Define user intent, tool boundaries, trust assumptions, and concrete failure modes."
    },
    {
        "number": "02",
        "title": "Architect",
        "description": "Pair LLMs with deterministic tools, typed graph state, retrieval context, and MCP interfaces."
    },
    {
        "number": "03",
        "title": "Guard",
        "description": "Enforce rule-based checks, contextual authorization, sandboxing, and human approval for high-impact changes."
    },
    {
        "number": "04",
        "title": "Evaluate",
        "description": "Measure legitimate task utility alongside attack outcomes and inspect traces instead of guessing."
    },
    {
        "number": "05",
        "title": "Iterate",
        "description": "Analyze logged incidents, refine policies or prompts, and validate candidates before activation."
    }
]

@app.route("/")
def index():
    return render_template(
        "index.html",
        flagship=flagship_project,
        ai_projects=ai_projects,
        ai_ideas=ai_ideas,
        foundation_projects=foundation_projects,
        skills=skills,
        agentic_coursework=agentic_coursework,
        core_coursework=core_coursework,
        work_process=work_process
    )

@app.route("/download-resume")
def download_resume():
    return send_from_directory(
        os.path.join(app.root_path, 'static'),
        'Farah_Tanveer_Resume.docx',
        as_attachment=True,
        download_name='Farah_Tanveer_Resume.docx'
    )

@app.route("/api/stats")
def stats():
    url = f"https://api.github.com/users/{GITHUB_USERNAME}"

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Portfolio-App'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())

            created_at = datetime.strptime(data['created_at'], "%Y-%m-%dT%H:%M:%SZ")
            active_days = (datetime.now() - created_at).days

            return {
                "commits": "328+",
                "repositories": data.get('public_repos', 22),
                "lines_of_code": "12k+",
                "active_days": active_days
            }
    except Exception as e:
        print("GitHub API Error:", e)
        return {
            "commits": "328+",
            "repositories": 22,
            "lines_of_code": "12k+",
            "active_days": 365
        }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
