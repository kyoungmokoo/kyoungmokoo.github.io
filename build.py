"""Generates index.html from the content below. Edit the lists, then run:  python3 build.py"""
import hashlib, json, os

def asset(path):
    """Path plus a short content hash, so browsers fetch a file again whenever it changes."""
    try:
        return path + "?v=" + hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
    except OSError:
        return path
from html import escape as e

# Public address of the site. Change this one line if the site moves (for example to a custom domain).
SITE_URL = "https://kyoungmokoo.github.io"
TITLE = "Kyoungmo Koo | Ph.D. Candidate, University of Michigan"
DESCRIPTION = ("Kyoungmo Koo is a Ph.D. candidate in Biomedical Engineering at the University of Michigan, "
               "working on robotic ultrasound and photoacoustic imaging, medical robotics, and optical coherence tomography.")
PERSON = {
    "@context": "https://schema.org", "@type": "Person", "name": "Kyoungmo Koo", "url": SITE_URL + "/",
    "jobTitle": "Ph.D. Candidate in Biomedical Engineering",
    "affiliation": {"@type": "CollegeOrUniversity", "name": "University of Michigan"},
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "University of Michigan"},
                 {"@type": "CollegeOrUniversity", "name": "Seoul National University"}],
    "knowsAbout": ["Medical robotics", "Ultrasound imaging", "Photoacoustic imaging", "Optical coherence tomography"],
    "sameAs": ["https://scholar.google.com/citations?user=NfwoLlMAAAAJ", "https://linkedin.com/in/kyoungmo-koo", "https://github.com/Kyoungmo-Koo"],
}
PORTRAIT = ('<figure class="portrait"><img src="' + asset("assets/profile.png") + '" alt="Portrait of Kyoungmo Koo" width="401" height="517"></figure>'
            if os.path.exists("assets/profile.png") else "")

ME = "Kyoungmo Koo"
def authors(s):
    out = []
    for a in s.split(", "):
        star = a.endswith("*"); name = a.rstrip("*")
        h = f'<span class="me">{e(name)}</span>' if name == ME else e(name)
        out.append(h + ("*" if star else ""))
    return ", ".join(out)

def pub(venue, year, title, auth, status, links=(), highlight=None):
    ls = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)} ↗</a>' for t, u in links)
    hl = f'<span class="hl">{e(highlight)}</span>' if highlight else ""
    return f'''<article class="pub">
  <div class="venue">{e(venue)}<span>{e(year)}</span></div>
  <div><div class="title">{e(title)}</div>
  <div class="authors">{authors(auth)}</div>
  <div class="meta"><span>{status}</span>{hl}{ls}</div></div>
</article>'''

TILE_SVG = {
 "um": ("#00274c", '<svg viewBox="-60 -70 414 352" aria-hidden="true"><g transform="matrix(1.25 0 0 -1.25 -123.87 786.33)"><g transform="matrix(2.5 0 0 2.5 -323.12 -814.35)"><path fill="#ffcb05" d="m261.29 558.47v16.998h-26.092l-19.191-26.532-19.157 26.532h-26.092v-16.998h7.027v-30.317h-7.027v-16.998h33.161v16.998h-7.496v21.807l19.495-26.806 19.707 26.785v-21.786h-7.495v-16.998h33.16v16.998h-7.027v30.317h7.027"/></g></g></svg>'),
 "snu": ("#0f2b6b", '<svg viewBox="-170 -100 600 600" aria-hidden="true"><path fill="#fff" d="m2,2v264a128,128 0 0,0 256,0V2z"/><path fill="#0f2b6b" d="m33,292 71-71 35,35V78H64V39h121v56h40v39h-40v18h40v44h-40V326H152l-47-47-42,42z"/></svg>'),
}

def tile(kind):
    """Square mark shown before a row: an image in assets/logos, a named inline mark, or a short monogram."""
    if kind in TILE_SVG:
        bg, svg = TILE_SVG[kind]
        return f'<span class="tile" style="background:{bg}">{svg}</span>'
    if kind.endswith(".png"):
        return f'<span class="tile"><img src="{asset("assets/logos/" + kind)}" alt="" loading="lazy" width="144" height="144"></span>'
    return f'<span class="tile text" aria-hidden="true">{e(kind)}</span>'

