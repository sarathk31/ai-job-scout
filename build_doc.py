from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import KeepTogether

# Colors
WHITE = colors.HexColor('#FFFFFF')
PALE_GREEN = colors.HexColor('#E8F5E9')
LIGHT_GREEN = colors.HexColor('#C8E6C9')
MED_GREEN = colors.HexColor('#66BB6A')
DARK_GREEN = colors.HexColor('#2E7D32')
DEEP_GREEN = colors.HexColor('#1B5E20')
DARK_GRAY = colors.HexColor('#333333')
MID_GRAY = colors.HexColor('#555555')
LIGHT_GRAY = colors.HexColor('#888888')
ACCENT = colors.HexColor('#43A047')

doc = SimpleDocTemplate(
    '/sessions/serene-amazing-sagan/mnt/outputs/AI_Job_Scout_By_Sarath.pdf',
    pagesize=A4,
    rightMargin=18*mm, leftMargin=18*mm,
    topMargin=16*mm, bottomMargin=16*mm
)

W, H = A4
styles = getSampleStyleSheet()

def style(name, **kw):
    return ParagraphStyle(name, **kw)

# Define styles
title_style = style('Title', fontSize=26, textColor=DEEP_GREEN, alignment=TA_CENTER,
                    fontName='Helvetica-Bold', spaceAfter=4)
subtitle_style = style('Subtitle', fontSize=12, textColor=ACCENT, alignment=TA_CENTER,
                       fontName='Helvetica', spaceAfter=2)
author_style = style('Author', fontSize=10, textColor=LIGHT_GRAY, alignment=TA_CENTER,
                     fontName='Helvetica', spaceAfter=8)
section_style = style('Section', fontSize=14, textColor=DEEP_GREEN,
                      fontName='Helvetica-Bold', spaceBefore=10, spaceAfter=4)
subsection_style = style('Subsection', fontSize=11, textColor=DARK_GREEN,
                         fontName='Helvetica-Bold', spaceBefore=6, spaceAfter=3)
body_style = style('Body', fontSize=9.5, textColor=DARK_GRAY,
                   fontName='Helvetica', leading=15, alignment=TA_JUSTIFY, spaceAfter=4)
bullet_style = style('Bullet', fontSize=9.5, textColor=DARK_GRAY,
                     fontName='Helvetica', leading=14, leftIndent=12, spaceAfter=2)
code_style = style('Code', fontSize=8.5, textColor=DEEP_GREEN,
                   fontName='Courier', leading=13, leftIndent=10,
                   backColor=PALE_GREEN, spaceAfter=4)
note_style = style('Note', fontSize=8.5, textColor=MID_GRAY,
                   fontName='Helvetica-Oblique', leading=13, spaceAfter=4)
tag_style = style('Tag', fontSize=9, textColor=WHITE,
                  fontName='Helvetica-Bold', alignment=TA_CENTER)

story = []

# Header banner
story.append(Table(
    [[Paragraph('AI-Powered Autonomous Job Search System', title_style)],
     [Paragraph('How I Built a Smart Career Co-Pilot That Hunts Jobs While I Sleep', subtitle_style)],
     [Paragraph('By Sarath K Anoop  |  sarathkanoop7@gmail.com  |  linkedin.com/in/sarathkanoop', author_style)]],
    colWidths=[W - 36*mm],
    style=TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PALE_GREEN),
        ('ROUNDEDCORNERS', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
        ('LEFTPADDING', (0,0), (-1,-1), 16),
        ('RIGHTPADDING', (0,0), (-1,-1), 16),
        ('BOX', (0,0), (-1,-1), 1.5, LIGHT_GREEN),
    ])
))
story.append(Spacer(1, 8))

# Intro
story.append(Paragraph('What Is This?', section_style))
story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))
story.append(Paragraph(
    'Job hunting is exhausting. You refresh portals, miss new openings, and spend hours filtering noise. '
    'So I built an <b>AI-powered autonomous job search agent</b> that scans LinkedIn, Naukri, Wellfound, '
    'and Internshala every day, scores each job against my resume using AI, and sends me a <b>Telegram alert</b> '
    'only when a high-quality match (85+ score) appears, posted within the last 48 hours. Zero manual effort.',
    body_style
))
story.append(Spacer(1, 4))

