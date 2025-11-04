# Usage Guide

## Complete Usage Examples

### 1. Quick Analysis Mode

```bash
python main.py --mode quick --file resume.txt
```

This mode provides instant comprehensive analysis with no user input required.

### 2. Guided Optimization Mode

```bash
python main.py --mode guided --file resume.txt
```

Interactive step-by-step optimization with format selection, job targeting, and seniority level adjustment.

### 3. Expert Command-Line Mode

```bash
python main.py --mode expert --file resume.txt --output report.md --format markdown
```

## Python API Examples

### Basic Analysis

```python
from src import BiasDetector, AIHumanizer, TextAnalyzer

text = "Your text here"

# Detect bias
detector = BiasDetector()
bias_results = detector.analyze(text)
print(f"Bias Score: {bias_results['overall_bias_score']}/100")

# Humanize AI text
humanizer = AIHumanizer()
humanized = humanizer.humanize(text, aggressiveness='medium')
print(f"AI Probability reduced from {humanized['ai_probability_before']} to {humanized['ai_probability_after']}")

# Analyze quality
analyzer = TextAnalyzer()
quality = analyzer.analyze(text)
print(f"Quality Score: {quality['quality']['overall_score']}/100")
```

### Job-Specific Resume Optimization

```python
from src import JobOptimizer, FormatComparator, SeniorityAdjuster

resume_text = open('resume.txt').read()

# Compare formats
comparator = FormatComparator()
formats = comparator.compare_all_formats(resume_text)
print(f"Best format: {formats['best_match']['format_name']}")

# Optimize for job
optimizer = JobOptimizer()
job_match = optimizer.analyze_for_job(resume_text, 'Software Engineer')
print(f"Job match: {job_match['overall_match']}/100")
print(f"Missing keywords: {job_match['missing_keywords']}")

# Check seniority fit
adjuster = SeniorityAdjuster()
seniority = adjuster.analyze_seniority_fit(resume_text, 'mid')
print(f"Seniority fit: {seniority['overall_fit_score']}/100")
```

### Generate Clarification Questions

```python
from src import ClarificationEngine

engine = ClarificationEngine()
questions = engine.generate_questions(resume_text, document_type='resume')

print(f"Completeness Score: {questions['completeness_score']}/100")
print("\nQuestions:")
for i, q in enumerate(questions['questions'][:5], 1):
    print(f"{i}. {q['question']}")
```

## Command-Line Options

```
usage: main.py [-h] [--mode {quick,guided,expert}] [--file FILE] [--text TEXT]
               [--output OUTPUT] [--format {text,markdown,html}]

optional arguments:
  -h, --help            show this help message and exit
  --mode {quick,guided,expert}
                        Operating mode (default: quick)
  --file FILE           Input file path
  --text TEXT           Input text directly
  --output OUTPUT       Output file path
  --format {text,markdown,html}
                        Output format (default: text)
```

## Tips and Best Practices

1. **For Resumes:** Always use guided mode to select specific job and seniority level
2. **For AI Content:** Use heavy aggressiveness when humanizing very formal AI text
3. **For Bias Checking:** Review all recommendations, even with low bias scores
4. **For Best Results:** Answer clarification questions to improve completeness
5. **For Job Applications:** Run ATS optimization to ensure keyword coverage

## Troubleshooting

**Q: The tool says my resume doesn't match any format well**
A: Your document may be mixed format. Try using guided mode to select your target format.

**Q: How do I improve my ATS score?**
A: Add the missing keywords identified in the job optimization results.

**Q: The completeness score is low**
A: Answer the clarification questions to add missing details.

**Q: My seniority fit score is low**
A: Review the recommendations and adjust language/content for your target level.