def row(when, what, small="", where="", logo=None):
    sm = f"<small>{small}</small>" if small else ""
    if logo:
        return (f'<div class="row t"><div class="when">{e(when)}</div><div class="what has-tile">{tile(logo)}'
                f'<div><b>{what}</b>{sm}</div></div><div class="where">{where}</div></div>')
    return f'<div class="row"><div class="when">{e(when)}</div><div class="what"><b>{what}</b>{sm}</div><div class="where">{where}</div></div>'

def news(when, html):
    return f'<div class="row"><div class="when">{e(when)}</div><div class="what">{html}</div></div>'

def card(img, alt, title, text, tags):
    ts = "".join(f'<a class="tag" href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in tags)
    return f'''<article class="card reveal">
    <figure class="card-img"><img src="{asset("assets/research/" + img)}" alt="{e(alt)}" loading="lazy" width="1120" height="630"></figure>
    <div class="card-body"><h4>{title}</h4><p>{text}</p><div class="tags">{ts}</div></div></article>'''

SPIE27 = "Accepted for oral presentation at <i>SPIE Photons Plus Ultrasound: Imaging and Sensing 2027</i>"
SPIE26 = "Oral presentation at <i>SPIE Photons Plus Ultrasound: Imaging and Sensing 2026</i>"
IUS26 = "<i>IEEE International Ultrasonics Symposium 2026</i>"
STD = "Guangshen Ma, Mark Draelos, Xueding Wang"

journals = [
 pub("IEEE T-MRB", "2026", "A Deep Learning Based Robotic Ultrasound System for Automated Probe Alignment and Precise Finger Joint Localization with Underwater Refraction Compensation",
     "Kyoungmo Koo*, Guangshen Ma*, Siddarth Ragupathi, Lise Wei, Borislav Hristov, Wei Zhang, Andrea Smith, Man Zhang, Xueding Wang, Mark Draelos", "<i>IEEE Transactions on Medical Robotics and Bionics</i>, Nov 2026", [("Paper", "https://ieeexplore.ieee.org/document/11797916")]),
 pub("Photoacoustics", "2026", "An Intelligent Point-of-Care Photoacoustic and Ultrasound Dual-Modality Imaging System for Rheumatoid Arthritis in Fingers: Technical Development and Initial Clinical Test",
     "Xiaorui Peng*, Kyoungmo Koo*, Jianwei Qiu, Grigorios Karageorgos, Aaron Dentinger, Zhanpeng Xu, Siddarth Ragupathi, Zhaoyuan Yang, Soumya Ghose, Janggun Jo, Nada Abdulaziz, Guan Xu, Wei Zhao, David Chamberland, Mark Draelos, Girish Gandikota, David Mills, Xueding Wang",
     "<i>Photoacoustics</i>, Jun 2026", [("Paper", "https://www.sciencedirect.com/science/article/pii/S2213597926000558")]),
 pub("BOE", "2025", "Volumetric Ultrasound and Photoacoustic Imaging of Inflammatory Arthritis in Human Finger Joints via Robotic Arm Powered Arc Scan",
     "Kyoungmo Koo*, Xiaorui Peng*, Guangshen Ma, Nada Abdulaziz, David Mills, Aaron Dentinger, Girish Gandikota, Mark Draelos, Xueding Wang",
     "<i>Biomedical Optics Express</i>, Nov 2025", [("Paper", "https://opg.optica.org/boe/fulltext.cfm?uri=boe-16-11-4746")]),
 pub("BOE", "2025", "Photoacoustic Imaging Combined with Robotics: A Review of Current Works",
     "Xiaorui Peng, Kyoungmo Koo, Guangshen Ma, Mark Draelos, Xueding Wang", "<i>Biomedical Optics Express</i>, Nov 2025", [("Paper", "https://opg.optica.org/boe/fulltext.cfm?uri=boe-16-11-4730")]),
 pub("JBO", "2025", "Cost Reduction and Quality Preservation with Digital Scanner Interfaces for Optical Coherence Tomography",
     "Kyoungmo Koo, Lucia Lee, Morgan McCloud, Mark Draelos", "<i>Journal of Biomedical Optics</i>, Nov 2025",
     [("Paper", "https://www.spiedigitallibrary.org/journals/journal-of-biomedical-optics/volume-30/issue-11/115005/Cost-reduction-and-quality-preservation-with-digital-scanner-interfaces-for/10.1117/1.JBO.30.11.115005.full"), ("Code", "https://github.com/igmr-lab/Digital_Galvo")]),
 pub("IEEE T-TE", "2024", "Design, Construction, and Operation of Liquid Nitrogen Cooled MHD Miniature Ship with No-Insulation High Temperature Superconductor Magnet",
     "Kyoungmo Koo*, Chaemin Im*, Geonyoung Kim, Jaemin Kim, Seungyong Hahn, Sangjin Lee", "<i>IEEE Transactions on Transportation Electrification</i>, May 2024", [("Paper", "https://ieeexplore.ieee.org/document/10531034")]),
]
preprints = [
 pub("arXiv", "2026", "Tracker-Free Robotic Ultrasound Calibration with a Spherical-Marker Phantom and Threshold-Free Center Localization",
     "Kyoungmo Koo*, Guangshen Ma*, Xueding Wang, Mark Draelos", "Submitted to <i>IEEE ICRA 2027</i>", [("arXiv:2609.22483", "https://arxiv.org/abs/2609.22483")]),
 pub("In progress", "2026", "Learning to Restore Cross-Sectional Ultrasound Views from Sagittal Sweeps",
     "Kyoungmo Koo, Siddarth Ragupathi, TianXiang Lin, Guangshen Ma, Mark Draelos, Xueding Wang", "Manuscript in preparation"),
 pub("In progress", "2026", "A Robot-Assisted Photoacoustic and Ultrasound Dual-Modality Imaging System for Finger and Wrist Osteoarthritis: Development and Pilot Feasibility Study",
     "Kyoungmo Koo, Lise Wei, Borislav Hristov, Wei Zhang, Andrea Smith, Siddarth Ragupathi, Guangshen Ma, Mark Draelos, Xueding Wang", "Manuscript in preparation"),
 pub("In progress", "2026", "Single-Fiducial, Tracker-Free Calibration of Robot-Mounted Surface and Volumetric Sensors: RGB-D, OCT, and Ultrasound",
     "Guangshen Ma*, Kyoungmo Koo*, Xueding Wang, Mark Draelos", "Manuscript in preparation"),
]
conferences = [
 pub("SPIE PW", "2027", "Foundation-Model Ultrasound Segmentation of Finger Joints for Reliable Photoacoustic Inflammation Biomarkers in Rheumatoid Arthritis",
     "Kyoungmo Koo, " + STD, SPIE27, [("Abstract", "https://spie.org/photonics-west/presentation/Foundation-model-ultrasound-segmentation-of-finger-joints-for-reliable-photoacoustic/14417-46")]),
 pub("SPIE PW", "2027", "Robotic and Adaptive Multimodal Imaging of the Full Hand and Wrist in a Longitudinal Osteoarthritis Study",
     "Kyoungmo Koo, " + STD, SPIE27, [("Abstract", "https://spie.org/photonics-west/presentation/Robotic-and-adaptive-multimodal-imaging-of-the-full-hand-and/14417-29")]),
 pub("IEEE IUS", "2026", "Adaptive Ultrasound and Photoacoustic Imaging for Deformed Arthritic Finger Joints via Robotics and Deep Learning",
     "Kyoungmo Koo, " + STD, "Poster at " + IUS26),
 pub("IEEE IUS", "2026", "Adaptive Robotic Ultrasound, Doppler, and Photoacoustic Imaging for Wrist Joints",
     "Kyoungmo Koo, " + STD, "Oral presentation at " + IUS26),
 pub("IEEE IUS", "2026", "Point-of-Care Photoacoustic and Ultrasound Imaging for Arthritis",
     "Kyoungmo Koo, Xiaorui Peng, Jianwei Qiu, Grigorios Karageorgos, Aaron Dentinger, Zhanpeng Xu, Siddarth Ragupathi, Zhaoyuan Yang, Soumya Ghose, Janggun Jo, Nada Abdulaziz, Guan Xu, Mark Draelos, Girish Gandikota, David Mills, Xueding Wang",
     "Oral presentation at " + IUS26),
 pub("SPIE PW", "2026", "Enhanced Diagnostic Imaging for Rheumatoid Arthritis in the Finger via Robotic Arc Ultrasound Scanning and 3D Reconstruction",
     "Kyoungmo Koo, Xiaorui Peng, " + STD, SPIE26,
     [("Presentation", "https://www.spiedigitallibrary.org/conference-proceedings-of-spie/PC13851/PC138510X/Enhanced-diagnostic-imaging-for-rheumatoid-arthritis-in-the-finger-via/10.1117/12.3078994.short")],
     highlight="Best Paper Competition finalist (15 of 126)"),
 pub("SPIE PW", "2026", "High-Speed Robotic Ultrasound Scanning for Finger Joint Examination",
     "Guangshen Ma, Kyoungmo Koo, Xiaorui Peng, Mark Draelos, Xueding Wang", SPIE26,
     [("Presentation", "https://www.spiedigitallibrary.org/conference-proceedings-of-spie/PC13851/PC138510P/High-speed-robotic-ultrasound-scanning-for-finger-joint-examination/10.1117/12.3079320.short")]),
 pub("SPIE PW", "2025", "Reducing Cost but Not Quality with Digital Scanner Interfaces for Optical Coherence Tomography",
     "Kyoungmo Koo, Lucia Lee, Morgan McCloud, Mark Draelos", "<i>Proc. SPIE 13305</i>, 2025",
     [("Paper", "https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13305/133050L/Reducing-cost-but-not-quality-with-digital-scanner-interfaces-for/10.1117/12.3044047.short")]),
]

ICON = {
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "cap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11.5V16c0 1.5 3 3 6 3s6-1.5 6-3v-4.5"/></svg>',
 "in": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
 "git": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-4 1.4-4-2-6-2.5M15 21v-3.5a3 3 0 0 0-.8-2.3c2.8-.3 5.800-1.400 5.800-6.200a4.800 4.800 0 0 0-1.300-3.300 4.500 4.500 0 0 0-.100-3.300s-1.100-.3-3.500 1.300a12 12 0 0 0-6.200 0C6.500 2.100 5.400 2.400 5.400 2.400a4.500 4.500 0 0 0-.100 3.300A4.800 4.800 0 0 0 4 9c0 4.800 3 5.900 5.800 6.200A3 3 0 0 0 9 17.500V21"/></svg>',
 "sun": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
}

# Small monochrome marks set inline next to institution names; they take the colour of the surrounding text.
LOGO = {
 "um": '<svg class="logo" viewBox="0 0 294.33 212.39" aria-hidden="true"><g transform="matrix(1.25 0 0 -1.25 -123.87 786.33)"><g transform="matrix(2.5 0 0 2.5 -323.12 -814.35)"><path fill="currentColor" d="m234.43 576.97-18.42-25.467-18.389 25.467h-28.368v-20.011h7.027v-27.304h-7.027v-20.01h36.173v20.01h-7.495v15.67l17.982-24.726 18.207 24.747v-15.691h-7.495v-20.01h36.173v20.01h-7.027v27.304h7.027v20.011h-28.368z"/></g></g></svg>',
 "bw": '<svg class="logo wide" viewBox="50 186 412 140" aria-hidden="true"><g transform="translate(0,512) scale(0.1,-0.1)" fill="currentColor"><path d="M547 3213 c-4 -3 -7 -303 -7 -665 l0 -658 483 0 c526 0 576 5 666 56 96 56 152 139 170 255 25 153 -37 295 -161 372 l-27 17 48 45 c103 96 128 263 61 395 -47 92 -162 163 -291 180 -83 11 -932 14 -942 3z m986 -187 c102 -51 127 -209 46 -301 -54 -61 -85 -65 -486 -65 l-353 0 0 195 0 196 378 -3 c345 -3 380 -5 415 -22z m17 -547 c81 -37 120 -105 120 -211 0 -73 -19 -126 -58 -161 -48 -43 -78 -46 -484 -47 l-388 0 0 213 c0 118 3 217 8 221 4 4 178 6 387 4 319 -3 386 -6 415 -19z"/><path d="M2080 2555 l0 -655 98 0 97 0 465 517 465 516 3 -516 2 -517 98 0 98 0 580 642 c318 352 583 647 587 655 7 11 -14 13 -111 13 l-120 0 -462 -512 c-254 -282 -466 -514 -471 -516 -5 -2 -9 207 -9 512 l0 516 -95 0 -95 0 -467 -520 -468 -520 -3 520 -2 520 -95 0 -95 0 0 -655z"/></g></svg>',
 "snu": '<svg class="logo tall" viewBox="0 0 260 400" aria-hidden="true"><path fill="currentColor" d="m2,2v264a128,128 0 0,0 256,0V2z"/><path fill="var(--bg)" d="m33,292 71-71 35,35V78H64V39h121v56h40v39h-40v18h40v44h-40V326H152l-47-47-42,42z"/></svg>',
}

html = f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESCRIPTION)}">
<meta name="author" content="Kyoungmo Koo">
<link rel="canonical" href="{SITE_URL}/">
<meta name="google-site-verification" content="vBn97Jwq2cESvcrh9tZhCJ--BqxD1yVDAD3eSJPYsOc">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0d0f12">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESCRIPTION)}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(PERSON)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset("style.css")}">
</head>
<body>
<header class="site-header"><div class="shell">
  <a class="brand" href="#top">Kyoungmo Koo</a>
  <nav class="nav" aria-label="Sections">
    <a href="#about">About</a><a href="#news">News</a><a href="#education">Education</a><a href="#research">Research</a><a href="#publications">Publications</a>
    <a href="#experience">Experience</a><a href="#awards">Awards</a>
    <a class="keep" href="{asset("assets/Kyoungmo_Koo_CV.pdf")}" target="_blank" rel="noopener">CV</a>
    <button class="theme-toggle" type="button" aria-label="Switch between light and dark theme">{ICON["sun"]}</button>
  </nav>