# Tech Stack table
story.append(Paragraph('Tech Stack', section_style))
story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))
stack_data = [
    [Paragraph('<b>Component</b>', body_style), Paragraph('<b>Tool Used</b>', body_style), Paragraph('<b>Purpose</b>', body_style)],
    ['Automation Runtime', 'Claude Cowork (Anthropic)', 'Orchestrates the entire system'],
    ['Job Scraping', 'Apify Actors', 'Scrapes LinkedIn, Naukri, Wellfound, Internshala'],
    ['Scheduling', 'Claude Scheduled Tasks', 'Runs daily at 10:00 AM automatically'],
    ['Notifications', 'Telegram Bot API', 'Sends 85+ score job alerts instantly'],
    ['AI Scoring', 'Claude AI', 'Scores each job against resume and profile'],
    ['Resume Parsing', 'Built-in Resume Tool', 'Extracts skills and experience for matching'],
]
stack_table = Table(stack_data, colWidths=[48*mm, 52*mm, 68*mm])
stack_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), DARK_GREEN),
    ('TEXTCOLOR', (0,0), (-1,0), WHITE),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, PALE_GREEN]),
    ('GRID', (0,0), (-1,-1), 0.5, LIGHT_GREEN),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
]))
story.append(stack_table)
story.append(Spacer(1, 8))

# Step by step
steps = [
    ('Step 1: Define Your Profile', [
        'The system stores a complete user profile including target roles, experience level, preferred locations, work mode, domains, and key skills from your resume.',
        'Profile used: Data Analyst, Business Analyst, Product Management Intern, AI Analyst, APM, BI Analyst, Operations Analyst and 20+ more roles.',
        'Experience level set to: Fresher, Internship, Entry Level, 0-2 years.',
        'Locations: India (Bangalore, Hyderabad, Mumbai, Pune), UAE, Singapore, Global Remote.',
    ]),
    ('Step 2: Resume Analysis', [
        'Upload your resume PDF directly to Claude. The system extracts all your skills, experience, and projects automatically.',
        'Skills detected: Python, SQL, Tableau, Excel, LangChain, GenAI, RAG, LLMs, Streamlit, AWS, Jira, Scikit-learn, Pandas, EDA, ML, Stakeholder Management, KPI Tracking.',
        'These skills are used later to calculate a match score for every job found.',
    ]),
    ('Step 3: Multi-Platform Job Scraping via Apify', [
        'LinkedIn - Actor: curious_coder/linkedin-jobs-scraper. Uses f_TPR=r172800 filter to get only last 48 hours of postings. Searches across 4 query variations covering all target roles.',
        'Internshala - Actor: logiover/internshala-scraper. Scans computer-science, programming, MBA, finance categories. Both on-site and remote. Internshala results are shown in-app but do NOT trigger Telegram alerts.',
        'Naukri - Actor: muhammetakkurtt/naukri-job-scraper. Uses freshness=3 (last 3 days) with experience=0 filter. Runs 4 searches across all target domains.',
        'Wellfound - Actor: orgupdate/wellfound-jobs-scraper. Targets India with datePosted=3days. Great for startup and SaaS roles.',
    ]),
    ('Step 4: AI Filtering and Scoring', [
        'Every job found goes through a strict filter: exclude QA/Testing, SEO, Cybersecurity, Finance Accounting, Construction, Travel, Insurance, Medical unrelated, Legal, Unpaid, and roles requiring more than 3 years experience.',
        'Remaining jobs are scored out of 100 against your resume and profile.',
        '90-100: Perfect role, recent posting, remote/hybrid, strong company.',
        '85-89: Strong match, fresher friendly, clear skill alignment.',
        '70-84: Good match with minor gaps. Shown in app but no Telegram.',
        'Below 70: Skipped entirely.',
    ]),
    ('Step 5: Telegram Bot Setup', [
        '1. Open Telegram and search @BotFather.',
        '2. Send /newbot, give it a name and username.',
        '3. BotFather gives you a Bot Token (format: 123456789:AAFabc...).',
        '4. Search your new bot, send it any message (e.g. "hi").',
        '5. Visit: https://api.telegram.org/bot{YOUR_TOKEN}/getUpdates in your browser.',
        '6. Copy the "id" number inside "chat" - that is your Chat ID.',
        '7. The system sends alerts via: https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={ID}&text=MESSAGE',
    ]),
    ('Step 6: Scheduled Daily Automation', [
        'The entire system is scheduled to run every day at 10:00 AM automatically using Claude Scheduled Tasks.',
        'Cron expression used: 0 10 * * * (10AM daily, local timezone).',
        'Each run: scrapes all platforms, filters, scores, sends Telegram for 85+ jobs, and shows a full summary in the app.',
        'Only jobs posted in the last 48 hours are processed, ensuring you always see fresh opportunities.',
        'The app must remain open for scheduled tasks to run.',
    ]),
]

