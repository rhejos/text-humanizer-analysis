# Text Analysis and AI Humanization Tool

A comprehensive Python tool for analyzing text, detecting bias, humanizing AI-generated content, and optimizing resumes and cover letters for specific jobs and seniority levels.

## Features

### Core Features

#### 1. **Bias Detection System**
- Detects 6 types of bias: gender, racial, age, political, ability, and socioeconomic
- Provides bias scores (0-100, lower is better) and inclusivity scores
- Identifies specific biased terms with suggested alternatives
- Generates actionable recommendations for improvement
- Checks language complexity and accessibility

#### 2. **AI Text Humanization**
- Removes AI-typical phrases and symbols
- Adds natural contractions
- Replaces overly formal words
- Calculates AI probability score (0-100)

#### 3. **Text Analysis & Quality Assessment**
- Comprehensive text metrics
- Flesch Reading Ease and Kincaid Grade Level
- Quality scoring against standards

#### 4. **Universal Format Comparison** (NEW)
- Compares against all format standards simultaneously
- 9+ formats supported (Resume, Cover Letter, Essay, etc.)

#### 5. **Job-Specific Optimization** (NEW)
- 40+ jobs across 15+ industries
- ATS optimization
- Keyword matching

#### 6. **Seniority Level Customization** (NEW)
- 6 levels from Entry to Executive
- Automatic tone and content adjustment

#### 7. **Intelligent Clarification Questions** (NEW)
- Automatic gap detection
- Priority-based questions

## Quick Start

```bash
# Clone and run
git clone https://github.com/yourusername/text-humanizer-analysis.git
cd text-humanizer-analysis
python main.py --file examples/sample_resume.txt
```

## Requirements

- Python 3.7+
- No external dependencies (standard library only!)

## Usage

See full documentation in the README file.