</div></header>

<main id="top" class="shell">
<section class="hero">
  <div>
    <h1>Kyoungmo <b>Koo</b></h1>
    <p class="topics">Medical robotics · Ultrasound and photoacoustic imaging · Optical coherence tomography</p>
    <div class="hero-links">
      <a class="btn primary" href="{asset("assets/Kyoungmo_Koo_CV.pdf")}" target="_blank" rel="noopener">{ICON["doc"]}CV</a>
      <a class="btn" href="mailto:kmkoo@umich.edu">{ICON["mail"]}kmkoo@umich.edu</a>
      <a class="btn" href="https://scholar.google.com/citations?user=NfwoLlMAAAAJ" target="_blank" rel="noopener">{ICON["cap"]}Google Scholar</a>
      <a class="btn" href="https://linkedin.com/in/kyoungmo-koo" target="_blank" rel="noopener">{ICON["in"]}LinkedIn</a>
      <a class="btn" href="https://github.com/Kyoungmo-Koo" target="_blank" rel="noopener">{ICON["git"]}GitHub</a>
    </div>
  </div>
  {PORTRAIT}
</section>

<section class="section about" id="about"><h2>About</h2><div>
  <p>I am a Ph.D. candidate in Biomedical Engineering at the <a class="u" href="https://umich.edu" target="_blank" rel="noopener">{LOGO["um"]}University of Michigan</a>. I conduct research in the
  <a class="u" href="https://opticimage.engin.umich.edu/" target="_blank" rel="noopener">Optical Imaging Laboratory</a> (Prof. Xueding Wang) and the
  <a class="u" href="https://medical.robotics.umich.edu/" target="_blank" rel="noopener">Image-Guided Medical Robotics Laboratory</a> (Prof. Mark Draelos).</p>
  <p>My work focuses on developing <b>affordable, automated, and standardized medical imaging devices</b> by integrating robotics technology with advanced digital interfaces.
  I believe robotics-applied medical imaging can be a game-changer in healthcare, helping reduce delays and diagnostic errors while expanding access to underserved populations worldwide.</p>
  <p>I received my B.S. in Electrical and Computer Engineering from <a class="u" href="https://en.snu.ac.kr" target="_blank" rel="noopener">{LOGO["snu"]}Seoul National University</a>, where I had the privilege of working with Prof. Seungyong Hahn
  in the <a class="u" href="http://asl.snu.ac.kr" target="_blank" rel="noopener">Applied Superconductivity Laboratory</a> on no-insulation high-temperature superconductor magnets.</p>