for title, points in steps:
    story.append(Paragraph(title, subsection_style))
    for p in points:
        story.append(Paragraph(f'  {chr(8226)}  {p}', bullet_style))
    story.append(Spacer(1, 4))

story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))

# Alert format
story.append(Paragraph('Sample Telegram Alert Format', section_style))
story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))
sample = (
    'When a 85+ job is found, you receive this on Telegram instantly:\n\n'
    '   ROCKET  95/100 - GenAI / AI-ML Intern at Ocwen Financial\n'
    '   PIN  Bengaluru Hybrid | Internship | Posted: May 28\n'
    '   CHECK  LLMs, RAG, Prompt Engineering - exact resume match\n'
    '   CHECK  Python + Scikit-learn - all present in resume\n'
    '   CHECK  Paid Rs.30,000/month at reputed financial corp\n'
    '   CROSS  Missing: Azure OpenAI (minor - Gemini API equivalent)\n'
    '   LINK  Apply: naukri.com/...'
)
story.append(Table(
    [[Paragraph(sample.replace('\n', '<br/>'), code_style)]],
    colWidths=[W - 36*mm],
    style=TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PALE_GREEN),
        ('BOX', (0,0), (-1,-1), 1, MED_GREEN),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ])
))
story.append(Spacer(1, 8))

# Results
story.append(Paragraph('Results from First Scan', section_style))
story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))
results_data = [
    [Paragraph('<b>Platform</b>', body_style), Paragraph('<b>Jobs Scanned</b>', body_style), Paragraph('<b>Relevant (70+)</b>', body_style), Paragraph('<b>Alerts Sent</b>', body_style)],
    ['LinkedIn', '80', '4', '1 (AI Product Intern - Ketto, 85/100)'],
    ['Naukri', '50+', '5', '1 (GenAI Intern - Ocwen, 95/100)'],
    ['Wellfound', '20+', '1', '0'],
    ['Internshala', '28', '4', 'N/A (no alerts by design)'],
]
res_table = Table(results_data, colWidths=[38*mm, 35*mm, 35*mm, 60*mm])
res_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), DARK_GREEN),
    ('TEXTCOLOR', (0,0), (-1,0), WHITE),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, PALE_GREEN]),
    ('GRID', (0,0), (-1,-1), 0.5, LIGHT_GREEN),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
]))
story.append(res_table)
story.append(Spacer(1, 8))

# GitHub
story.append(Paragraph('GitHub Repository', section_style))
story.append(HRFlowable(width='100%', thickness=1.5, color=LIGHT_GREEN, spaceAfter=6))
story.append(Paragraph(
    'The full configuration, scheduled task prompt, and setup guide for this system is available on GitHub. '
    'Find the repo at: <b>github.com/sarathk31/ai-job-scout</b>',
    body_style
))
story.append(Paragraph(
    'Files included: README.md (full setup guide), scheduled_task_prompt.md (the AI agent prompt), '
    'telegram_setup.md (bot configuration steps), profile_config.md (user profile template).',
    body_style
))
story.append(Spacer(1, 6))

# Footer
story.append(Table(
    [[Paragraph(
        '<b>Built with Claude AI (Anthropic) + Apify + Telegram Bot API</b><br/>'
        'Connect: linkedin.com/in/sarathkanoop  |  github.com/sarathk31  |  sarathkanoop7@gmail.com',
        style('Footer', fontSize=9, textColor=DEEP_GREEN, alignment=TA_CENTER, fontName='Helvetica', leading=14)
    )]],
    colWidths=[W - 36*mm],
    style=TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_GREEN),
        ('BOX', (0,0), (-1,-1), 1, MED_GREEN),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ])
))

doc.build(story)
print("PDF created successfully!")
