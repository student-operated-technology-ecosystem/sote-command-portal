# Approved public knowledge

Only reviewed, public-safe Markdown articles belong here. Never commit drafts, student data, credentials, private infrastructure or instructor-only answers to this public repository, including branches and pull requests.

Authors use Knowledge Studio to export a draft and deliver it through an approved private channel. A reviewer validates facts, sources, classification and completeness, changes **Status:** Draft to **Status:** Approved, then proposes the public-safe file through a pull request. Preserve the KA ID and filename. Faculty approval is required before merge. Verify branch protection and reviewer permissions before onboarding.

F1 articles must carry **Domain:** F1 Race Control and **Environment:** Fictional simulation. Other domains: ACE Operations, Technician Field Guide, SOTE Infrastructure (public-safe). Article metadata uses bold labels, including ID, Domain, Environment, Type, Status, Owner and Review date. Never treat simulated policies as actual CCAC policies.

The catalog integration is a separate implementation step. Until it is tested, publication does not guarantee portal discoverability.

## Catalog generation
After adding or revising an approved article, the reviewer runs `python3 scripts/build-approved-catalog.py` from the repository root and includes the generated catalog.json in the pull request. The validation workflow checks that the committed catalog matches the articles. Authors never edit the index. This is reviewer-assisted publication, not fully automatic publishing. A failed check blocks readiness; configure required checks and branch protection before launch.