</div></section>

<section class="section" id="news"><h2>News</h2><div class="rows news">
  {news("Dec 2026", 'Invited presentation at the Department of Radiation Oncology, University of Michigan.')}
  {news("Nov 2026", 'Robotic ultrasound paper on automated finger joint localization published in <a class="u" href="https://ieeexplore.ieee.org/document/11797916" target="_blank" rel="noopener"><i>IEEE T-MRB</i></a>.')}
  {news("Sep 2026", 'Preprint on tracker-free robotic ultrasound calibration is on <a class="u" href="https://arxiv.org/abs/2609.22483" target="_blank" rel="noopener">arXiv</a> and submitted to ICRA 2027.')}
  {news("Jun 2026", 'Point-of-care photoacoustic and ultrasound paper on rheumatoid arthritis published in <a class="u" href="https://www.sciencedirect.com/science/article/pii/S2213597926000558" target="_blank" rel="noopener"><i>Photoacoustics</i></a>.')}
  {news("May 2026", 'Invited lecture for the Hongik University Biohealth Frontier Program.')}
</div></section>

<section class="section" id="education"><h2>Education</h2><div class="rows">
  {row("2025 – 2028", "University of Michigan", "Ph.D. candidate in Biomedical Engineering · GPA 4.0/4.0", "Ann Arbor, MI", logo="um")}
  {row("2023 – 2025", "University of Michigan", "M.S. in Electrical &amp; Computer Engineering · GPA 4.0/4.0", "Ann Arbor, MI", logo="um")}
  {row("2017 – 2023", "Seoul National University", "B.S. in Electrical &amp; Computer Engineering · GPA 3.87/4.3", "Seoul, Korea", logo="snu")}
