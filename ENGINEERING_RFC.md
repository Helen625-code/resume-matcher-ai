# Engineering RFC: Smart Resume-to-Job Matching Assistant

**Project:** Resume Matcher AI  
**Milestone:** Week 1 – Task 2  
**Status:** Proposed Architecture  
**Target Scale:** 50,000 candidates and 5,000 active jobs

## 1. Two-Stage Architecture Flow

The system will use a two-stage architecture to provide fast candidate retrieval and explainable matching results.

**Stage 1: Fast Candidate Retrieval (Target: <25ms)**

- Build a skill inverted index mapping canonical skills to candidate IDs.
- Normalize resume skills using a canonical skill taxonomy.
- Retrieve candidates based on mandatory and preferred job skills.
- Optionally use vector search to find semantically similar candidates.
- Return the top 100 relevant candidates for detailed ranking.

**Stage 2: Explainable Re-ranking (Target: <125ms)**

Each retrieved candidate will receive a score between 0 and 100 based on:

- Required skill coverage: 60%
- Preferred skill coverage: 25%
- Relevant experience: 15%

The system will also identify matched skills, missing mandatory skills, and individual score contributions.

These weights are initial design choices and will be evaluated during testing.

## 2. Canonical Skill Taxonomy Design

A canonical skill taxonomy will normalize different names and spellings of the same technology.

| Skill Aliases | Canonical Skill |
|---|---|
| Vue3, Vue.js | vue |
| sklearn, scikit-learn | scikit-learn |
| Postgres, PostgreSQL | postgresql |
| JS, JavaScript | javascript |
| Py, Python | python |
| NodeJS, Node.js | node.js |
| React.js, ReactJS | react |
| ML, Machine Learning | machine-learning |
| TF, TensorFlow | tensorflow |
| K8s, Kubernetes | kubernetes |

**Mandatory vs. Nice-to-have Skills**

- Mandatory skills are essential job requirements. Missing mandatory skills will be clearly reported.
- Nice-to-have skills improve a candidate's ranking but are not compulsory.
- The taxonomy will store canonical names, aliases, and skill categories.
- Unknown skills will be flagged for review instead of being incorrectly mapped.

## 3. Explainable API JSON Contract

The Week 3 FastAPI endpoint will return a structured JSON response.

**Example Response:**

```json
{
  "candidate_id": "C001",
  "job_id": "J001",
  "score": 82,
  "matched_required": [
    "python",
    "machine-learning",
    "scikit-learn"
  ],
  "missing_required": [
    "tensorflow"
  ],
  "matched_preferred": [
    "sql",
    "pandas"
  ],
  "score_breakdown": {
    "required_skills": 48,
    "preferred_skills": 22,
    "experience": 12,
    "total": 82
  },
  "model_version": "1.0.0",
  "upskilling_tip": "Learn TensorFlow to improve your match for this role."
}
```

The score breakdown will explain how the final score was calculated. The model version will support reproducibility and future updates.

## 4. Anti-Leakage Split, Fairness & Fallback Policy

**Chronological Data Splitting**

Historical applications will be split by application date:

- Training: January–April
- Validation: May
- Testing: June

Chronological splitting prevents future information from leaking into training data and better simulates real-world job matching.

**Fairness Policy**

The scoring model will exclude sensitive or potentially discriminatory proxy features, including:

- Gender
- Age
- City-based stereotypes
- University name

Matching will focus on relevant skills, job requirements, and professional experience rather than personal background.

**Embedding Failure Fallback**

If an embedding model fails to load or becomes unavailable:

1. The system will log the failure.
2. It will switch to the skill-based inverted index.
3. It will continue matching using normalized skills and keyword overlap.
4. The API will return results using the same explainable response structure.

This ensures that the application remains functional without depending entirely on an embedding model.

## Conclusion

This architecture prioritizes scalability, reproducibility, fairness, and explainability. It provides a foundation for building a reliable resume-to-job matching system without requiring paid AI APIs.