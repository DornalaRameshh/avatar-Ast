📘 Full Implementation Plan
Virtual Visual Timesheet Assistant

(Using Supervisor Agent Architecture + Anam AI)

1. Goal & Scope
🎯 Goal

Build a virtual visual assistant that:

Appears as a realistic talking avatar

Answers questions about the Timesheet application

Uses only internal documentation

Is read-only, safe, and compliant

❌ Out of Scope

Editing or submitting timesheets

Accessing live user timesheet data

Guessing answers not in documentation

2. Final Tech Stack (STRICT)

This plan uses exactly the stack from your screenshot:

Layer	Technology
Avatar	Anam AI
Orchestration	LangGraph (Supervisor Agent)
Reasoning Model	Cerebras GPT-OSS-120B
Memory	Mem0
Retrieval	ChromaDB
Inference Acceleration	Groq
Protocol (future)	MCP
3. High-Level Architecture
User (Voice / Text)
   ↓
Anam AI (Avatar UI)
   ↓
Speech-to-Text
   ↓
Supervisor Agent (LangGraph)
   ↓
┌───────────────┬────────────────┐
│ Knowledge RAG │ Memory (Mem0)  │  ← Parallel
└───────────────┴────────────────┘
   ↓
Answer Synthesis (Cerebras)
   ↓
Text-to-Speech
   ↓
Anam AI Avatar (Speaks)

4. Agent Architecture (Supervisor-Based)
4.1 Supervisor Agent (Core Brain)

Responsibilities

Understand user intent

Decide which internal agent(s) to use

Combine outputs into a final answer

Allowed routes

knowledge_agent

policy_agent

faq_agent

memory_agent

❗ No action agents (read-only system)

4.2 Knowledge Agent (RAG)

Purpose

Answer “How do I…?” questions

Data

User guides

Help manuals

Workflow documentation

Tech

ChromaDB

Groq (retrieval speed)

Cerebras (final reasoning)

4.3 Policy Agent (RAG)

Purpose

HR / compliance questions

Examples

Overtime rules

Lock periods

Approval rules

4.4 FAQ Agent

Purpose

Fast answers to common questions

Reduces token usage

4.5 Memory Agent (Mem0)

Purpose

Store conversation-level context

Remember:

User role (employee / manager)

Previously asked questions

Preferred language / tone

❗ No personal or sensitive data

5. Data You Must Provide
5.1 Knowledge Sources
/knowledge
  ├── timesheet_user_guide.pdf
  ├── hr_policy.pdf
  ├── workflow.md
  ├── faq.md
  ├── errors.md
  ├── release_notes.md

5.2 Chunking Strategy

Chunk size: 800 tokens

Overlap: 100 tokens

Preserve headings

Attach metadata:

{
  "source": "hr_policy.pdf",
  "section": "Overtime Rules"
}

6. ChromaDB Setup (Multi-PDF RAG)
Ingestion Flow

Load documents

Chunk

Embed

Store in ChromaDB

Retrieval

Top-K = 4

Similarity search only

No web access

7. Supervisor Routing Logic (LangGraph)
Supervisor Prompt
You are a Timesheet Application Supervisor Agent.

Decide which agent should answer the question:
- knowledge
- policy
- faq

Return ONLY the agent name.

LangGraph Flow
Supervisor
   ↓
Conditional Edge
   ↓
Selected RAG Agent


Parallel call:

Memory recall (Mem0)

Knowledge retrieval (ChromaDB)

8. Reasoning & Response Generation
Model

Cerebras GPT-OSS-120B

System Guardrails
Answer ONLY using the provided context.
If the answer is not found, say:
"I don’t see this in the current timesheet documentation."
Do not guess.

9. Memory (Mem0) Usage
What to Store

Conversation summaries

User role

Preferences

What NOT to Store

❌ Timesheet data
❌ Personal identifiers
❌ Credentials

10. Voice + Visual Layer (Anam AI)
Anam AI Role

Visual avatar

Lip sync

Facial expressions

Audio playback

Data Sent to Anam
{
  "text": "Approved timesheets cannot be edited after approval.",
  "tone": "professional",
  "emotion": "neutral"
}


❗ Anam never sees raw docs or policies

11. End-to-End Request Lifecycle
🎤 User speaks
 ↓
📝 Speech-to-Text
 ↓
🧠 Supervisor Agent
 ↓
📚 RAG (ChromaDB + Groq)
 ↓
🧠 Cerebras reasoning
 ↓
🗣️ Text-to-Speech
 ↓
🎭 Anam Avatar speaks

12. API Design
Endpoint
POST /ask

Request
{
  "question": "Can I edit an approved timesheet?"
}

Response
{
  "answer": "No. Approved timesheets are locked.",
  "source": "Workflow – Section 3.2"
}

13. Security & Compliance

Read-only system

No PII ingestion

No database writes

Internal network only (recommended)

Audit logs enabled

14. Performance Strategy

Groq for fast retrieval

Parallel LangGraph execution

Cached embeddings

Short answer limits

Pre-warmed vector DB

15. Testing Plan
Test Categories

Known questions → correct answers

Unknown questions → “not found”

Ambiguous questions → safe fallback

Voice latency

Avatar sync accuracy

16. Deployment Plan
Backend

Dockerized FastAPI

ChromaDB volume

Env-based secrets

Frontend

Anam iframe / SDK

Help button inside Timesheet app

17. Future Enhanceme