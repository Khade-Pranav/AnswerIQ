# AnswerIQ – AI-Powered Descriptive Answer Evaluation System

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![NLP](https://img.shields.io/badge/Domain-NLP-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

## Overview

AnswerIQ is an AI-powered web application that evaluates descriptive answers using Natural Language Processing (NLP), semantic similarity, keyword analysis and weighted rubric-based scoring.

Designed primarily for Computer Networking, the system assesses how well a student's answer covers expected technical concepts rather than relying solely on exact text matching. It retrieves relevant reference material from local datasets, evaluates conceptual coverage, assigns marks and provides structured feedback to help students improve their answers.

## Problem Statement

Manual evaluation of descriptive answers can be time-consuming and subjective. Traditional keyword-based assessment also struggles to recognize answers that express correct concepts using different wording.

AnswerIQ addresses these challenges by combining contextual text representations, information retrieval and concept-level assessment to provide transparent, evidence-based evaluation and actionable feedback.

## Key Features

- **Descriptive answer evaluation:** Accepts a question, student answer and maximum marks.
- **Intelligent question retrieval:** Identifies relevant reference material using TF-IDF and cosine similarity.
- **Semantic similarity analysis:** Uses pretrained Sentence Transformers to assess meaning beyond exact word matches.
- **Keyword matching:** Identifies covered and missing technical terminology.
- **Rubric-based scoring:** Assigns full, partial, minimal or no credit to individual concepts.
- **Structured feedback:** Highlights strengths, missing concepts, potential errors and improvement recommendations.
- **Reference answers:** Provides dataset-grounded reference material and improved answer suggestions.
- **Evidence traceability:** Displays retrieved sources and distinguishes sufficient, limited and insufficient evidence.
- **Evaluation history:** Stores previous evaluations locally for later review.
- **Web interface:** Provides an interactive submission form and detailed results dashboard.

## System Architecture

```mermaid
flowchart TD
    A[Question + Student Answer + Maximum Marks] --> B[Input Validation]
    D[(Local Parquet Datasets)] --> C[TF-IDF Question Retrieval]
    B --> C
    C --> E{Sufficient Dataset Evidence?}
    E -->|Insufficient| F[Inconclusive Evaluation]
    E -->|Sufficient or Limited| G[Reference Answer and Concept Rubric]
    G --> H[Semantic Similarity Analysis]
    G --> I[Keyword Matching]
    H --> J[Weighted Rubric Scoring]
    I --> J
    J --> K[Feedback Generation]
    K --> L[Evaluation Results]
    F --> L
    L --> M[(Evaluation History)]
```

## NLP and AI Methodology

### 1. TF-IDF and Question Retrieval

Term Frequency–Inverse Document Frequency (TF-IDF) converts dataset text and input questions into numerical feature vectors. The retrieval module uses unigrams and bigrams, English stop-word removal and cosine similarity to rank relevant dataset records.

### 2. Sentence Embeddings and Semantic Similarity

The semantic matching module uses the pretrained `sentence-transformers/all-MiniLM-L6-v2` model to generate dense text embeddings. Expected concepts are compared with both the complete student answer and individual sentences using cosine similarity.

If the embedding model is unavailable, the system falls back to character-level TF-IDF similarity.

### 3. Keyword Matching

The system checks expected technical keywords against the submitted answer to identify covered and missing terminology. Keyword evidence complements semantic similarity during scoring.

### 4. Weighted Rubric-Based Scoring

Each expected concept is assigned a normalized marks weight. When expected keywords are available, the default combined score is calculated as:

```text
Combined Score = (0.65 × Semantic Score) + (0.35 × Keyword Score)
```

When no keywords are specified, semantic similarity alone is used.

| Combined score | Credit category | Marks allocation |
| --- | --- | --- |
| ≥ 0.68 | Full Credit | 100% of concept marks |
| 0.42 to < 0.68 | Partial Credit | Proportional allocation |
| 0.25 to < 0.42 | Minimal Credit | 25% of concept marks |
| < 0.25 | Not Addressed | No marks |

The final score is obtained by summing the marks awarded to individual concepts. These thresholds are configurable in the scoring module.

### 5. Feedback Generation

The evaluation pipeline produces a detailed report containing awarded marks, percentage score, concept-level assessment, matched and missing keywords, strengths, potential errors, recommendations and reference material.

When dataset evidence is insufficient, the evaluation is marked as inconclusive rather than presenting an unsupported grade.

## Technology Stack

| Component | Technologies |
| --- | --- |
| Programming language | Python |
| Backend | Flask |
| NLP and information retrieval | scikit-learn, TF-IDF, cosine similarity |
| Semantic representations | Sentence Transformers, all-MiniLM-L6-v2 |
| Deep learning framework | PyTorch |
| Data processing | Pandas, PyArrow, NumPy |
| Data storage | Apache Parquet, JSON |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Testing | pytest |

## Project Structure

```text
AnswerIQ/
├── data/                       # Reference datasets and local history
├── docs/                       # Benchmark test cases
├── scripts/                    # Dataset preparation scripts
├── src/
│   ├── ai_reference_generator.py
│   ├── dataset_loader.py
│   ├── evaluator.py
│   ├── feedback_generator.py
│   ├── history_manager.py
│   ├── keyword_matcher.py
│   ├── question_retriever.py
│   ├── rubric_scorer.py
│   └── semantic_matcher.py
├── static/
│   ├── css/
│   └── js/
├── templates/                  # Web interface templates
├── tests/                      # Evaluation and retrieval tests
├── .env.example                # Configuration template
├── .gitignore
├── main.py                     # Flask application entry point
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later recommended
- Git
- Internet access for dependency installation and initial pretrained model download

### 1. Clone the repository

Copy the repository URL from GitHub's **Code** menu, then run:

```bash
git clone <repository-url>
cd AnswerIQ
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the application

The application supports direct dataset-based evaluation without external service credentials. Ensure the required Parquet datasets are present in the `data/` directory.

For custom local settings, create a `.env` file in the project root:

```dotenv
FLASK_HOST=127.0.0.1
FLASK_PORT=5000
SECRET_KEY=replace_with_a_random_secret
RETRIEVAL_MIN_SIMILARITY=0.25
MAX_RETRIEVAL_RESULTS=4
SEMANTIC_SIMILARITY_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

Keep `.env` and personal evaluation history out of version control.

### 5. Run the application

```bash
python main.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. The first evaluation may take longer while the dataset index and pretrained model are initialized.

## How to Use

1. Enter a Computer Networking question.
2. Enter the student's descriptive answer.
3. Specify the maximum marks.
4. Submit the answer for evaluation.
5. Review the awarded marks, concept-level analysis and improvement suggestions.
6. Access previous evaluations through the history section.

## Testing

Run the included test suite from the project root:

```bash
python -m pytest tests/ -v
```

The repository includes tests for dataset loading, question retrieval, scoring and end-to-end evaluation, along with benchmark cases in `docs/benchmark_test_cases.md`.

## Limitations

- Evaluation quality depends on the relevance and coverage of the reference datasets.
- Semantic similarity does not independently guarantee factual correctness.
- The current implementation is primarily focused on Computer Networking.
- Generated marks are estimated assessments and should not replace instructor judgment in high-stakes examinations.

## Future Scope

- Extend evaluation to additional academic subjects.
- Support handwritten answers through OCR.
- Introduce instructor-defined rubrics and customizable scoring weights through the interface.
- Add student performance analytics and personalized learning recommendations.
- Improve scoring calibration using human-graded answer datasets.
- Support multilingual answer evaluation.

---

## Application Configuration

AnswerIQ uses a centralized configuration module (`src/config.py`) to manage environment variables, default settings, and configuration validation.

### Environment Setup

Copy the provided `.env.example` file to `.env`:

```powershell
Copy-Item .env.example .env
```

Configure the required settings in the local `.env` file before running the application.

### Configuration Options

| Variable | Default | Description |
|---|---|---|
| `FLASK_HOST` | 127.0.0.1 | Application server host |
| `FLASK_PORT` | 5000 | Application server port |
| `SECRET_KEY` | Development fallback | Flask session security key |
| `GEMINI_API_KEY` | Not configured | Optional AI reference generation credentials |
| `GEMINI_MODEL` | gemini-2.5-flash | AI reference generation model |
| `RETRIEVAL_MIN_SIMILARITY` | 0.25 | Minimum dataset relevance threshold |
| `MAX_RETRIEVAL_RESULTS` | 4 | Maximum retrieved dataset records |
| `SEMANTIC_SIMILARITY_MODEL` | all-MiniLM-L6-v2 | Sentence embedding model |
| `LOG_LEVEL` | INFO | Application logging verbosity |

Numeric configuration values are validated before use. Invalid values raise descriptive configuration errors.

The application supports dataset-based fallback when AI reference generation is unavailable.

### Security

- Never commit the `.env` file or API credentials.
- Keep private datasets and evaluation history outside version control.
- Configure a strong, unique secret key before production deployment.
- Use `.env.example` as a public configuration template.

### Configuration Testing

Run the configuration-specific test suite:

```bash
python -m pytest tests/test_config.py -v
```

Run the complete regression test suite:

```bash
python -m pytest -q
```
AnswerIQ combines information retrieval, semantic text analysis and explainable concept-level scoring to support more informative descriptive answer assessment.


## Application Health and Readiness Monitoring

AnswerIQ provides lightweight HTTP monitoring endpoints to support application diagnostics, containerization, and cloud deployment.

### Monitoring Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/health` | GET | Application liveness check |
| `/ready` | GET | Evaluation engine readiness check |

### Liveness Check

The `/health` endpoint confirms that the application server is running. It does not require dataset loading or external AI service availability.

Example response:

```json
{
    "status": "healthy",
    "service": "AnswerIQ"
}
```

### Readiness Check

The `/ready` endpoint checks whether the evaluation engine has loaded dataset records and initialized its retrieval and semantic matching components.

Example response:

```json
{
    "status": "ready",
    "service": "AnswerIQ",
    "checks": {
        "dataset": true,
        "retriever": true,
        "semantic_matcher": true
    }
}
```

### HTTP Status Codes

- `200 OK`: Application is healthy or ready.
- `503 Service Unavailable`: Evaluation engine is not ready.

Readiness checks do not make external AI API requests. Dataset-based fallback remains supported.

Monitoring responses do not expose API credentials, private dataset contents, or internal exception details.

### Local Monitoring

```bash
curl http://127.0.0.1:5000/health
curl http://127.0.0.1:5000/ready
```

### Automated Testing

```bash
python -m pytest tests/test_health.py -v
```

These endpoints provide a foundation for future Docker health checks, cloud monitoring, and deployment readiness probes.
