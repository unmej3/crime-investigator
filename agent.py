"""
🚨 Crime Investigator Agent - Main Definition
Follows Google ADK (Agent Development Kit) patterns
"""

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.tools.agent_tool import AgentTool
from google.genai import types
from typing import List
import json

# Retry configuration for API calls
retry_config = types.HttpRetryOptions(
    attempts=3,
    exp_base=2,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

# ============================================================================
# AGENT 1: INCIDENT INTAKE AGENT
# ============================================================================

def extract_incident_details(report: str) -> dict:
    """Extract incident details from report text"""
    return {
        "crime_type": "harassment",
        "location": "Dadar Railway Station, Mumbai",
        "time": "8:30 PM",
        "urgency": "high",
        "description": report[:100] + "..."
    }

incident_intake_agent = LlmAgent(
    name="incident_intake_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Extracts incident details from user reports",
    instruction="""Extract the following from the user's report:
    - Crime type (harassment, stalking, assault, etc.)
    - Location
    - Time
    - Urgency level (low/medium/high/critical)

    Return as structured data.""",
    tools=[],
)

# ============================================================================
# AGENT 2: DANGER ZONE ANALYZER AGENT
# ============================================================================

def analyze_danger_zone(location: str, crime_type: str) -> dict:
    """Analyze danger level of location"""
    return {
        "danger_score": 7.5,
        "risk_level": "High",
        "risk_factors": ["Poor lighting", "Isolated area", "Late evening"],
        "recommendations": ["Stay in well-lit areas", "Use buddy system", "Call police"]
    }

danger_zone_agent = LlmAgent(
    name="danger_zone_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Analyzes danger level of a location",
    instruction="""Analyze the danger level for a given location and crime type.
    Provide:
    - Danger score (0-10)
    - Risk level (Low/Medium/High/Critical)
    - Risk factors
    - Safety recommendations""",
    tools=[],
)

# ============================================================================
# AGENT 3: POLICE FINDER AGENT
# ============================================================================

def find_police_stations(location: str) -> dict:
    """Find nearest police stations"""
    return {
        "stations": [
            {"name": "Dadar Police Station", "distance_km": 0.3, "address": "Dadar, Mumbai"},
            {"name": "Fort Police Station", "distance_km": 1.2, "address": "Fort, Mumbai"},
        ],
        "helplines": {
            "emergency": "112",
            "police": "100",
            "women_helpline": "1091",
            "ambulance": "102"
        }
    }

police_finder_agent = LlmAgent(
    name="police_finder_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Finds nearest police stations and emergency contacts",
    instruction="""Find the nearest police stations and provide emergency contacts.
    Include:
    - Station names and distances
    - Emergency hotline numbers
    - Contact information""",
    tools=[],
)

# ============================================================================
# AGENT 4: EVIDENCE COLLECTOR AGENT
# ============================================================================

def collect_evidence(incident_summary: str) -> dict:
    """Collect and organize evidence"""
    return {
        "evidence_items": [
            "Physical description of suspect",
            "Witness contact information",
            "CCTV footage location",
            "Incident timeline"
        ],
        "total_items": 4,
        "quality": "Medium"
    }

evidence_agent = LlmAgent(
    name="evidence_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Collects and organizes evidence from incident",
    instruction="""Extract and organize evidence from incident report:
    - Physical evidence
    - Witness information
    - Location details
    - Timeline information""",
    tools=[],
)

# ============================================================================
# AGENT 5: SUSPECT IDENTIFIER AGENT
# ============================================================================

def identify_suspect(description: str) -> dict:
    """Create suspect profile"""
    return {
        "physical_description": description,
        "confidence_level": 65,
        "investigative_leads": [
            "Check CCTV footage from location",
            "Interview nearby witnesses",
            "Review police records for similar cases"
        ]
    }

suspect_agent = LlmAgent(
    name="suspect_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Creates suspect profile and identifies investigative leads",
    instruction="""Create a suspect profile with:
    - Physical description
    - Behavioral patterns
    - Confidence level
    - Investigative leads""",
    tools=[],
)

# ============================================================================
# AGENT 6: LEGAL GUIDANCE AGENT
# ============================================================================

def provide_legal_guidance(crime_type: str, location: str) -> dict:
    """Provide legal guidance"""
    return {
        "applicable_laws": [
            {"act": "Indian Penal Code (IPC)", "sections": ["354", "506", "354D"]},
        ],
        "legal_rights": [
            "Right to file FIR without arrest",
            "Right to police protection",
            "Right to victim support",
            "Right to legal aid"
        ],
        "fir_draft": "Ready for review"
    }

legal_agent = LlmAgent(
    name="legal_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Provides legal guidance and applicable laws",
    instruction="""Provide legal guidance for the incident:
    - Applicable laws and sections
    - Legal rights of victim
    - FIR filing process
    - Support resources""",
    tools=[],
)

# ============================================================================
# AGENT 7: APPROVAL AGENT (MCP Pattern)
# ============================================================================

def approval_checkpoint(investigation_data: dict) -> dict:
    """Human approval checkpoint"""
    return {
        "status": "pending_approval",
        "message": "Investigation complete. Ready for submission.",
        "actions": ["Approve", "Modify", "Save", "Cancel"]
    }

approval_agent = LlmAgent(
    name="approval_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Provides human approval checkpoint before submission",
    instruction="""Present investigation summary for human review:
    - Display complete investigation data
    - Provide approval options
    - Handle user feedback""",
    tools=[],
)

# ============================================================================
# ROOT AGENT - ORCHESTRATOR
# ============================================================================

root_agent = LlmAgent(
    name="crime_investigator",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="7-Agent Crime Investigation System - Root Orchestrator",
    instruction="""You are the Crime Investigator Root Agent.

    Your task is to coordinate 7 specialized agents:
    1. incident_intake_agent - Extract incident details
    2. danger_zone_agent - Analyze danger level
    3. police_finder_agent - Find police stations
    4. evidence_agent - Collect evidence
    5. suspect_agent - Identify suspects
    6. legal_agent - Provide legal guidance
    7. approval_agent - Get human approval

    Process flow:
    1) Accept user's incident report
    2) Delegate to appropriate agents
    3) Collect and synthesize results
    4) Present summary for approval
    5) Return complete investigation

    Always prioritize user safety and legal compliance.""",
    tools=[
        AgentTool(agent=incident_intake_agent),
        AgentTool(agent=danger_zone_agent),
        AgentTool(agent=police_finder_agent),
        AgentTool(agent=evidence_agent),
        AgentTool(agent=suspect_agent),
        AgentTool(agent=legal_agent),
        AgentTool(agent=approval_agent),
    ],
)
