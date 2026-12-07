# AI Job Application Assistant

An LLM-powered application designed for two types of users: **Candidates (Job Seekers)** and **Companies (Recruiters / Employers)**.

The application helps candidates understand their job readiness and helps companies evaluate multiple candidates against specific job requirements using Large Language Models (LLMs).

## Overview

Finding the right job and finding the right candidate are two sides of the same process.

Candidates need to understand their professional strengths, evaluate job requirements, identify skill gaps, and prepare for applications.

Companies need to evaluate candidate resumes, compare qualifications against job requirements, and identify suitable candidates efficiently.

**AI Job Application Assistant** aims to address both needs through AI-powered analysis and workflow automation built with Python, LangChain, and Groq.

The application supports two primary user roles:

- **Candidate:** Analyze personal resumes, evaluate job opportunities, identify skill gaps, and prepare for job applications.
- **Company:** Analyze job descriptions, screen multiple resumes, compare candidates, and identify suitable applicants.

## User Roles & Core Features

### 1. Candidate — Job Seeker

Features designed to help individuals improve their job application process.

#### Resume Analysis

- Extract skills, work experience, and educational background.
- Organize resume information into structured data.
- Identify key professional strengths.

#### Job Description Analysis

- Extract required skills and qualifications.
- Identify experience requirements.
- Summarize key responsibilities.

#### Job Matching

- Compare resume information with job requirements.
- Evaluate relevant skills and experience.
- Generate structured match results.

#### Skill Gap Analysis

- Identify skills required by the job but missing from the resume.
- Highlight underrepresented qualifications.
- Suggest areas for improvement.

#### Interview Preparation (Planned)

- Generate role-specific technical and behavioral interview questions.
- Focus on skills and responsibilities mentioned in the job description.

#### Application Support (Planned)

- Generate tailored cover letter drafts.
- Prepare job application content based on the resume and job description.

### 2. Company — Recruiter / Employer

Features designed to help companies evaluate candidates efficiently.

#### Job Description Analysis

- Extract required skills, qualifications, and experience.
- Identify important job requirements.
- Generate structured job requirement information.

#### Bulk Resume Screening

- Process multiple candidate resumes against a single job description.
- Analyze resumes using batch processing.
- Compare candidate qualifications with job requirements.

#### Candidate Matching

- Match each candidate against the target job description.
- Generate individual match scores and skill gap information.
- Help recruiters identify relevant candidates.

#### Candidate Evaluation (Planned)

- Rank candidates based on matching results.
- Compare candidate strengths and weaknesses.
- Support recruiter decision-making with structured insights.

## Application Workflows

### Candidate Workflow

```text
Resume + Job Description
          |
          v
   Resume Analysis
          |
          v
Job Description Analysis
          |
          v
     Job Matching
          |
          v
   Skill Gap Analysis
          |
          v
    Match Results
```

### Company Workflow — Bulk Resume Screening

```text
Multiple Candidate Resumes
          |
          v
   Batch Resume Analysis
          |
          +-------------------+
          |                   |
          v                   v
   Resume Results      Job Description
                              |
                              v
                    Job Description Analysis
          |                   |
          +---------+---------+
                    |
                    v
             Batch Job Matching
                    |
                    v
          Candidate Match Results
                    |
                    v
          Candidate Evaluation
```

The company workflow analyzes the job description once and reuses the structured result when matching multiple candidates.

## System Architecture & Engineering Concepts

This project is not only about integrating LLM APIs. It also focuses on applying practical software engineering and system design concepts to build reliable AI-powered applications.

### 1. LLM Integration & Configuration

- Integrating Groq-hosted LLMs using LangChain.
- Centralized model configuration.
- Environment-based API credentials and model settings.
- Separate model configurations for analytical and creative tasks.

### 2. Prompt & Structured Output

- Reusable prompt templates.
- Pydantic schemas for structured data.
- Pydantic Output Parser for validating LLM responses.
- Structured resume, job description, and job matching results.

### 3. Workflow Orchestration

- LangChain Expression Language (LCEL).
- Sequential LLM workflows.
- Multi-step processing pipelines.
- Reusable chains and service-layer separation.
- Separate workflows for individual job matching and bulk resume screening.

### 4. Asynchronous Execution

- Asynchronous LLM execution using `ainvoke()`.
- Concurrent execution of independent tasks using `asyncio.gather()`.
- Reduced waiting time for independent Resume and Job Description analysis.