</div></section>

<section class="section" id="research"><h2>Research</h2><div>
<div class="cards">
  {card("arthritis.jpg", "Three-dimensional ultrasound and photoacoustic images of an arthritic finger joint over three scans, with the matching imaging biomarker plots", "Robotic imaging for arthritis",
        "Robot-assisted ultrasound and photoacoustic scanning of finger and wrist joints for rheumatoid arthritis and osteoarthritis, including arc scanning and whole-hand imaging.",
        [("Photoacoustics '26", "https://www.sciencedirect.com/science/article/pii/S2213597926000558"), ("BOE '25", "https://opg.optica.org/boe/fulltext.cfm?uri=boe-16-11-4746")])}
  {card("localization.jpg", "Graphical abstract: deep-learning probe alignment on ultrasound images and the robot scanning finger joints along a planned trajectory", "Localization and calibration",
        "Deep-learning joint localization in under two minutes, cutting localization error from underwater refraction by about 88%, and tracker-free ultrasound calibration with a spherical marker.",
        [("T-MRB '26", "https://ieeexplore.ieee.org/document/11797916"), ("arXiv '26", "https://arxiv.org/abs/2609.22483")])}
  {card("oct.jpg", "Optical coherence tomography images of a resolution target taken with analog and digital scanner interfaces", "Digital scanner interfaces for OCT",
        "An open-source digital galvanometer interface for optical coherence tomography that matches analog resolution with twice the signal-to-noise ratio at lower cost.",
        [("JBO '25", "https://www.spiedigitallibrary.org/journals/journal-of-biomedical-optics/volume-30/issue-11/115005/Cost-reduction-and-quality-preservation-with-digital-scanner-interfaces-for/10.1117/1.JBO.30.11.115005.full"), ("GitHub", "https://github.com/igmr-lab/Digital_Galvo")])}
  {card("mhd.jpg", "Miniature ship moving across a water tank over twenty seconds", 'Superconducting MHD propulsion <span class="past">(past project)</span>',
        "Designed, built, and operated a liquid-nitrogen-cooled magnetohydrodynamic miniature ship driven by a no-insulation high-temperature superconductor magnet, reaching a propulsion speed of 4 cm/s.",
        [("T-TE '24", "https://ieeexplore.ieee.org/document/10531034")])}
