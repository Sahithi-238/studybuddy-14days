# Day 08: stuff vs map-reduce

## Web, stuff (2.3 s)

**Résumé – Key Take‑aways**

- **What it is**  
  - A concise document (usually 1–2 pages) that lists a job seeker’s background, skills, and achievements.  
  - Often the first item a recruiter sees, alongside a cover letter and application.

- **Terminology & Geography**  
  - In the U.S. & U.K. it’s called a résumé; in many other regions a *curriculum vitae* (CV) is used for the same purpose.  
  - CVs differ by country: some include personal data (photo, gender, marital status) while others do not.

- **Historical evolution**  
  - Originated in the 15th c. (Da Vinci’s letter to Sforza).  
  - 19th–early 20th c.: included personal details (height, religion).  
  - 1950s: mandatory, added hobbies/interests.  
  - 1970s: professional formatting began.  
  - 2000s: internet & social media (LinkedIn, YouTube) accelerated digital, multimedia, and video résumés.

- **Modern purpose**  
  - Acts as a *marketing tool* tailored to each job posting.  
  - Uses keywords, action verbs, and often a “master résumé” that lists all experience for future tailoring.

- **Common formats**  
  1. **Reverse chronological** – lists most recent work first; best for continuous employment.  
  2. **Functional** – emphasizes skills over job titles; useful for career changers or gaps.  
  3. **Hybrid/combination** – blends the above; highlights strengths first, then experience.  
  4. **Blind résumé** – removes identifying info to reduce bias.  
  5. **Infographic / video** – multimedia formats popular in creative fields but may be ignored by traditional HR workflows.

- **Applicant Tracking Systems (ATS)**  
  - ~85 % of employers use ATS; they scan for keywords, skills, and structured data.  
  - Best practices: use standard fonts (Arial, Calibri, etc.), avoid tables/graphics, include full spell‑outs of acronyms, keep file format simple (Word or PDF).  
  - AI tools can test ATS compatibility, but content must be edited to avoid repetitive, generic phrasing.

- **Digital presence**  
  - Online résumés (HTML, LinkedIn, personal websites) are now standard, especially for roles that value multimedia portfolios.

- **Key take‑away for job seekers**  
  - Tailor each résumé to the specific job and industry.  
  - Keep it concise, keyword‑rich, and ATS‑friendly.  
  - Maintain a master résumé for quick customization.  
  - Consider blind résumé formats if you’re in a context that values diversity and inclusion.

## PDF, map-reduce (27.7 s)

**Resume Writing Guide – Quick‑Reference Summary**

- **Purpose**  
  - Treat the résumé as a marketing tool that links your education, experience, and measurable achievements to the target job.

- **Core Sections (in order)**  
  1. **Header** – Name, phone, email, city/state/zip; add portfolio/LinkedIn if relevant.  
  2. **Education** – Degree, major, university; optional GPA, certificates, study‑abroad.  
  3. **Experience** – Internships, jobs, volunteer, temp roles; focus on accomplishments, skills, and projects, not generic duties.  
  4. **Optional Add‑Ons** – Academic projects, honors/awards, leadership/community involvement, technical/industry skills.

- **Skills Categories (examples)**  
  - *Software*: MS Office, Adobe Suite, HTML, AVID, WordPress.  
  - *Film/Video*: Script coverage, location scouting, camera work.  
  - *Business*: Sales, marketing, budgeting.  
  - *Languages*: Spanish, Japanese, French, ASL.  
  - *Writing & Research*: AP style, SPSS, LexisNexis, Mintel, Factiva.  
  - *Media & Social*: Google Ads, Hootsuite, Instagram, Twitter, Facebook, LinkedIn, Snapchat.

- **Quick Tips**  
  - Keep to **1 page**; font 10‑12 (name 12‑18).  
  - Use **strong action verbs**; avoid first‑person pronouns.  
  - Highlight **accomplishments, skills, projects**.  
  - List experiences in **reverse chronological order**.  
  - Proofread, ensure consistent formatting, **convert to PDF** before submitting.

- **Action Verbs (sample)**  
  Delegated, Solved, Built, Participated, Oversaw, Edited, Summarized, Created, Drafted, Implemented, etc.

- **Support**  
  - Career Advisors available via STAR, phone, or walk‑in.

- **Key Takeaways**  
  - **Format first**: Convert to PDF to preserve layout.  
  - **Powerful language**: Use action verbs to clearly convey accomplishments.

- **Key Highlights (example résumé)**  
  - **Contact**: Austin, TX | imalonghorn@gmail.com | 512‑123‑4567 | imalonghorn.com  
  - **Education**: B.S. Advertising (UT Austin, 2016); Minor in Business Foundations; International Marketing & Advanced Spanish (Barcelona, 2014).  
  - **Experience**:  
    - Account Management Intern, UPROAR! @ DDB Worldwide (NY) – client support, research decks, documentation.  
    - Ideation Participant, The Launch Point Innovation Group – product innovation for Dave & Busters.  
  - **Academic Projects**: Media plans for Danny Ray’s Music & Tomlinson’s Pets (market research, KPI budgeting, media flight).  
  - **Additional Roles**: Social Media Editor (Austin), Front Desk Associate (Moody College Career Services), Entertainment Committee (Texas Thon – $100k+ fundraising).  
  - **Core Skills**: MS Office, Hootsuite, WordPress; SWOT, LexisNexis, Mintel, Factiva; Twitter, Facebook, LinkedIn, Snapchat; Fluent Spanish.

## Comparison
- More complete: The web (stuff) summary covers more themes (history, formats, ATS). The PDF (map-reduce) summary has more fine detail, including items from the sample resume.
- Faster: Stuff, 2.3 s against 27.7 s for map-reduce.
- Why: Stuff makes one model call. Map-reduce summarises each chunk and then combines the results, so it makes several calls and may wait on rate limits.
- Note: The sources are different, so this is not a like-for-like test. The PDF is only 2 pages, so stuff would have been enough for it.
