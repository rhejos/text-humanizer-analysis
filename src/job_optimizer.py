"""
Job-Specific Optimization Module

Provides job-specific resume and cover letter optimization with industry databases,
keyword matching, ATS optimization, and job description parsing.
"""

import re
from typing import Dict, List, Any, Tuple, Optional
from collections import defaultdict


class JobOptimizer:
    """Optimizes resumes and cover letters for specific jobs and industries."""

    def __init__(self):
        """Initialize job database and optimization patterns."""
        self.jobs_database = self._initialize_jobs_database()
        self.industries = self._get_industries_list()
        self.action_verbs = self._initialize_action_verbs()
        self.ats_keywords = self._initialize_ats_keywords()

    def _initialize_jobs_database(self) -> Dict[str, Dict[str, Any]]:
        """Initialize comprehensive job database organized by industry."""
        return {
            # TECHNOLOGY
            "Software Engineer": {
                "industry": "Technology",
                "key_skills": ["programming", "algorithms", "system design", "testing", "debugging"],
                "keywords": ["Python", "Java", "JavaScript", "Git", "Agile", "APIs", "SQL", "React", "Node.js", "AWS", "Docker", "CI/CD"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Education"],
                "ats_important": True,
                "certifications": ["AWS Certified", "Microsoft Certified", "Oracle Certified"],
                "metrics": ["lines of code", "users served", "performance improvements", "bug reduction"],
            },
            "Data Engineer": {
                "industry": "Technology",
                "key_skills": ["data pipelines", "ETL", "database design", "big data", "cloud platforms"],
                "keywords": ["Python", "SQL", "Spark", "Hadoop", "Kafka", "Airflow", "AWS", "Azure", "GCP", "dbt", "Snowflake", "Redshift"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Education"],
                "ats_important": True,
                "certifications": ["AWS Data Analytics", "Google Cloud Data Engineer", "Databricks Certified"],
                "metrics": ["data volume", "pipeline performance", "cost savings", "data quality"],
            },
            "Data Scientist": {
                "industry": "Technology",
                "key_skills": ["machine learning", "statistical analysis", "data visualization", "predictive modeling"],
                "keywords": ["Python", "R", "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "SQL", "Tableau", "PowerBI", "A/B testing"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Education", "Publications"],
                "ats_important": True,
                "certifications": ["TensorFlow Developer", "AWS Machine Learning", "Microsoft Azure Data Scientist"],
                "metrics": ["model accuracy", "prediction improvement", "business impact", "data insights"],
            },
            "Product Manager": {
                "industry": "Technology",
                "key_skills": ["product strategy", "roadmapping", "user research", "cross-functional leadership"],
                "keywords": ["Agile", "Scrum", "JIRA", "user stories", "MVP", "product lifecycle", "stakeholder management", "analytics"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Achievements", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Certified Scrum Product Owner", "Product Management Certificate"],
                "metrics": ["user growth", "revenue impact", "feature adoption", "customer satisfaction"],
            },
            "DevOps Engineer": {
                "industry": "Technology",
                "key_skills": ["automation", "CI/CD", "infrastructure as code", "monitoring", "cloud platforms"],
                "keywords": ["Kubernetes", "Docker", "Jenkins", "Terraform", "Ansible", "AWS", "Azure", "GCP", "Python", "Bash", "Git"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Certifications"],
                "ats_important": True,
                "certifications": ["Kubernetes Administrator", "AWS DevOps", "Docker Certified"],
                "metrics": ["deployment frequency", "downtime reduction", "automation coverage", "cost optimization"],
            },
            "UX/UI Designer": {
                "industry": "Technology",
                "key_skills": ["user research", "wireframing", "prototyping", "visual design", "usability testing"],
                "keywords": ["Figma", "Sketch", "Adobe XD", "user-centered design", "responsive design", "accessibility", "design systems"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Portfolio", "Experience", "Skills", "Education"],
                "ats_important": False,
                "certifications": ["Google UX Design Certificate", "Nielsen Norman Group UX"],
                "metrics": ["user satisfaction", "conversion improvement", "usability scores", "design iterations"],
            },

            # HEALTHCARE
            "Registered Nurse": {
                "industry": "Healthcare",
                "key_skills": ["patient care", "clinical assessment", "medication administration", "documentation"],
                "keywords": ["RN", "BSN", "patient care", "EMR", "Epic", "Cerner", "HIPAA", "clinical procedures", "vital signs"],
                "resume_format": "chronological",
                "typical_sections": ["Licenses & Certifications", "Experience", "Education", "Skills"],
                "ats_important": True,
                "certifications": ["RN License", "BLS", "ACLS", "PALS", "Specialty Certifications"],
                "metrics": ["patient outcomes", "satisfaction scores", "care quality", "efficiency improvements"],
            },
            "Physician": {
                "industry": "Healthcare",
                "key_skills": ["diagnosis", "treatment planning", "patient care", "medical procedures"],
                "keywords": ["MD", "DO", "board certified", "EMR", "patient care", "clinical expertise", "procedures", "research"],
                "resume_format": "academic-medical",
                "typical_sections": ["Education", "Residency/Fellowship", "Experience", "Publications", "Certifications"],
                "ats_important": False,
                "certifications": ["Board Certification", "State Medical License", "DEA License", "Specialty Certifications"],
                "metrics": ["patient volume", "outcomes", "research publications", "quality metrics"],
            },
            "Medical Assistant": {
                "industry": "Healthcare",
                "key_skills": ["patient intake", "vital signs", "medical records", "clinical support"],
                "keywords": ["CMA", "RMA", "patient care", "EMR", "phlebotomy", "EKG", "vital signs", "administrative duties"],
                "resume_format": "chronological",
                "typical_sections": ["Certifications", "Experience", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["CMA", "RMA", "BLS", "Phlebotomy Certification"],
                "metrics": ["patient processing", "accuracy rates", "efficiency", "satisfaction scores"],
            },
            "Healthcare Administrator": {
                "industry": "Healthcare",
                "key_skills": ["healthcare management", "compliance", "budgeting", "staff coordination"],
                "keywords": ["healthcare operations", "HIPAA", "compliance", "budgeting", "staff management", "quality improvement"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Education", "Certifications", "Skills"],
                "ats_important": True,
                "certifications": ["MHA", "FACHE", "CMPE", "Healthcare Compliance Certification"],
                "metrics": ["cost reduction", "operational efficiency", "compliance rates", "staff satisfaction"],
            },

            # FINANCE
            "Financial Analyst": {
                "industry": "Finance",
                "key_skills": ["financial modeling", "forecasting", "data analysis", "reporting"],
                "keywords": ["Excel", "financial modeling", "forecasting", "budgeting", "SQL", "PowerBI", "variance analysis", "FP&A"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Education", "Skills", "Certifications"],
                "ats_important": True,
                "certifications": ["CFA", "CPA", "FRM", "FMVA"],
                "metrics": ["forecast accuracy", "cost savings", "ROI", "efficiency gains"],
            },
            "Accountant": {
                "industry": "Finance",
                "key_skills": ["accounting", "financial reporting", "tax preparation", "auditing"],
                "keywords": ["GAAP", "financial statements", "general ledger", "reconciliation", "QuickBooks", "SAP", "tax preparation"],
                "resume_format": "chronological",
                "typical_sections": ["Certifications", "Experience", "Education", "Skills"],
                "ats_important": True,
                "certifications": ["CPA", "CMA", "CIA"],
                "metrics": ["accuracy rates", "time savings", "audit findings", "process improvements"],
            },
            "Investment Banker": {
                "industry": "Finance",
                "key_skills": ["financial modeling", "valuation", "M&A", "capital markets"],
                "keywords": ["M&A", "financial modeling", "valuation", "DCF", "LBO", "pitch books", "due diligence", "deal execution"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Education", "Deals/Transactions", "Skills"],
                "ats_important": False,
                "certifications": ["CFA", "Series 7", "Series 63", "MBA"],
                "metrics": ["deal value", "transactions closed", "revenue generated", "client relationships"],
            },
            "Risk Analyst": {
                "industry": "Finance",
                "key_skills": ["risk assessment", "quantitative analysis", "modeling", "compliance"],
                "keywords": ["risk management", "quantitative analysis", "VaR", "stress testing", "compliance", "Basel III", "Python", "R"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Education", "Certifications", "Skills"],
                "ats_important": True,
                "certifications": ["FRM", "PRM", "CFA"],
                "metrics": ["risk reduction", "model accuracy", "compliance rates", "loss prevention"],
            },

            # MARKETING
            "Marketing Manager": {
                "industry": "Marketing",
                "key_skills": ["marketing strategy", "campaign management", "analytics", "team leadership"],
                "keywords": ["digital marketing", "campaigns", "Google Analytics", "SEO", "SEM", "social media", "content strategy", "ROI"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Achievements", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Google Analytics", "HubSpot", "Facebook Blueprint", "Google Ads"],
                "metrics": ["campaign ROI", "lead generation", "conversion rates", "brand awareness"],
            },
            "Content Strategist": {
                "industry": "Marketing",
                "key_skills": ["content planning", "SEO", "storytelling", "analytics"],
                "keywords": ["content strategy", "SEO", "content marketing", "storytelling", "editorial calendar", "CMS", "analytics"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Portfolio", "Experience", "Skills", "Education"],
                "ats_important": False,
                "certifications": ["Content Marketing Institute", "HubSpot Content Marketing", "Google Analytics"],
                "metrics": ["content engagement", "traffic growth", "conversion rates", "SEO rankings"],
            },
            "SEO Specialist": {
                "industry": "Marketing",
                "key_skills": ["SEO", "keyword research", "technical SEO", "link building"],
                "keywords": ["SEO", "Google Analytics", "Search Console", "keyword research", "backlinks", "technical SEO", "content optimization"],
                "resume_format": "technical",
                "typical_sections": ["Experience", "Skills", "Certifications", "Case Studies"],
                "ats_important": True,
                "certifications": ["Google Analytics", "SEMrush", "Moz", "HubSpot SEO"],
                "metrics": ["organic traffic growth", "keyword rankings", "conversion improvements", "domain authority"],
            },
            "Social Media Manager": {
                "industry": "Marketing",
                "key_skills": ["social media strategy", "content creation", "community management", "analytics"],
                "keywords": ["social media", "content creation", "community management", "Facebook", "Instagram", "Twitter", "LinkedIn", "analytics"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Experience", "Portfolio", "Skills", "Achievements"],
                "ats_important": False,
                "certifications": ["Facebook Blueprint", "Hootsuite", "HubSpot Social Media"],
                "metrics": ["follower growth", "engagement rates", "reach", "conversion rates"],
            },

            # EDUCATION
            "Teacher": {
                "industry": "Education",
                "key_skills": ["curriculum development", "classroom management", "student assessment", "differentiated instruction"],
                "keywords": ["teaching", "curriculum", "lesson planning", "classroom management", "assessment", "differentiated instruction", "IEP"],
                "resume_format": "chronological",
                "typical_sections": ["Certifications", "Experience", "Education", "Skills"],
                "ats_important": True,
                "certifications": ["Teaching License", "State Certification", "Subject-Specific Certifications"],
                "metrics": ["student achievement", "test scores", "graduation rates", "parent satisfaction"],
            },
            "Professor": {
                "industry": "Education",
                "key_skills": ["research", "teaching", "curriculum development", "academic writing"],
                "keywords": ["PhD", "research", "publications", "grants", "teaching", "curriculum", "academic writing", "mentorship"],
                "resume_format": "academic",
                "typical_sections": ["Education", "Research", "Publications", "Teaching Experience", "Grants"],
                "ats_important": False,
                "certifications": ["PhD", "Postdoctoral Fellowship", "Academic Certifications"],
                "metrics": ["publications", "citations", "grants awarded", "student outcomes"],
            },
            "Curriculum Developer": {
                "industry": "Education",
                "key_skills": ["instructional design", "curriculum development", "assessment design", "educational technology"],
                "keywords": ["instructional design", "curriculum", "learning objectives", "assessment", "educational technology", "LMS"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Skills", "Education", "Certifications"],
                "ats_important": True,
                "certifications": ["Instructional Design Certificate", "ADDIE", "Learning Experience Design"],
                "metrics": ["curriculum effectiveness", "student outcomes", "adoption rates", "satisfaction scores"],
            },

            # SALES
            "Sales Manager": {
                "industry": "Sales",
                "key_skills": ["sales strategy", "team leadership", "forecasting", "client relationships"],
                "keywords": ["sales", "revenue", "quota", "CRM", "Salesforce", "pipeline management", "team leadership", "forecasting"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Achievements", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Salesforce", "Sales Management Certification"],
                "metrics": ["revenue generated", "quota attainment", "team performance", "client retention"],
            },
            "Account Executive": {
                "industry": "Sales",
                "key_skills": ["prospecting", "relationship building", "negotiation", "closing"],
                "keywords": ["sales", "B2B", "prospecting", "CRM", "quota", "pipeline", "closing", "account management"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Achievements", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Salesforce", "Challenger Sale", "SPIN Selling"],
                "metrics": ["quota attainment", "revenue generated", "win rate", "deal size"],
            },
            "Business Development Manager": {
                "industry": "Sales",
                "key_skills": ["partnership development", "strategy", "negotiation", "market analysis"],
                "keywords": ["business development", "partnerships", "strategy", "market analysis", "deal negotiation", "revenue growth"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Partnerships", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["MBA", "Business Development Certification"],
                "metrics": ["partnerships established", "revenue growth", "market expansion", "deal value"],
            },

            # CUSTOMER SERVICE
            "Customer Success Manager": {
                "industry": "Customer Service",
                "key_skills": ["customer relationships", "problem solving", "product knowledge", "retention"],
                "keywords": ["customer success", "retention", "onboarding", "support", "CRM", "Salesforce", "customer satisfaction"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Achievements", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Customer Success Certification", "Salesforce"],
                "metrics": ["retention rate", "satisfaction scores", "NPS", "upsell revenue"],
            },
            "Customer Service Representative": {
                "industry": "Customer Service",
                "key_skills": ["customer support", "problem resolution", "communication", "multitasking"],
                "keywords": ["customer service", "support", "CRM", "ticketing system", "problem solving", "communication"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Skills", "Education", "Achievements"],
                "ats_important": True,
                "certifications": ["Customer Service Certification"],
                "metrics": ["satisfaction scores", "resolution time", "ticket volume", "first-call resolution"],
            },

            # ENGINEERING (Non-Software)
            "Mechanical Engineer": {
                "industry": "Engineering",
                "key_skills": ["CAD", "design", "analysis", "prototyping", "testing"],
                "keywords": ["CAD", "SolidWorks", "AutoCAD", "FEA", "design", "prototyping", "testing", "manufacturing"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Education"],
                "ats_important": True,
                "certifications": ["PE License", "Six Sigma", "PMP"],
                "metrics": ["cost reduction", "efficiency improvements", "design iterations", "project completion"],
            },
            "Civil Engineer": {
                "industry": "Engineering",
                "key_skills": ["structural design", "project management", "CAD", "site inspection"],
                "keywords": ["civil engineering", "AutoCAD", "structural design", "project management", "site inspection", "construction"],
                "resume_format": "technical",
                "typical_sections": ["Licenses", "Experience", "Projects", "Education"],
                "ats_important": True,
                "certifications": ["PE License", "PMP", "LEED"],
                "metrics": ["project value", "on-time delivery", "budget management", "safety record"],
            },
            "Electrical Engineer": {
                "industry": "Engineering",
                "key_skills": ["circuit design", "testing", "troubleshooting", "documentation"],
                "keywords": ["electrical engineering", "circuit design", "PCB", "testing", "MATLAB", "AutoCAD", "troubleshooting"],
                "resume_format": "technical",
                "typical_sections": ["Technical Skills", "Experience", "Projects", "Education"],
                "ats_important": True,
                "certifications": ["PE License", "Six Sigma"],
                "metrics": ["design improvements", "cost reduction", "efficiency gains", "project completion"],
            },

            # LEGAL
            "Attorney": {
                "industry": "Legal",
                "key_skills": ["legal research", "litigation", "contract negotiation", "client counseling"],
                "keywords": ["JD", "bar admission", "litigation", "legal research", "contracts", "discovery", "trial", "legal writing"],
                "resume_format": "legal",
                "typical_sections": ["Bar Admissions", "Experience", "Education", "Publications"],
                "ats_important": False,
                "certifications": ["Bar License", "Specialty Certifications"],
                "metrics": ["cases won", "settlements", "client satisfaction", "billing"],
            },
            "Paralegal": {
                "industry": "Legal",
                "key_skills": ["legal research", "document preparation", "case management", "client communication"],
                "keywords": ["paralegal", "legal research", "document preparation", "litigation support", "case management", "discovery"],
                "resume_format": "chronological",
                "typical_sections": ["Certifications", "Experience", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["Paralegal Certificate", "Notary"],
                "metrics": ["cases supported", "document accuracy", "efficiency improvements", "client satisfaction"],
            },

            # CREATIVE
            "Graphic Designer": {
                "industry": "Creative",
                "key_skills": ["visual design", "branding", "typography", "layout"],
                "keywords": ["Adobe Creative Suite", "Photoshop", "Illustrator", "InDesign", "branding", "visual design", "typography"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Portfolio", "Experience", "Skills", "Education"],
                "ats_important": False,
                "certifications": ["Adobe Certified", "Design Certifications"],
                "metrics": ["projects completed", "client satisfaction", "design iterations", "brand impact"],
            },
            "Video Editor": {
                "industry": "Creative",
                "key_skills": ["video editing", "motion graphics", "color correction", "storytelling"],
                "keywords": ["Premiere Pro", "After Effects", "Final Cut Pro", "DaVinci Resolve", "motion graphics", "color grading"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Portfolio/Reel", "Experience", "Skills", "Education"],
                "ats_important": False,
                "certifications": ["Adobe Certified", "Video Production Certifications"],
                "metrics": ["projects completed", "views", "engagement", "client satisfaction"],
            },
            "Copywriter": {
                "industry": "Creative",
                "key_skills": ["copywriting", "content creation", "brand voice", "editing"],
                "keywords": ["copywriting", "content creation", "SEO", "brand voice", "editing", "marketing copy", "storytelling"],
                "resume_format": "portfolio-focused",
                "typical_sections": ["Portfolio", "Experience", "Skills", "Education"],
                "ats_important": False,
                "certifications": ["Content Marketing", "Copywriting Certifications"],
                "metrics": ["conversion rates", "engagement", "content volume", "client satisfaction"],
            },

            # HUMAN RESOURCES
            "HR Manager": {
                "industry": "Human Resources",
                "key_skills": ["talent management", "employee relations", "compliance", "performance management"],
                "keywords": ["HRIS", "talent acquisition", "employee relations", "compliance", "performance management", "benefits"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Certifications", "Skills", "Education"],
                "ats_important": True,
                "certifications": ["SHRM-CP", "SHRM-SCP", "PHR", "SPHR"],
                "metrics": ["retention rates", "hiring time", "employee satisfaction", "compliance rates"],
            },
            "Recruiter": {
                "industry": "Human Resources",
                "key_skills": ["sourcing", "interviewing", "candidate assessment", "negotiation"],
                "keywords": ["recruiting", "talent acquisition", "sourcing", "ATS", "LinkedIn Recruiter", "interviewing", "candidate pipeline"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Skills", "Achievements", "Education"],
                "ats_important": True,
                "certifications": ["LinkedIn Recruiter Certification", "AIRS Certification"],
                "metrics": ["hires made", "time to fill", "candidate quality", "offer acceptance rate"],
            },

            # OPERATIONS
            "Operations Manager": {
                "industry": "Operations",
                "key_skills": ["process optimization", "team leadership", "budgeting", "logistics"],
                "keywords": ["operations", "process improvement", "Lean", "Six Sigma", "supply chain", "logistics", "budgeting"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Achievements", "Skills", "Certifications"],
                "ats_important": True,
                "certifications": ["Six Sigma", "PMP", "Lean Certification"],
                "metrics": ["cost reduction", "efficiency gains", "throughput improvements", "on-time delivery"],
            },
            "Supply Chain Analyst": {
                "industry": "Operations",
                "key_skills": ["supply chain analysis", "forecasting", "inventory management", "data analysis"],
                "keywords": ["supply chain", "inventory management", "forecasting", "SAP", "Oracle", "logistics", "procurement"],
                "resume_format": "chronological",
                "typical_sections": ["Experience", "Skills", "Education", "Certifications"],
                "ats_important": True,
                "certifications": ["APICS", "CSCP", "Six Sigma"],
                "metrics": ["cost savings", "inventory reduction", "forecast accuracy", "efficiency improvements"],
            },

            # PROJECT MANAGEMENT
            "Project Manager": {
                "industry": "Project Management",
                "key_skills": ["project planning", "stakeholder management", "risk management", "budgeting"],
                "keywords": ["project management", "PMP", "Agile", "Scrum", "Waterfall", "MS Project", "JIRA", "stakeholder management"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Key Projects", "Certifications", "Skills"],
                "ats_important": True,
                "certifications": ["PMP", "CAPM", "Certified Scrum Master", "Prince2"],
                "metrics": ["project completion", "budget adherence", "on-time delivery", "stakeholder satisfaction"],
            },
            "Scrum Master": {
                "industry": "Project Management",
                "key_skills": ["Agile facilitation", "team coaching", "process improvement", "stakeholder communication"],
                "keywords": ["Scrum", "Agile", "sprint planning", "retrospectives", "JIRA", "Confluence", "team facilitation"],
                "resume_format": "combination",
                "typical_sections": ["Experience", "Certifications", "Skills", "Achievements"],
                "ats_important": True,
                "certifications": ["CSM", "PSM", "SAFe", "Agile Certifications"],
                "metrics": ["team velocity", "sprint completion", "stakeholder satisfaction", "process improvements"],
            },
        }

    def _get_industries_list(self) -> Dict[str, List[str]]:
        """Get organized list of industries and their jobs."""
        industries = defaultdict(list)
        for job, data in self.jobs_database.items():
            industries[data['industry']].append(job)
        return dict(industries)

    def _initialize_action_verbs(self) -> Dict[str, List[str]]:
        """Initialize action verbs categorized by type."""
        return {
            'leadership': ['Led', 'Managed', 'Directed', 'Supervised', 'Coordinated', 'Headed', 'Oversaw', 'Guided'],
            'achievement': ['Achieved', 'Exceeded', 'Surpassed', 'Attained', 'Accomplished', 'Delivered', 'Completed'],
            'creation': ['Developed', 'Created', 'Designed', 'Built', 'Established', 'Launched', 'Implemented'],
            'improvement': ['Improved', 'Enhanced', 'Optimized', 'Streamlined', 'Increased', 'Reduced', 'Strengthened'],
            'analysis': ['Analyzed', 'Evaluated', 'Assessed', 'Researched', 'Investigated', 'Examined', 'Studied'],
            'collaboration': ['Collaborated', 'Partnered', 'Cooperated', 'Coordinated', 'Facilitated', 'Contributed'],
        }

    def _initialize_ats_keywords(self) -> Dict[str, float]:
        """Initialize ATS keyword importance weights."""
        return {
            'technical_skills': 1.5,
            'certifications': 1.8,
            'education': 1.3,
            'job_titles': 1.4,
            'industry_keywords': 1.2,
            'action_verbs': 1.0,
            'metrics': 1.3,
        }

    def get_job_list(self, industry: Optional[str] = None) -> List[str]:
        """
        Get list of jobs, optionally filtered by industry.

        Args:
            industry: Industry to filter by (optional)

        Returns:
            List of job titles
        """
        if industry and industry in self.industries:
            return self.industries[industry]
        return list(self.jobs_database.keys())

    def get_industries(self) -> List[str]:
        """Get list of all industries."""
        return sorted(self.industries.keys())

    def get_job_info(self, job_title: str) -> Optional[Dict[str, Any]]:
        """Get information about a specific job."""
        return self.jobs_database.get(job_title)

    def analyze_for_job(self, text: str, job_title: str,
                        job_description: Optional[str] = None) -> Dict[str, Any]:
        """
        Analyze resume/cover letter for specific job.

        Args:
            text: The resume or cover letter text
            job_title: Target job title
            job_description: Optional job description to parse

        Returns:
            Comprehensive job match analysis
        """
        job_info = self.jobs_database.get(job_title)
        if not job_info:
            return {'error': f'Job title "{job_title}" not found in database'}

        # Analyze text
        text_lower = text.lower()

        # Check for keywords
        keyword_matches = self._check_keywords(text_lower, job_info['keywords'])

        # Check for skills
        skill_matches = self._check_skills(text_lower, job_info['key_skills'])

        # Check for certifications
        cert_matches = self._check_certifications(text_lower, job_info.get('certifications', []))

        # Check for metrics
        has_metrics = self._check_metrics(text, job_info.get('metrics', []))

        # Calculate ATS score
        ats_score = self._calculate_ats_score(
            text, job_info, keyword_matches, skill_matches, cert_matches, has_metrics
        )

        # Overall match score
        overall_match = self._calculate_overall_match(
            keyword_matches, skill_matches, cert_matches, has_metrics, ats_score
        )

        # Parse job description if provided
        jd_analysis = None
        if job_description:
            jd_analysis = self._parse_job_description(job_description)

        return {
            'job_title': job_title,
            'industry': job_info['industry'],
            'overall_match': overall_match,
            'skills_match': skill_matches,
            'keywords_match': keyword_matches,
            'certifications_match': cert_matches,
            'has_metrics': has_metrics,
            'ats_optimization_score': ats_score,
            'missing_keywords': self._get_missing_keywords(text_lower, job_info['keywords']),
            'missing_skills': self._get_missing_skills(text_lower, job_info['key_skills']),
            'recommendations': self._generate_job_recommendations(
                job_info, keyword_matches, skill_matches, cert_matches, has_metrics
            ),
            'job_description_analysis': jd_analysis,
        }

    def _check_keywords(self, text: str, keywords: List[str]) -> Dict[str, Any]:
        """Check which keywords are present in text."""
        found = []
        for keyword in keywords:
            if keyword.lower() in text:
                found.append(keyword)

        return {
            'found': found,
            'total': len(keywords),
            'count': len(found),
            'percentage': int((len(found) / len(keywords)) * 100) if keywords else 0,
            'score': min(100, int((len(found) / len(keywords)) * 100)) if keywords else 0,
        }

    def _check_skills(self, text: str, skills: List[str]) -> Dict[str, Any]:
        """Check which skills are mentioned in text."""
        found = []
        for skill in skills:
            if skill.lower() in text:
                found.append(skill)

        return {
            'found': found,
            'total': len(skills),
            'count': len(found),
            'percentage': int((len(found) / len(skills)) * 100) if skills else 0,
            'score': min(100, int((len(found) / len(skills)) * 100)) if skills else 0,
        }

    def _check_certifications(self, text: str, certifications: List[str]) -> Dict[str, Any]:
        """Check which certifications are mentioned in text."""
        found = []
        for cert in certifications:
            # Check for partial matches
            cert_keywords = cert.lower().split()
            if any(keyword in text for keyword in cert_keywords):
                found.append(cert)

        return {
            'found': found,
            'total': len(certifications),
            'count': len(found),
        }

    def _check_metrics(self, text: str, metric_types: List[str]) -> Dict[str, Any]:
        """Check for quantifiable metrics in text."""
        metrics_found = []

        # Check for percentages
        percentages = re.findall(r'\d+%', text)
        if percentages:
            metrics_found.extend(percentages)

        # Check for dollar amounts
        dollars = re.findall(r'\$[\d,]+', text)
        if dollars:
            metrics_found.extend(dollars)

        # Check for numbers with + (e.g., "10+ years")
        numbers = re.findall(r'\d+\+', text)
        if numbers:
            metrics_found.extend(numbers)

        # Check for specific metric types mentioned
        for metric_type in metric_types:
            if metric_type.lower() in text.lower():
                metrics_found.append(metric_type)

        return {
            'found': metrics_found,
            'count': len(metrics_found),
            'has_quantifiable_achievements': len(metrics_found) > 0,
        }

    def _calculate_ats_score(self, text: str, job_info: Dict,
                            keyword_matches: Dict, skill_matches: Dict,
                            cert_matches: Dict, metrics: Dict) -> int:
        """Calculate ATS optimization score."""
        score = 0

        # Keywords (30 points)
        score += (keyword_matches['percentage'] / 100) * 30

        # Skills (25 points)
        score += (skill_matches['percentage'] / 100) * 25

        # Certifications (20 points)
        if cert_matches['total'] > 0:
            score += (cert_matches['count'] / cert_matches['total']) * 20

        # Metrics (15 points)
        if metrics['has_quantifiable_achievements']:
            score += min(15, metrics['count'] * 3)

        # Action verbs (10 points)
        action_verb_count = 0
        for verbs in self.action_verbs.values():
            for verb in verbs:
                if verb.lower() in text.lower():
                    action_verb_count += 1
        score += min(10, action_verb_count)

        return int(min(100, score))

    def _calculate_overall_match(self, keyword_matches: Dict, skill_matches: Dict,
                                 cert_matches: Dict, metrics: Dict, ats_score: int) -> int:
        """Calculate overall job match score."""
        # Weighted average
        keyword_weight = 0.30
        skill_weight = 0.35
        metric_weight = 0.15
        ats_weight = 0.20

        score = (
            keyword_matches['percentage'] * keyword_weight +
            skill_matches['percentage'] * skill_weight +
            (15 if metrics['has_quantifiable_achievements'] else 0) * (metric_weight / 0.15) +
            ats_score * ats_weight
        )

        return int(min(100, score))

    def _get_missing_keywords(self, text: str, keywords: List[str]) -> List[str]:
        """Get list of missing keywords."""
        return [kw for kw in keywords if kw.lower() not in text]

    def _get_missing_skills(self, text: str, skills: List[str]) -> List[str]:
        """Get list of missing skills."""
        return [skill for skill in skills if skill.lower() not in text]

    def _generate_job_recommendations(self, job_info: Dict, keyword_matches: Dict,
                                     skill_matches: Dict, cert_matches: Dict,
                                     metrics: Dict) -> List[str]:
        """Generate recommendations for improving job match."""
        recommendations = []

        # Keywords
        if keyword_matches['percentage'] < 70:
            missing = keyword_matches['total'] - keyword_matches['count']
            recommendations.append(
                f"Add {missing} missing keywords: {', '.join(self._get_missing_keywords('', job_info['keywords'])[:5])}"
            )

        # Skills
        if skill_matches['percentage'] < 70:
            recommendations.append(
                f"Highlight these key skills: {', '.join(job_info['key_skills'][:3])}"
            )

        # Certifications
        if cert_matches['total'] > 0 and cert_matches['count'] == 0:
            recommendations.append(
                f"Include relevant certifications: {', '.join(job_info['certifications'][:2])}"
            )

        # Metrics
        if not metrics['has_quantifiable_achievements']:
            recommendations.append(
                f"Add quantifiable achievements (%, $, numbers)"
            )

        # Format
        recommendations.append(
            f"Use {job_info['resume_format']} resume format for this role"
        )

        # Sections
        recommendations.append(
            f"Include these sections: {', '.join(job_info['typical_sections'])}"
        )

        return recommendations

    def _parse_job_description(self, job_description: str) -> Dict[str, Any]:
        """Parse job description to extract requirements."""
        jd_lower = job_description.lower()

        # Extract requirements
        requirements = []
        req_patterns = [
            r'required?:?\s*(.+?)(?:\n|$)',
            r'qualifications?:?\s*(.+?)(?:\n|$)',
            r'must have:?\s*(.+?)(?:\n|$)',
        ]

        for pattern in req_patterns:
            matches = re.findall(pattern, jd_lower, re.MULTILINE)
            requirements.extend(matches)

        # Extract preferred skills
        preferred = []
        pref_patterns = [
            r'preferred?:?\s*(.+?)(?:\n|$)',
            r'nice to have:?\s*(.+?)(?:\n|$)',
            r'bonus:?\s*(.+?)(?:\n|$)',
        ]

        for pattern in pref_patterns:
            matches = re.findall(pattern, jd_lower, re.MULTILINE)
            preferred.extend(matches)

        # Extract experience level
        experience = None
        exp_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)-(\d+)\s*years?\s*(?:of\s*)?experience',
        ]

        for pattern in exp_patterns:
            match = re.search(pattern, jd_lower)
            if match:
                experience = match.group()
                break

        return {
            'requirements': requirements,
            'preferred': preferred,
            'experience_required': experience,
            'has_requirements': len(requirements) > 0,
            'has_preferred': len(preferred) > 0,
        }
