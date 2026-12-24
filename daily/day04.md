# Day 04 – Building Chains and Workflows

## Today's Learning

Today, I learned how to build sequential workflows using LangChain.

### 1. Explain Chain

Created `explain_chain` to explain a given topic at different levels:

- School
- College
- Professional

### 2. Study Chain

Created `study_chain`, a two-step workflow:

1. Explains the given topic.
2. Converts the explanation into three revision points.

### 3. Batch Execution

Tested the workflow using `.batch()` on three topics:

- SQL Joins
- Database Normalization
- P-value

All three topics successfully generated explanations and revision points.

### 4. Workflow vs Agent

- **Workflow:** Follows a predefined sequence of steps written in code to complete a task.
- **Agent:** Uses the model to dynamically decide which step or tool to use next and when to stop.

**Key Difference:** A workflow follows fixed steps, whereas an agent makes decisions dynamically.

### Key Takeaway

Learned how to connect multiple chains using LangChain Expression Language (LCEL) to build structured learning workflows.