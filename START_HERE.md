# AI Hospitality Scorecard: read this first

You never need to edit code. You only do 3 things: paste keys, run 2 commands, upload to GitHub.

## 0. Check your computer
Open a terminal (Windows: search "Command Prompt"). Type `python --version`. You need Python 3.8 or newer (python.org, free).

## 1. Get free keys (no card, no payment)
| Provider | Where | Key looks like |
|---|---|---|
| Groq (needed, also the judge) | console.groq.com | gsk_... |
| Google Gemini (optional) | aistudio.google.com | AIza... |
| OpenRouter (optional) | openrouter.ai | sk-or-... |
If any site asks for a card, stop and skip that provider.

## 2. Paste keys: the ONLY place keys ever go
1. In this folder, copy `.env.example` and rename the copy to exactly `.env`.
2. Open `.env` in Notepad. Replace each `PASTE_YOUR_..._HERE` with your real key. No quotes, no spaces.
3. A line you leave as PASTE_... is simply skipped.
Keys go in `.env` (on your computer) and later in GitHub Secrets (step 5). Nowhere else: not in code, not in chat, not in screenshots.

## 3. Test everything offline (free, no keys needed)
`python selftest.py` should end with SELFTEST PASSED.

## 4. Real run
`python run_eval.py` (takes about 10-20 minutes because it waits between calls to respect free limits)
Then `python -m http.server` and open http://localhost:8000 to see your leaderboard.
If a model shows errors, its free model name probably changed: edit the MODELS list at the top of run_eval.py, or paste me the message.

## 5. Put it online (free)
1. Turn on 2-step login for your GitHub account.
2. Run `python check_secrets.py`. It must say OK.
3. Create a PUBLIC GitHub repo and upload this folder. Do not upload `.env` (the .gitignore blocks it).
4. Repo Settings > Secrets and variables > Actions > New repository secret. Make secrets named exactly GROQ_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY, each holding the real key.
5. Settings > Pages > deploy from branch main, folder root. Your site appears at https://YOURNAME.github.io/REPONAME
6. Actions tab > weekly-eval > Run workflow, to test the automation once.
7. Settings > Code security: turn on secret scanning and push protection (free for public repos).

## 6. Make it credible (this is what impresses people)
1. `python agreement.py make`, open labels.csv, read each answer and type y or n in the last column for about 30 rows, then `python agreement.py score`. The site then shows how often the judge agrees with a human.
2. Add your own tests from Elivaas experience to tests.json (copy an existing entry).
3. Fill `audit_template.csv` by hand for 3 real travel apps. Only use them normally, a few questions each, and obey their terms.
4. Use `drafts.md` for your resume, case study, and emails.

## If a key leaks
Go to that provider's dashboard, delete the key, make a new one, update `.env` and GitHub Secrets. Free keys cost nothing, but revoke anyway.

## Honest limits
Free model names and limits change. 58 tests is small, so call scores indicative. The AI judge can be wrong, which is why you publish its agreement with your own labels. The judge model also grades its own family of models, which can bias results, so say so on the site.
