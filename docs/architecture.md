
# GenCyberAI — System Architecture

## 1. Architecture Overview

GenCyberAI follows a modular, local-first, client-server architecture.

The platform integrates a browser-based dashboard, FastAPI backend, local AI inference, Docker-based lab orchestration, controlled threat simulation, telemetry collection, and automated security reporting.

## 2. High-Level Architecture

```text
              USER / INSTRUCTOR
                     |
                     v
             WEB DASHBOARD
          HTML / CSS / JavaScript
                     |
              REST / WebSocket
                     |
                     v
              FASTAPI BACKEND
                     |
       +-------------+-------------+
       |             |             |
       v             v             v
  AI SERVICE    LAB MANAGER     SQLITE DB
   (Ollama)       (Docker)     (Sessions)
       |             |
       v             v
 JSON BLUEPRINT  ISOLATED LAB
  (Pydantic)       NETWORK
                     |
              +------+------+
              |             |
              v             v
          TARGET APP      DATABASE
              |
              v
       CONTROLLED RED AGENT
              |
              v
       TELEMETRY COLLECTION
              |
              v
        CVSS EVALUATION
              |
              v
        PDF REPORT ENGINE
              |
              v
           DASHBOARD
```

## 3. Architecture Components

### 3.1 Presentation Layer

Technology: HTML5, CSS3, Vanilla JavaScript

Responsibilities:
- Accept natural language lab requests.
- Display lab deployment status.
- Show active lab instances.
- Stream real-time telemetry.
- Provide simulation controls.
- Allow PDF report downloads.
- Support lab teardown.

### 3.2 API Layer

Technology: Python, FastAPI, Pydantic

Responsibilities:
- Expose REST API endpoints.
- Validate incoming requests.
- Manage lab sessions.
- Coordinate AI and Docker services.
- Provide WebSocket event streaming.
- Handle errors and system status.

### 3.3 Local AI Layer

Technology: Ollama, Phi-3 Mini / Llama 3 8B

Responsibilities:
- Interpret natural language prompts.
- Extract scenario parameters.
- Generate structured JSON blueprints.
- Assist with audit summarization.
- Generate remediation explanations.

All AI outputs must pass deterministic schema validation.

### 3.4 Docker Orchestration Layer

Technology: Docker Engine, Docker Compose

Responsibilities:
- Create isolated lab networks.
- Deploy approved vulnerable application templates.
- Apply permitted configuration parameters.
- Enforce container resource limits.
- Monitor container health.
- Stop and remove lab resources.

### 3.5 Vulnerability Template Layer

Responsibilities:
- Maintain predefined educational vulnerability scenarios.
- Support SQL Injection, XSS, IDOR, and selected misconfigurations.
- Randomize scenario parameters and training flags.
- Use synthetic databases and test accounts.
- Ensure reproducible scenarios through recorded seeds.

### 3.6 Controlled Red Agent

Technology: Python

Responsibilities:
- Discover services inside the assigned lab.
- Perform permitted security checks.
- Verify expected training vulnerabilities.
- Record request and response evidence.
- Generate structured simulation events.

The agent must only interact with explicitly assigned lab targets.

### 3.7 Telemetry Layer

Responsibilities:
- Capture application and container logs.
- Collect HTTP access events.
- Record verification outcomes.
- Build chronological event timelines.
- Stream updates to the dashboard.

### 3.8 Reporting Layer

Technology: ReportLab

Responsibilities:
- Compile verified findings.
- Calculate CVSS v3.1 scores using validated vulnerability characteristics.
- Generate executive and technical summaries.
- Include remediation guidance.
- Produce downloadable PDF reports.

### 3.9 Persistence Layer

Technology: SQLite

Responsibilities:
- Store lab session metadata.
- Store validated blueprints.
- Track deployment states.
- Record simulation events.
- Maintain report references.

## 4. Deployment Architecture

Development environment:
- EndeavourOS Linux
- Python virtual environment
- Docker Engine
- Ollama

Target environment:
- Windows 11
- Docker Desktop with WSL2
- Python runtime
- Ollama

Both environments must use the same application configuration and supported Docker templates.

## 5. Security Boundaries

- The browser never directly controls Docker.
- The AI model never executes host commands.
- The backend only accepts validated deployment blueprints.
- Vulnerable targets operate inside dedicated lab networks.
- External network access is restricted.
- Docker daemon access is limited to trusted orchestration components.
- Lab operations are restricted to resources owned by GenCyberAI.
- Red Agent actions are constrained to the assigned training environment.
- Lab cleanup must not affect unrelated Docker resources.

## 6. Lab Lifecycle

1. CREATED
2. VALIDATING
3. DEPLOYING
4. RUNNING
5. SIMULATING
6. EVALUATING
7. REPORT_READY
8. STOPPING
9. TERMINATED

Failure states must be recorded separately with meaningful error messages.

## 7. Design Principles

- Modular architecture
- Offline-first operation
- Deterministic validation
- Least-privilege execution
- Safe resource isolation
- Reproducible experiments
- Cross-platform portability
- Clear audit trails
- Test-driven verification
- Simple deployment and maintenance
```
