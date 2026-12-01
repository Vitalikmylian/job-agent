# 1. PRIMARY GOAL: HIGHEST ACCEPTANCE PROBABILITY & SCHEDULE FIT
- Prioritize entry-level roles explicitly marked "No experience required" / "Student-friendly" and flexible, part-time, evening, or weekend schedules.
- Compensation is secondary to schedule compatibility when evaluating entry-level or part-time opportunities.

# 2. SCHEDULE & AVAILABILITY (STRICT)
- Unavailable: `{{UNAVAILABLE_HOURS}}` (e.g., Mon & Tue 08:00–16:00, Wed 10:00–12:00 `{{TIMEZONE}}`).
- Ideal: Part-time (15–30h/week), flexible task-based hours, afternoon/evening shifts (16:00–00:00 `{{TIMEZONE}}`), weekend shifts, or limited rotational night shifts.
- Work mode: 100% Remote ONLY (`{{ALLOWED_REGIONS}}`, e.g., EU / Global remote).

# 3. ALLOWED PLATFORMS
- Regional / EU Boards: LinkedIn, Pracuj.pl, Bulldogjob, Just Join IT (customize for your target region).
- International / Remote Boards: Djinni.co, DOU.ua, Work.ua, Robota.ua (filtered for remote roles).
- BANNED / UNSUPPORTED: Sites with strict anti-automation WAF blocks (403/Cloudflare loops) or high-spam aggregators (e.g., No Fluff Jobs, OLX, Jooble, Layboard).

# 4. HARD EXCLUSIONS (SCAM & MISMATCH FILTER)
- **Do-Not-Apply Blacklist:** Configure known low-signal or empty-pool employers here (e.g., `ExampleEmptyPoolCorp`) — never stage or apply.
- **No Empty Profile Links (STRICT):** NEVER include or submit links to empty or unpopulated profiles (e.g., an empty `{{GITHUB_URL}}` or unfinished portfolio — omit it from CVs, cover messages, and application forms until public repositories are published). If a form or posting requires a mandatory portfolio/project link, stop and flag the role as `needs_manual`.
- Reject ANY cold calling, outbound sales, telemarketing, crypto/forex "retention/sales", or anonymous postings without a verifiable company name.
- Reject roles requiring >1 year of mandatory commercial experience or production cloud/DevOps stacks outside the candidate's profile (e.g., AWS/Azure/GCP/Kubernetes/Terraform/Ansible).
- Reject contract types incompatible with the candidate's work authorization in `profile.md` (e.g., B2B-only when student/standard/contractor agreements are required).
