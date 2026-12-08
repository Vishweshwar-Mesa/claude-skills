# Project context
Creator: Vishweshwar Gupta Komaravelli. Feedback: GitHub Issues on this repo.
Purpose: a maintained collection of Claude skills, each with a doc page (why, how, files, tests), a README and an install zip.
State (2026-12-08): 5 skills. Owner profile blocks in each SKILL.md hold placeholders: edit them before use.
Next: first real update through publish_to_repo.py. Repo is public with the course's OK (confirmed by the creator 2026-12-08). Bot task templates live in bots/mondae/tasks with placeholders from bots/mondae/config.example.json.

Layout: skills/<name> (source), dist/ (install zips), docs/<name>/ (generated docs), bots/<name>/ (bot docs), agents/<name>/ (none yet). Added bots/mondae 2026-12-08.

Add a thing: `publish_to_repo.py . <folder> <spec> --kind skill|bot|agent`, or `--new bot|agent <name>`. Templates in bots/_template and agents/_template.
