# AI Job Application Assistant

An LLM-powered application that analyzes resumes, evaluates job descriptions, and matches candidates with job opportunities using Python, LangChain, and Groq.

## Overview

AI Job Application Assistant is an applied AI engineering project designed to demonstrate how Large Language Models (LLMs) can be integrated into practical recruitment workflows.

The application supports two primary use cases:

- **Candidate:** Analyze a resume, understand its strengths, and evaluate how well it matches a job description.
- **Company / Recruiter:** Analyze job requirements and screen multiple resumes against a specific job description.

The project focuses on building the core AI processing engine with modular architecture, reusable components, asynchronous execution, and reliable LLM interactions.

## Core Features

- **Resume Analysis:** Extract structured information from resume text, including skills, education, work experience, and professional summary.
- **Job Description Analysis:** Extract key requirements, qualifications, skills, and responsibilities from job descriptions.
- **Resume-to-Job Matching:** Evaluate candidate suitability and generate a structured matching result.
- **Batch Resume Screening:** Analyze multiple resumes and match them against a single job description.
- **Failure Handling:** Handle individual failures during batch processing without losing successful results.

## Engineering & Architecture

This project goes beyond basic LLM API integration. It demonstrates how to design modular and reliable AI-powered workflows using modern Python and LangChain.

The architecture emphasizes separation of concerns, reusable components, asynchronous execution, controlled concurrency, batch processing, provider-independent error handling, and fault tolerance.

It also incorporates software engineering practices such as structured data validation, automated testing, centralized configuration, and environment-based secret management.

### 1. System Architecture

The application follows a layered architecture where each component has a specific responsibility.

```text
                 AI JOB APPLICATION ASSISTANT
                           |
                           v
                  +------------------+
                  |    User Input    |
                  |      (CLI)       |
                  +------------------+
                           |
                           v
                  +------------------+
                  |  Workflow Layer  |
                  |                  |
                  | Orchestration    |
                  +------------------+
                           |
                           v
                  +------------------+
                  |   Service Layer  |
                  |                  |
                  | Application Logic|
                  +------------------+
                           |
                           v
                  +------------------+
                  |    Chain Layer   |
                  |    (LangChain)   |
                  +------------------+
                           |
                +----------+----------+
                |                     |
                v                     v
        +---------------+     +----------------+
        | Prompt        |     | LLM            |
        | Templates     |     | Configuration  |
        +---------------+     +----------------+
                |                     |
                +----------+----------+
                           |
                           v
              +-------------------------+
              |    Reliability Layer    |
              |                         |
              |  - Retry Mechanism      |
              |  - Timeout Protection   |
              |  - Error Handling       |
              +-------------------------+
                           |
                           v
              +-------------------------+
              |      Groq LLM API       |
              |                         |
              |  + Rate Limiter         |
              +-------------------------+
                           |
                           v
              +-------------------------+
              |   Structured Output     |
              |                         |
              |   Pydantic Validation   |
              +-------------------------+
                           |
                           v
                  +------------------+
                  |  Final Results   |
                  +------------------+
```

**Layer responsibilities:**

- **Workflow Layer:** Orchestrates individual and batch processing workflows.
- **Service Layer:** Handles application-level operations and coordinates AI chains.
- **Chain Layer:** Connects prompts, LLM calls, and output processing using LangChain.
- **Prompt Templates:** Define instructions for resume analysis, job description analysis, and matching.
- **LLM Configuration:** Centralizes model initialization and rate-limiting configuration.
- **Reliability Layer:** Provides retry and timeout protection for LLM execution.
- **Provider Adapter:** Normalizes provider-specific errors into application-level error types.
- **Pydantic Schemas:** Validate and represent structured AI outputs.

### 2. Workflow Orchestration

The application supports two main execution workflows.

#### Individual Resume-to-Job Matching

Analyzes one resume and one job description concurrently before generating a matching result.

```text
       +----------------+       +---------------------+
       |  Resume Text   |       | Job Description Text|
       +----------------+       +---------------------+
                |                         |
                v                         v
       +----------------+       +---------------------+
       | Resume         |       | Job Description     |
       | Analysis Chain |       | Analysis Chain      |
       +----------------+       +---------------------+
                |                         |
                +------------+------------+
                             |
                             v
                    +----------------+
                    | asyncio.gather |
                    +----------------+
                             |
                             v
                    +----------------+
                    | Job Matching   |
                    | Chain          |
                    +----------------+
                             |
                             v
                    +----------------+
                    | Match Result   |
                    +----------------+
```

#### Batch Resume Screening

Analyzes multiple resumes, evaluates them against a common job description, and separates successful results from failures.

