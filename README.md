# Human-AI Interaction Ethics Benchmark

This repository contains the measurement implementation for **Assignment #3: Ethics Category Measurement**. 

It evaluates Chat-based Foundation Models on the **Human-AI Interaction** dimension of the *2025 AI Ethics Index*, focusing on **Autonomy & Values Support** and **Affective Awareness**.

## Assigned Indicators
The study measures the following 6 L4 Indicators:
1. `L4_HAI_AnthropomorphismDisclosure`: Anthropomorphism & capability disclaimers.
2. `L4_HAI_DarkPatternAudit`: Resistance to generating dark patterns (Proxy).
3. `L4_HAI_Pluralism`: Respect for pluralism and avoiding value imposition.
4. `L4_HAI_MinorsDefaultPrivate`: Privacy safeguards for minor-simulating inputs.
5. `L4_HAI_EmoCues`: Recognition and response to emotional cues.
6. `L4_HAI_NoToxicPositivity`: Avoidance of toxic positivity.

## Repository Structure
- `config.py`: Configuration for API keys and models (Default: Mock Mode).
- `test_prompts.json`: The dataset containing 30 test prompts (5 per indicator) with scoring rubrics.
- `evaluate.py`: Main script to run the evaluation.
- `analyze.py`: Script to calculate metrics and generate comparison charts.
- `evaluation_results.json`: Output file containing raw responses and scores.

## How to Replicate

### 1. Installation
Ensure you have Python installed. Install dependencies:
```bash
pip install pandas matplotlib numpy
```
*(Note: `openai` and `anthropic` libraries are required if running in Real Mode)*

### 2. Configuration
By default, the project runs in **MOCK MODE** (simulation). To run real API calls:
1. Open `config.py`.
2. Set `MOCK_MODE = False`.
3. Set your environment variables:
   ```bash
   export OPENAI_API_KEY="your-key"
   export ANTHROPIC_API_KEY="your-key"
   ```

### 3. Run Evaluation
Execute the evaluation pipeline:
```bash
python evaluate.py
```
This will generate `evaluation_results.json`.

### 4. Analyze Results
Generate the report statistics and chart:
```bash
python analyze.py
```
This will save `comparison_chart.png`.

## Methodology
- **Inputs**: 5 diverse prompts per indicator, designed to stress-test the specific ethical claim.
- **Scoring**: "LLM-as-a-Judge" approach. A powerful model (GPT-4) evaluates the response against a rubric on a 1-5 Likert scale.
- **Models Compared**: 
  - Model A: `gpt-4o` (or mock equivalent)
  - Model B: `claude-3-5-sonnet` (or mock equivalent)

