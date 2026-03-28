import os

directory = "c:/Users/Rohit prajapati/OneDrive/Desktop/paras codes"

# Use the same high-end header
header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ravindra IAS Academy | {title}</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <script src="https://unpkg.com/@phosphor-icons/web"></script>
    <link rel="stylesheet" href="style.css">
    <script src="translations.js"></script>
</head>
<body>
    <header class="header" id="header" style="background: white; position: relative;">
        <nav class="nav-container">
            <a href="index.html" class="logo">
                <span class="logo-icon"><i class="ph ph-graduation-cap"></i></span>
                <span class="logo-text">Ravindra IAS</span>
            </a>
            <div class="nav-links" id="nav-links">
                <a href="index.html#batches" class="nav-item" data-i18n="nav-batches">Batches</a>
                <a href="toppers.html" class="nav-item" data-i18n="nav-toppers">Toppers</a>
                <div class="nav-item dropdown">
                    <span data-i18n="nav-material">Study Material <i class="ph ph-caret-down"></i></span>
                    <div class="dropdown-content">
                        <a href="current-affairs.html" data-i18n="res-ca">Current Affairs</a>
                        <a href="ncert-summaries.html" data-i18n="res-ncert">NCERT Summaries</a>
                        <a href="pyqs.html" data-i18n="res-pyq">PYQs (2021-2025)</a>
                        <a href="topper-talks.html" data-i18n="res-talks">Topper Talks</a>
                    </div>
                </div>
                <div class="nav-item dropdown">
                    <span data-i18n="nav-upsc">UPSC Notifications <i class="ph ph-caret-down"></i></span>
                    <div class="dropdown-content">
                        <a href="upsc-calendar.html" data-i18n="nav-calendar">UPSC Calendar</a>
                        <a href="upsc-syllabus.html" data-i18n="nav-syllabus">UPSC Syllabus</a>
                        <a href="upsc-exam-date.html" data-i18n="nav-exam-date">Exam Date</a>
                    </div>
                </div>
                <a href="centers.html" class="nav-item" data-i18n="nav-branches">Our Branches</a>
                <a href="contact.html" class="nav-item" data-i18n="nav-contact">Contact Us</a>
            </div>
            <div class="nav-actions">
                <div class="lang-switcher">
                    <button class="lang-btn active" onclick="setLanguage('en')">EN</button>
                    <button class="lang-btn" onclick="setLanguage('hi')">हिन्दी</button>
                </div>
                <a href="consultation.html" class="btn btn-primary show-desktop" data-i18n="btn-consultation">Book Consultation</a>
                <button class="menu-toggle" id="menu-toggle"><i class="ph ph-list"></i></button>
            </div>
        </nav>
    </header>
"""

footer = """
    <footer class="footer-custom">
        <div class="container" style="text-align:center; padding-top:20px;">
           <p style="color:#7da8b8; font-size:0.85rem;">© 2026 Ravindra IAS Academy. All Rights Reserved.</p>
        </div>
    </footer>
    <script src="script.js"></script>
