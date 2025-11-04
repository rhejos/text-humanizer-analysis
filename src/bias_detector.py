"""
Bias Detection Module

Detects various types of bias in text including gender, racial, age, political,
ability, and socioeconomic bias. Provides inclusivity scores and recommendations.
"""

import re
from typing import Dict, List, Tuple, Any


class BiasDetector:
    """Detects and analyzes various types of bias in text."""

    def __init__(self):
        """Initialize bias detection dictionaries."""
        self.bias_patterns = self._initialize_bias_patterns()
        self.inclusive_alternatives = self._initialize_alternatives()

    def _initialize_bias_patterns(self) -> Dict[str, List[Tuple[str, str]]]:
        """Initialize patterns for different types of bias."""
        return {
            'gender': [
                (r'\b(mankind|manpower|man-made)\b', 'gender-exclusive term'),
                (r'\b(policeman|fireman|mailman|chairman)\b', 'gendered job title'),
                (r'\b(he|him|his)\b(?=.*\b(doctor|engineer|CEO|manager|developer)\b)', 'gendered pronoun assumption'),
                (r'\b(she|her)\b(?=.*\b(nurse|secretary|receptionist|assistant)\b)', 'gendered pronoun assumption'),
                (r'\b(guys|bros|dudes)\b', 'informal gendered term'),
                (r'\b(girls|gals)\b(?=.*\b(women|professionals|team)\b)', 'infantilizing term'),
                (r'\b(housewife|career woman)\b', 'stereotypical gender role'),
                (r'\b(female doctor|male nurse)\b', 'unnecessary gender specification'),
                (r'\b(the wife|the husband)\b', 'possessive gender reference'),
            ],
            'racial': [
                (r'\b(blacklist|whitelist|master|slave)\b', 'racially insensitive tech term'),
                (r'\b(grandfathered|grandfather clause)\b', 'term with racist origins'),
                (r'\b(spirit animal|tribe|pow-wow)\b', 'cultural appropriation'),
                (r'\b(ethnic food|exotic)\b', 'othering language'),
                (r'\b(articulate|well-spoken)\b(?=.*\b(Black|African|minority)\b)', 'racially coded language'),
                (r'\b(ghetto|hood|urban)\b(?=.*\b(music|culture|style)\b)', 'stereotypical racial reference'),
                (r'\b(Oriental|colored)\b', 'outdated racial term'),
                (r'\b(inner-city|low-income)\b(?=.*\b(crime|violence|dangerous)\b)', 'racially coded association'),
            ],
            'age': [
                (r'\b(young and energetic|young professional)\b', 'age preference'),
                (r'\b(digital native|millennial|boomer)\b', 'age-based stereotype'),
                (r'\b(overqualified|too experienced)\b', 'age discrimination'),
                (r'\b(recent graduate|new grad)\b', 'age requirement'),
                (r'\b(elderly|senior citizen|old person)\b', 'ageist language'),
                (r'\b(youthful|mature)\b(?=.*\b(team|culture|environment)\b)', 'age-coded requirement'),
                (r'\b(retirement age|nearing retirement)\b', 'age assumption'),
            ],
            'political': [
                (r'\b(socialist|communist|fascist)\b(?!.*\b(party|government|regime)\b)', 'political slur'),
                (r'\b(leftist|right-wing|liberal|conservative)\b(?=.*\b(agenda|bias|propaganda)\b)', 'political bias'),
                (r'\b(fake news|mainstream media)\b', 'politically charged term'),
                (r'\b(radical|extremist)\b(?!.*\b(actual|terrorism|violence)\b)', 'political labeling'),
                (r'\b(woke|politically correct)\b', 'dismissive political term'),
            ],
            'ability': [
                (r'\b(crazy|insane|psycho|lunatic|mental)\b', 'ableist mental health term'),
                (r'\b(lame|dumb|stupid|idiotic|moronic)\b', 'ableist intelligence term'),
                (r'\b(blind to|deaf to|crippled by)\b', 'ableist metaphor'),
                (r'\b(handicapped|invalid|wheelchair-bound)\b', 'outdated disability term'),
                (r'\b(suffers from|victim of|afflicted with)\b(?=.*\b(disability|condition|disorder)\b)', 'deficit-focused language'),
                (r'\b(normal people|healthy individuals)\b', 'ableist comparison'),
                (r'\b(special needs|differently-abled)\b', 'euphemistic disability term'),
                (r'\b(OCD|ADD|ADHD)\b(?!.*\b(diagnosis|diagnosed|disorder)\b)', 'casual use of medical term'),
            ],
            'socioeconomic': [
                (r'\b(low-class|trashy|ghetto)\b', 'classist language'),
                (r'\b(poor people|the poor)\b', 'deficit-focused economic term'),
                (r'\b(welfare queen|on the dole)\b', 'classist stereotype'),
                (r'\b(blue collar|white collar)\b(?=.*\b(worker|job|position)\b)', 'class-based job categorization'),
                (r'\b(uneducated|unsophisticated)\b', 'classist assumption'),
                (r'\b(entitled|privilege)\b(?!.*\b(access|rights|legal)\b)', 'loaded economic term'),
                (r'\b(trailer trash|redneck)\b', 'classist slur'),
            ]
        }

    def _initialize_alternatives(self) -> Dict[str, str]:
        """Initialize inclusive alternatives for biased terms."""
        return {
            # Gender
            'mankind': 'humanity/humankind',
            'manpower': 'workforce/staff',
            'man-made': 'artificial/synthetic',
            'policeman': 'police officer',
            'fireman': 'firefighter',
            'mailman': 'mail carrier',
            'chairman': 'chairperson/chair',
            'guys': 'folks/everyone/team',
            'housewife': 'homemaker',

            # Racial
            'blacklist': 'blocklist/denylist',
            'whitelist': 'allowlist/safelist',
            'master': 'primary/main',
            'slave': 'secondary/replica',
            'grandfathered': 'legacy status',
            'spirit animal': 'personal icon/favorite',
            'tribe': 'team/group',
            'pow-wow': 'meeting/discussion',
            'ethnic food': 'cuisine from [specific culture]',
            'exotic': 'international/unique',

            # Age
            'young and energetic': 'motivated/driven',
            'overqualified': 'highly experienced',
            'recent graduate': 'new professional',
            'elderly': 'older adult',
            'senior citizen': 'older adult',

            # Ability
            'crazy': 'surprising/unexpected',
            'insane': 'remarkable/extraordinary',
            'lame': 'ineffective/disappointing',
            'dumb': 'ineffective/unwise',
            'blind to': 'unaware of/overlooking',
            'deaf to': 'ignoring/dismissing',
            'crippled by': 'limited by/hindered by',
            'handicapped': 'person with disability',
            'wheelchair-bound': 'wheelchair user',
            'suffers from': 'has/lives with',
            'normal people': 'typical/most people',

            # Socioeconomic
            'low-class': 'economically disadvantaged',
            'poor people': 'people with low income',
            'blue collar': 'service/trade worker',
            'white collar': 'office worker',
        }

    def analyze(self, text: str) -> Dict[str, Any]:
        """
        Analyze text for various types of bias.

        Args:
            text: The text to analyze

        Returns:
            Dictionary containing bias analysis results
        """
        text_lower = text.lower()

        results = {
            'overall_bias_score': 0,
            'inclusivity_score': 0,
            'bias_types': {},
            'total_issues': 0,
            'biased_terms': [],
            'recommendations': [],
            'complexity_issues': []
        }

        total_bias_points = 0
        max_possible_bias = 100

        # Analyze each bias type
        for bias_type, patterns in self.bias_patterns.items():
            type_results = self._analyze_bias_type(text, text_lower, bias_type, patterns)
            results['bias_types'][bias_type] = type_results
            total_bias_points += type_results['score']
            results['total_issues'] += type_results['count']
            results['biased_terms'].extend(type_results['examples'])

        # Calculate overall scores
        results['overall_bias_score'] = min(100, int(total_bias_points))
        results['inclusivity_score'] = max(0, 100 - results['overall_bias_score'])

        # Generate recommendations
        results['recommendations'] = self._generate_recommendations(results)

        # Check complexity and accessibility
        results['complexity_issues'] = self._check_complexity(text)

        # Add severity level
        results['severity'] = self._get_severity_level(results['overall_bias_score'])

        return results

    def _analyze_bias_type(self, text: str, text_lower: str,
                          bias_type: str, patterns: List[Tuple[str, str]]) -> Dict:
        """Analyze text for a specific type of bias."""
        matches = []
        bias_score = 0

        for pattern, description in patterns:
            found = list(re.finditer(pattern, text_lower, re.IGNORECASE))
            for match in found:
                matched_text = text[match.start():match.end()]
                matches.append({
                    'term': matched_text,
                    'description': description,
                    'position': match.start(),
                    'alternative': self.inclusive_alternatives.get(matched_text.lower(), 'consider rephrasing')
                })

                # Weight bias score based on severity
                if bias_type in ['racial', 'ability']:
                    bias_score += 20
                elif bias_type in ['gender', 'age']:
                    bias_score += 15
                else:
                    bias_score += 10

        return {
            'count': len(matches),
            'score': min(100, bias_score),
            'examples': matches,
            'severity': 'high' if bias_score >= 40 else 'medium' if bias_score >= 20 else 'low'
        }

    def _generate_recommendations(self, results: Dict) -> List[str]:
        """Generate actionable recommendations based on bias analysis."""
        recommendations = []

        # Overall recommendations
        if results['overall_bias_score'] > 50:
            recommendations.append(
                "⚠️ High bias detected. Consider rewriting the text with inclusive language."
            )
        elif results['overall_bias_score'] > 25:
            recommendations.append(
                "⚡ Moderate bias detected. Review and replace identified terms."
            )
        else:
            recommendations.append(
                "✓ Good job! Bias level is low. Minor improvements suggested below."
            )

        # Specific recommendations by bias type
        for bias_type, data in results['bias_types'].items():
            if data['count'] > 0:
                recommendations.append(
                    f"\n{bias_type.upper()} BIAS ({data['count']} instances):"
                )

                # Add specific examples and alternatives
                for example in data['examples'][:3]:  # Show up to 3 examples
                    recommendations.append(
                        f"  • Replace '{example['term']}' with '{example['alternative']}'"
                    )

                if data['count'] > 3:
                    recommendations.append(f"  • ... and {data['count'] - 3} more instances")

        # Language complexity recommendations
        if results['complexity_issues']:
            recommendations.append("\nACCESSIBILITY:")
            recommendations.extend([f"  • {issue}" for issue in results['complexity_issues']])

        return recommendations

    def _check_complexity(self, text: str) -> List[str]:
        """Check for language complexity and accessibility issues."""
        issues = []

        # Check for overly complex words
        complex_words = [
            'utilize', 'facilitate', 'endeavor', 'ascertain', 'aforementioned',
            'hereinafter', 'aforementioned', 'notwithstanding', 'pursuant'
        ]

        found_complex = [word for word in complex_words if word in text.lower()]
        if found_complex:
            issues.append(
                f"Consider simplifying: {', '.join(found_complex[:3])}"
            )

        # Check for jargon density
        sentences = text.split('.')
        if sentences:
            avg_words = sum(len(s.split()) for s in sentences) / len(sentences)
            if avg_words > 25:
                issues.append(
                    "Average sentence length is long. Consider breaking into shorter sentences."
                )

        # Check for passive voice (basic check)
        passive_indicators = ['was', 'were', 'been', 'being']
        passive_count = sum(text.lower().count(f' {word} ') for word in passive_indicators)
        if passive_count > len(text.split()) * 0.1:
            issues.append(
                "High passive voice usage detected. Consider using active voice."
            )

        return issues

    def _get_severity_level(self, score: int) -> str:
        """Get severity level based on bias score."""
        if score >= 50:
            return 'critical'
        elif score >= 30:
            return 'high'
        elif score >= 15:
            return 'medium'
        else:
            return 'low'

    def get_bias_summary(self, results: Dict) -> str:
        """Generate a human-readable summary of bias analysis."""
        summary = f"""
BIAS DETECTION SUMMARY
{'=' * 60}

Overall Bias Score: {results['overall_bias_score']}/100 ({results['severity'].upper()})
Inclusivity Score: {results['inclusivity_score']}/100

Total Issues Found: {results['total_issues']}

Breakdown by Type:
"""
        for bias_type, data in results['bias_types'].items():
            indicator = '✗' if data['count'] > 0 else '✓'
            summary += f"  {indicator} {bias_type.capitalize()}: {data['count']} issues (score: {data['score']}/100)\n"

        return summary