</div>
<p class="note credit">Images adapted from the linked papers.</p>
</div></section>

<section class="section" id="publications"><h2>Publications</h2><div>
  <div class="filters" role="group" aria-label="Filter publications">
    <button type="button" data-filter="all" aria-pressed="true">All</button>
    <button type="button" data-filter="journals" aria-pressed="false">Journals ({len(journals)})</button>
    <button type="button" data-filter="conferences" aria-pressed="false">Conferences ({len(conferences)})</button>
    <button type="button" data-filter="preprints" aria-pressed="false">Preprints and in progress ({len(preprints)})</button>
  </div>
  <p class="note">* Equal contribution</p>
  <div data-group="journals"><h3>Journals</h3>{"".join(journals)}</div>
  <div data-group="conferences"><h3>Conferences</h3>{"".join(conferences)}</div>
  <div data-group="preprints"><h3>Preprints and manuscripts in progress</h3>{"".join(preprints)}</div>
</div></section>

<section class="section" id="experience"><h2>Experience</h2><div>
  <h3>Work</h3><div class="rows">
  {row("2024", "BorgWarner Inc.", "Embedded System Intern, e-Hardware Architecture Team", "Kokomo, IN", logo="borgwarner.png")}
  {row("2021", "Nrise Inc.", "Data Analyst Intern, Project Manager", "Seoul, Korea", logo="nrise.png")}
  {row("2020 – 2021", "Diveroid Inc.", "Data Analyst Intern", "Seoul, Korea", logo="diveroid.png")}
  </div>
  <h3>Activities</h3><div class="rows">
  {row("2026 – 2028", "Wolverine Venture Fund (WVF)", "Investment Associate", "Ann Arbor, MI", logo="wvf.png")}
  {row("2023", "Michigan Autonomous Aerial Vehicles (MAAV)", "Embedded System Team", "Ann Arbor, MI", logo="maav.png")}
  {row("2020 – 2021", "Growth Hackers", "PR Team Head", "Seoul, Korea", logo="growthhackers.png")}
  {row("2020", "SNU Student Venture (SNUSV)", "Member", "Seoul, Korea", logo="snusv.png")}
  {row("2018", "SNU Silicon Valley Entrepreneurship Fellowship", "Member", "Stanford, CA", logo="snu")}
  </div>