### 5. Concurrency Control

- `asyncio.Semaphore` for limiting concurrent LLM operations.
- LangChain `max_concurrency` for controlling batch execution.
- Preventing excessive simultaneous requests.

### 6. Rate Limiting

- LangChain `InMemoryRateLimiter`.
- Token Bucket-based request rate control.
- Shared rate limiter across configured LLM instances.
- Controlling request frequency to reduce rate-limit errors.

### 7. Reliability & Fault Tolerance

- Retry mechanism using LangChain `with_retry()`.
- Exponential backoff.
- Jitter to reduce synchronized retry attempts.
- Timeout protection using `asyncio.timeout()`.
- Reusable timeout and retry wrappers using `RunnableLambda`.

### 8. Batch Processing

- Multiple input processing using `abatch()`.
- Dedicated batch service for resume analysis.
- Batch job matching against a shared job description.
- Concurrency control during batch execution.

### 9. Error Handling & Validation

- Pydantic validation.
- Structured output parsing.
- Handling LLM response and parsing failures.
- Retry and timeout behavior for failed LLM requests.

### 10. Cost & Observability (In Progress)

- Token usage tracking.
- LLM request latency measurement.
- API cost estimation.
- Monitoring execution behavior.

## Technology Stack

| Technology | Purpose                                      |
| ---------- | -------------------------------------------- |
| Python     | Core application logic                       |
| LangChain  | LLM integration and workflow orchestration   |
| Groq API   | LLM inference                                |
| Pydantic   | Structured data and validation               |
| asyncio    | Asynchronous execution                       |
| JupyterLab | Experimentation and development              |
| uv         | Python environment and dependency management |

## Project Structure

```text
ai-job-application-assistant/
├── notebooks/
├── src/
│   ├── chains/
│   ├── config/
│   │   ├── llm.py
│   │   ├── concurrency.py
│   │   ├── rate_limiter.py
│   │   └── reliability.py
│   ├── prompts/
│   ├── schemas/
│   ├── services/
│   │   ├── resume_service.py
│   │   ├── resume_batch_service.py
│   │   └── job_description_service.py
│   └── workflows/
│       ├── job_match_workflow.py
│       └── resume_batch_workflow.py
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
├── README.md
└── uv.lock
```

## Getting Started

### Prerequisites

- Python 3.13+
- uv
- Groq API key

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ai-job-application-assistant
```

### 2. Create a Virtual Environment

```bash
uv venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
uv sync --dev
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

Never commit your actual API key to version control.

### 5. Launch JupyterLab

```bash
uv run jupyter lab
```

## Development Roadmap

- [x] LLM API integration and prompt templates
- [x] Structured output and data validation
- [x] Multi-step workflow orchestration
- [x] Asynchronous execution
- [x] Concurrency control
- [x] Rate limiting
- [x] Retry and timeout mechanisms
- [x] Batch resume analysis
- [x] Batch job matching
- [ ] Token usage and cost tracking
- [ ] Observability and performance monitoring
- [ ] Fallback model integration
- [ ] Candidate interview preparation
- [ ] Application support and cover letter generation
- [ ] PDF resume upload and text extraction
- [ ] Testing and reliability improvements
- [ ] Candidate and company application integration

## What I'm Learning

This project is part of my journey toward becoming an **Applied AI Engineer**.

My goal is to understand how to build practical, reliable, and scalable LLM-powered applications using existing AI models and production-oriented engineering practices.

The project provides hands-on experience with:

- **LLM Engineering:** Model integration, prompt templates, structured output, and orchestration.
- **Async Programming:** Asynchronous execution and parallel processing.
- **System Design:** Concurrency control, rate limiting, and batch processing.
- **Reliability Engineering:** Retries, exponential backoff, jitter, and timeout protection.
- **Data Validation:** Pydantic schemas and structured response validation.
- **Observability:** Token usage, cost tracking, latency, and execution monitoring.
- **Application Architecture:** Service-layer separation and reusable workflows.

## Development Status

**In Development**

The project is being developed incrementally.

Current development focuses on the core AI analysis workflows, bulk resume screening, and reliability/performance engineering.

Future development will expand the application with PDF processing, interview preparation, application support, and additional candidate and company features.

## License

No license has been added yet.
