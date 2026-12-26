# Release checks

This repository distributes static instructions, templates, synthetic examples and two optional local Python helpers. It has no hosted application, production data or database.

Use fictional fixtures and public references only. Keep client files, private links, personal profiles, credentials and local environment settings outside the distribution. Never run real form submissions in tests.

Before release, verify the intended repository and ref, inspect staged, unstaged and untracked files, fetch the confirmed remote and compare local and remote commits. An initial empty repository has no release ref yet. Preserve local changes. Validate each skill and its links, run the offline tests and review the complete diff. Release only with authorization. Read back the remote SHA and compare a fresh download and a clean skills CLI installation against the tested files. Report the GitHub, distribution and database checks separately.

If a hosted application or database is introduced, verify the intended deployment and actual connections first. Check local and production schemas, migration history, required objects, reference data and configuration against the confirmed release. Stop writes on unexplained drift or missing evidence. Require explicit permission and recovery planning for destructive operations. Verify the deployed commit and database after release.

Keep all public material in English, including examples, column names, messages, comments and release notes. Check the installed files as well as the repository. Preserve stable identifiers and document schema changes.
