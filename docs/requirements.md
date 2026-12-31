
# GenCyberAI — Software Requirements

## Project Information

Project: GenCyberAI

Full Title: An Automated Cyber Range Platform for Dynamic Vulnerability Injection and AI-Driven Threat Simulation

Status: Proposal Approved

Development OS: EndeavourOS Linux

Target Deployment OS: Windows 11 (Docker Desktop / WSL2)

## 1. Project Objective

Develop a local-first, AI-assisted cyber range platform that converts natural language prompts into isolated, dynamically configured cybersecurity training labs.

The system will automate lab deployment, controlled vulnerability configuration, threat simulation, telemetry collection, risk assessment, and PDF reporting.

## 2. Functional Requirements

- FR-01: Accept natural language cybersecurity lab requests.
- FR-02: Generate and validate structured JSON deployment blueprints using Pydantic.
- FR-03: Automatically deploy isolated Docker-based lab environments.
- FR-04: Configure supported vulnerabilities using modular templates, environment variables, and seeded data.
- FR-05: Perform authorized, non-destructive security verification inside the deployed lab.
- FR-06: Capture and stream real-time container logs and simulation events using WebSockets.
- FR-07: Evaluate verified vulnerabilities using CVSS v3.1 metrics.
- FR-08: Generate downloadable PDF security audit reports.
- FR-09: Safely terminate and remove deployed labs and their resources.

## 3. Non-Functional Requirements

- NFR-01: Enforce lab isolation and outbound network restrictions.
- NFR-02: Limit target containers to a maximum of 512 MB RAM each and support CPU-based local AI inference.
- NFR-03: Support Linux and Windows 11 using Docker Desktop and WSL2.
- NFR-04: Operate offline after initial setup without paid external APIs.
- NFR-05: Provide immediate UI feedback and real-time updates without full-page reloads.

## 4. AI Requirements

### AI-01: Prompt-to-Blueprint Generation

Use Ollama with a supported local language model to interpret natural language scenarios and generate validated JSON blueprints.

### AI-02: Adaptive Threat Simulation

Use a controlled, rule-based state machine that evaluates target responses and selects permitted verification actions.

### AI-03: Audit and Remediation Synthesis

Summarize verified security findings, correlate logs, and generate contextual remediation guidance.

## 5. Core System Modules

1. Web Dashboard
2. FastAPI Backend
3. SQLite Database
4. Local AI Engine
5. Docker Orchestration Engine
6. Vulnerability Template Library
7. Controlled Red Agent
8. Telemetry and Monitoring Engine
9. CVSS Evaluation Engine
10. PDF Reporting Engine

## 6. Technology Stack

Frontend: HTML5, CSS3, Vanilla JavaScript

Backend: Python 3.10+, FastAPI, Pydantic

Database: SQLite

AI Runtime: Ollama

AI Models: Phi-3 Mini / Llama 3 8B (tentative)

Containers: Docker Engine, Docker Compose

Communication: REST APIs, WebSockets

PDF Generation: ReportLab

Version Control: Git and GitHub

## 7. Research Validation

RQ-1: Evaluate local LLM blueprint reliability using 50 diverse natural language prompts.

RQ-2: Evaluate dynamic vulnerability parameterization against static scenario dependencies.

RQ-3: Compare automated security findings, telemetry, and CVSS assessments against manually verified baselines.

## 8. Security Constraints

- Run vulnerable applications only inside explicitly authorized local training environments.
- Restrict outbound network access from lab containers.
- Use synthetic test data and dummy credentials.
- Validate AI-generated configurations before deployment.
- Restrict deployment to approved application and vulnerability templates.
- Prevent arbitrary user prompts from becoming unrestricted host commands.
- Protect Docker daemon access and host resources.
- Ensure lab cleanup does not affect unrelated containers or networks.

## 9. Final Deliverables

- Fully functional GenCyberAI application
- Interactive web dashboard
- AI-assisted prompt-to-lab generation
- Dynamic Docker-based training labs
- Controlled threat simulation
- Live telemetry monitoring
- CVSS-based security assessment
- Downloadable PDF reports
- Source code and GitHub repository
- SRS and SDS documentation
- Linux and Windows setup instructions
- Research evaluation results
- Final FYP demonstration

## 10. Development Strategy

Development will follow 15 phases, beginning with architecture and requirements and ending with testing, documentation, Windows 11 deployment, and final handover.

Every major module must be tested before integration.

All implementations must remain aligned with the approved FYP proposal.