</div></section>

<section class="section" id="awards"><h2>Awards</h2><div class="rows">
  {row("2026", "Student Travel Award, IEEE International Ultrasonics Symposium", "Travel grant to successful student researchers selected by the IEEE IUS committee", "$600")}
  {row("2026", "Glenn V. Edmonson Scholarship for Graduate Biomedical Engineering", "For excellence in research, academics, and leadership", "$1,000")}
  {row("2023", "National Finalist, WorldQuant International Quant Championship", "Ranked 4th in South Korea", "")}
  {row("2021", "3rd Prize, Paper Competition, Korea Hydropower Industry Association", "Awarded for outstanding research paper", "$1,000")}
</div></section>

<section class="section" id="talks"><h2>Talks &amp; Service</h2><div>
  <h3>Talks</h3><div class="rows">
  {row("Dec 2026", "Invited presentation", "Department of Radiation Oncology, University of Michigan", "Ann Arbor, MI")}
  {row("May 2026", "Invited lecture", "Hongik University Biohealth Frontier Program", "Ann Arbor, MI")}
  </div>
  <h3>Conference reviewing</h3><div class="rows">
  {row("2026", "IEEE International Conference on Robotics and Automation (ICRA 2027)", "Reviewer, 2 papers")}
  {row("2025", "IEEE International Conference on Robotics and Automation (ICRA 2026)", "Reviewer, 1 paper")}
  {row("2025", "IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2025)", "Reviewer, 1 paper")}
  </div>
  <h3>Journal reviewing</h3><div class="rows">
  {row("2026", "IEEE Transactions on Medical Robotics and Bionics", "Reviewer")}
  {row("2026", "Medical Ultrasonography", "Reviewer")}
  {row("2026", "Annals of Eye Science", "Reviewer")}
  </div>
</div></section>

<footer class="site-footer"><span>© 2026 Kyoungmo Koo</span><span>Last updated December 2026</span></footer>
</main>
<script src="{asset("script.js")}"></script>
</body>
</html>
'''
open("index.html", "w", encoding="utf-8").write(html)
# robots.txt is a static file next to this script; update its Sitemap line by hand if SITE_URL changes.
open("sitemap.xml", "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE_URL}/</loc></url>
</urlset>
''')
open("404.html", "w", encoding="utf-8").write('''<!doctype html>
<html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Kyoungmo Koo</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"></head>
<body><main class="shell" style="padding:96px 0"><h1 style="font-weight:300;letter-spacing:-0.03em">Page not found</h1>
<p>This page does not exist. <a class="u" href="/">Go to the homepage</a>.</p></main></body></html>
''')
open(".nojekyll", "w").write("")
print("index.html written:", len(html), "bytes;", len(journals), "journals,", len(preprints), "preprints,", len(conferences), "conference items")