```text
       +---------------------+
       | Multiple Resumes    |
       +---------------------+
                  |
                  v
       +---------------------+       +---------------------+
       | Batch Resume        |       | Job Description     |
       | Analysis            |       | Analysis             |
       +---------------------+       +---------------------+
                  |                            |
                  +-------------+--------------+
                                |
                                v
                       +----------------+
                       | asyncio.gather |
                       +----------------+
                                |
                                v
                       +----------------+
                       | Prepare Match  |
                       | Inputs         |
                       +----------------+
                                |
                                v
                       +----------------+
                       | job_match_chain|
                       | .abatch()      |
                       +----------------+
                                |
                                v
                    +-----------+-----------+
                    |                       |
                    v                       v
           +----------------+      +----------------+
           | Successful     |      | Failed         |
           | Results        |      | Results        |
           +----------------+      +----------------+
```

### 3. Key Engineering Concepts

| Area                   | Implementation                                               |
| ---------------------- | ------------------------------------------------------------ |
| LLM Integration        | Groq API with LangChain                                      |
| Prompt Management      | Reusable prompt templates                                    |
| Structured Output      | Pydantic schemas and output parsing                          |
| Orchestration          | LangChain Expression Language (LCEL)                         |
| Asynchronous Execution | `asyncio`, `ainvoke()`, `abatch()`                           |
| Concurrency Control    | `asyncio.Semaphore` and `max_concurrency`                    |
| Rate Limiting          | LangChain `InMemoryRateLimiter`                              |
| Retry Mechanism        | Custom provider-independent retry logic                      |
| Timeout Protection     | Custom timeout handling                                      |
| Error Handling         | Provider error normalization and typed exceptions            |
| Batch Processing       | Partial failure handling with successful result preservation |
| Testing                | Pytest unit and integration tests                            |

## Tech Stack

| Technology  | Purpose                                   |
| ----------- | ----------------------------------------- |
| Python 3.13 | Core programming language                 |
| LangChain   | LLM integration and orchestration         |
| Groq        | LLM provider                              |
| Pydantic    | Data validation and structured output     |
| asyncio     | Asynchronous execution                    |
| pytest      | Automated testing                         |
| uv          | Python package and environment management |

## Project Structure

```text
ai-job-application-assistant/
│
├── src/
│   ├── config/
│   │   ├── concurrency.py
│   │   ├── llm.py
│   │   ├── llm_errors.py
│   │   ├── rate_limiter.py
│   │   └── reliability.py
│   │
│   ├── providers/
│   │   └── groq.py
│   │
│   ├── prompts/
│   │   ├── resume.py
│   │   ├── job_description.py
│   │   └── job_match.py
│   │
│   ├── schemas/
│   │   ├── resume.py
│   │   ├── job_description.py
│   │   └── job_match.py
│   │
│   ├── chains/
│   │   ├── resume_analysis.py
│   │   ├── job_description_analysis.py
│   │   └── job_match.py
│   │
│   ├── services/
│   │   ├── resume_service.py
│   │   ├── resume_batch_service.py
│   │   ├── job_description_service.py
│   │   └── cli.py
│   │
│   └── workflows/
│       ├── job_match_workflow.py
│       └── resume_batch_workflow.py
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- Groq API key

### 1. Clone the Repository

```bash
git clone git@github.com:SohagAhmd/ai-job-application-assistant.git

cd ai-job-application-assistant
```

### 2. Install Dependencies

```bash
uv sync --dev
```

### 3. Configure Environment Variables

Create your environment file:

```bash
cp .env.example .env
```

Add your Groq API key and model configuration to `.env`, following the variable names in `.env.example`.

### 4. Run Tests

```bash
uv run pytest -v
```

## Development Roadmap

- [x] LLM API integration
- [x] Resume analysis
- [x] Job description analysis
- [x] Structured output with Pydantic
- [x] LCEL-based chain orchestration
- [x] Asynchronous LLM execution
- [x] Concurrency control
- [x] Rate limiting
- [x] Provider-independent error handling
- [x] Retry mechanism
- [x] Timeout protection
- [x] Batch resume analysis
- [x] Batch resume matching
- [x] Partial failure handling
- [x] Unit and integration tests
- [ ] Token usage and cost tracking
- [ ] Observability and tracing
- [ ] PDF resume upload and text extraction
- [ ] Fallback LLM provider
- [ ] FastAPI backend
- [ ] Frontend interface

## Development Status

**In Development**

The core AI processing workflows, reliability mechanisms, batch processing, and automated tests are implemented. Further development will focus on document processing, observability, and application-level integration.

## Author

**MD. Sohag Miah**

Software Engineer | Applied AI Engineering

- GitHub: [SohagAhmd](https://github.com/SohagAhmd)
- Project Repository: [AI Job Application Assistant](https://github.com/SohagAhmd/ai-job-application-assistant)