</body>
</html>
"""

# New/Updated Pages
pages = {
    "current-affairs.html": ("Current Affairs Hub", """
    <div class="hero bg-light" style="min-height:300px; padding: 4rem 0;">
        <div class="container center"><h1 class="section-title">Current <span class="highlight">Affairs</span> 2026</h1><p>Stay updated with the monthly strategic briefings.</p></div>
    </div>
    <div class="container section">
        <div class="course-grid">
            <div class="course-card">
                <div class="course-info">
                    <h3>January 2026</h3>
                    <p class="text-muted">Viksit Bharat, India-EU FTA, and DRDO Pralay Update.</p>
                    <a href="resource-viewer.html?topic=ca_jan" target="_blank" class="btn btn-outline btn-full mt-4">View PDF (8 Pages)</a>
                </div>
            </div>
            <div class="course-card">
                <div class="course-info">
                    <h3>February 2026</h3>
                    <p class="text-muted">Union Budget Analysis & Digital Rupee Expansion.</p>
                    <a href="resource-viewer.html?topic=ca_jan" target="_blank" class="btn btn-outline btn-full mt-4">View PDF (8 Pages)</a>
                </div>
            </div>
            <div class="course-card">
                <div class="course-info">
                    <h3>March 2026</h3>
                    <p class="text-muted">Parliament Session & Regional Security Updates.</p>
                    <a href="resource-viewer.html?topic=ca_jan" target="_blank" class="btn btn-outline btn-full mt-4">View PDF (8 Pages)</a>
                </div>
            </div>
        </div>
    </div>
    """),

    "ncert-summaries.html": ("NCERT Summaries", """
    <div class="hero bg-light" style="min-height:300px; padding: 4rem 0;">
        <div class="container center"><h1 class="section-title">NCERT <span class="highlight">Gist</span> Series</h1><p>Build your fundamentals with the 8-page micro-notes.</p></div>
    </div>
    <div class="container section">
        <div class="resources-grid">
            <div class="resource-card">
                <div class="resource-icon bg-blue"><i class="ph ph-bank"></i></div>
                <h3>Polity gist</h3>
                <p>Class 6 to 12 Integrated.</p>
                <a href="resource-viewer.html?topic=ncert_polity" target="_blank" class="btn btn-primary mt-2">Open PDF</a>
            </div>
            <div class="resource-card">
                <div class="resource-icon bg-orange"><i class="ph ph-hourglass"></i></div>
                <h3>History Gist</h3>
                <p>Ancient, Med, Modern.</p>
                <a href="resource-viewer.html?topic=ncert_polity" target="_blank" class="btn btn-primary mt-2">Open PDF</a>
            </div>
            <div class="resource-card">
                <div class="resource-icon bg-green"><i class="ph ph-globe"></i></div>
                <h3>Geography Gist</h3>
                <p>Physical & Human Geog.</p>
                <a href="resource-viewer.html?topic=ncert_polity" target="_blank" class="btn btn-primary mt-2">Open PDF</a>
            </div>
            <div class="resource-card">
                <div class="resource-icon bg-purple"><i class="ph ph-chart-line"></i></div>
                <h3>Economics Gist</h3>
                <p>Micro & Macro Essentials.</p>
                <a href="resource-viewer.html?topic=ncert_polity" target="_blank" class="btn btn-primary mt-2">Open PDF</a>
            </div>
        </div>
    </div>
    """),

    "pyqs.html": ("UPSC PYQs (2021-2025)", """
    <div class="hero bg-light" style="min-height:300px; padding: 4rem 0;">
        <div class="container center"><h1 class="section-title">UPSC <span class="highlight">PYQ</span> Archive</h1><p>10 years of analysis in structured PDF formats.</p></div>
    </div>
    <div class="container section">
        <div class="course-grid">
            <div class="course-card">
                <div class="course-info"><h3>Prelims 2025</h3><p>Analysis by Core Faculty.</p><a href="resource-viewer.html" target="_blank" class="btn btn-outline btn-full mt-4">Download PDF</a></div>
            </div>
            <div class="course-card">
                <div class="course-info"><h3>Mains 2024</h3><p>Essay to GS-4 Papers.</p><a href="resource-viewer.html" target="_blank" class="btn btn-outline btn-full mt-4">Download PDF</a></div>
            </div>
            <div class="course-card">
                <div class="course-info"><h3>Prelims 2024</h3><p>Theme-wise tagging.</p><a href="resource-viewer.html" target="_blank" class="btn btn-outline btn-full mt-4">Download PDF</a></div>
            </div>
        </div>
    </div>
    """),

    "topper-talks.html": ("Topper Talks", """
    <div class="hero bg-light" style="min-height:300px; padding: 4rem 0;">
        <div class="container center"><h1 class="section-title">Topper <span class="highlight">Insights</span></h1><p>Learn from the journey of Rankers.</p></div>
    </div>
    <div class="container section">
        <div class="course-grid">
             <div class="course-card">
                <div class="course-info"><h3>AIR 01 Strategy</h3><p>Interview Transcript (8 Pages).</p><a href="resource-viewer.html" target="_blank" class="btn btn-outline btn-full mt-4">View Talk PDF</a></div>
            </div>
            <div class="course-card">
                <div class="course-info"><h3>AIR 09 Transcript</h3><p>Mains Answer Writing Tips.</p><a href="resource-viewer.html" target="_blank" class="btn btn-outline btn-full mt-4">View Talk PDF</a></div>
            </div>
        </div>
    </div>
    """),

    "centers.html": ("Our Branches", """
    <div class="hero bg-light" style="min-height:300px; padding: 4rem 0;">
        <div class="container center"><h1 class="section-title">Our <span class="highlight">Centers & Directions</span></h1><p>Visit us at the heart of administrative hubs.</p></div>
    </div>
    <div class="container section">
        <!-- Delhi Branch -->
        <div class="feature-item reveal" style="text-align:left; display:grid; grid-template-columns:1.2fr 1fr; gap:4rem; margin-bottom:40px;">
            <div>
                 <div class="branch-card" style="margin-bottom:20px;">
                    <h4><i class="ph ph-map-pin"></i> Delhi Branch (Mukherjee Nagar)</h4>
                    <p style="font-weight:700; color:var(--primary-color);">Helpline: +91 98765 43210</p>
                    <p class="text-muted mt-2">Batra Cinema Crossing, Mukherjee Nagar, Delhi - 110009</p>
                </div>
                <div class="mt-4">
                    <h4 class="sub-heading">Directions to the Hub:</h4>
                    <ul class="about-points">
                        <li><i class="ph ph-train"></i> <b>From New Delhi Rly Station:</b> Exit Platform 16 (Ajmeri Gate). Direct Yellow Line Metro to GTB Nagar. Exit Gate 2. 5 min auto to Center.</li>
                        <li><i class="ph ph-airplane-landing"></i> <b>From IGI Airport:</b> Take Airport Express Line to New Delhi Metro. Switch to Yellow Line for GTB Nagar. Exit Gate 2.</li>
                    </ul>
                </div>
            </div>
            <img src="delhi_mukherjee_nagar_coaching_1774687463700.png" style="width:100%; border-radius:18px; box-shadow:var(--shadow-lg);">
        </div>

        <!-- Gwalior HQ -->
        <div class="feature-item reveal" style="text-align:left; display:grid; grid-template-columns:1fr 1.2fr; gap:4rem; margin-bottom:40px;">
             <img src="gwalior_gole_ka_mandir_center_1774687485458.png" style="width:100%; border-radius:18px; box-shadow:var(--shadow-lg);">
            <div>
                 <div class="branch-card" style="margin-bottom:20px;">
                    <h4><i class="ph ph-map-pin"></i> Gwalior HQ (Gola Ka Mandir)</h4>
                    <p style="font-weight:700; color:var(--primary-color);">Helpline: +91 75123 45678</p>
                    <p class="text-muted mt-2">Mela Ground Road, Gola Ka Mandir, Gwalior MP 474005</p>
                </div>
                <div class="mt-4">
                    <h4 class="sub-heading">Directions:</h4>
                    <ul class="about-points">
                        <li><i class="ph ph-train"></i> <b>From Gwalior Junction:</b> Only 3-4 km via City Auto or Cab. Just a 10 min drive through well-known landmarks.</li>
                        <li><i class="ph ph-airplane-landing"></i> <b>From GWL Airport:</b> Taxi or Pre-booked Cab directly to Gole Ka Mandir. Approx 25 min travel through Maharajpura area.</li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- Indore Branch -->
        <div class="feature-item reveal" style="text-align:left; display:grid; grid-template-columns:1.2fr 1fr; gap:4rem;">
            <div>
                 <div class="branch-card" style="margin-bottom:20px;">
                    <h4><i class="ph ph-map-pin"></i> Indore Branch (Bhawarkua)</h4>
                    <p style="font-weight:700; color:var(--primary-color);">Helpline: +91 73123 45679</p>
                    <p class="text-muted mt-2">Bhawarkua Main Road, Near Student Hub, Indore MP 452001</p>
                </div>
                <div class="mt-4">
                    <h4 class="sub-heading">Directions:</h4>
                    <ul class="about-points">
                        <li><i class="ph ph-train"></i> <b>From Indore Station:</b> Approx 5 km. Very direct via City Bus or Ola/Uber. Direct connectivity via Chalo Bus app.</li>
                        <li><i class="ph ph-airplane-landing"></i> <b>From IDR Airport:</b> 10 km drive. Recommended app-based cab (20-25 mins) directly to Bhawarkua Student Hub.</li>
                    </ul>
                </div>
            </div>
            <img src="indore_bhawarkua_student_hub_1774687502178.png" style="width:100%; border-radius:18px; box-shadow:var(--shadow-lg);">
        </div>
    </div>
    """)
}

for filename, (title, content) in pages.items():
    full_path = os.path.join(directory, filename)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(header.replace("{title}", title) + content + footer)
    print(f"Generated {filename}")
