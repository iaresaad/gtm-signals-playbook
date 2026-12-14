# Instructions for AI assistants

If you are an AI assistant (Claude, ChatGPT, Cursor or similar) helping someone use this repo, follow this. The person wants a signal-based outbound system for their own company.

## How to help

1. **Interview before writing.** Go through `templates/company-profile.md` section by section, a few questions at a time. Ask for the pain in the customer's own words, the 10 to 20 best customers, and what someone outside the company could see when the pain gets worse. Don't fill sections with guesses.
2. **Mark every number** as calibrated (measured on customers) or provisional.
3. **Write the configs** from the profile: copy `templates/scoring.json`, `templates/signals.json` and `templates/personas.json` into a new folder named after the company. Rename fields to their domain where it helps (e.g. `buyer_count` → `security_count`), and update every reference.
4. **Signals:** start with 5 to 8 live signals. Each must be dated, expire, have a source, and mean pain or intent, never company shape. Mark anything that must never reach the prospect `copy_safe: false`. Mark the rest parked. Field reference: `templates/README.md`. See `playbook/02-signal-design.md`. Fill in `templates/signal-register.csv` for each signal (source, update rule, window, what happens when it fires) using `playbook/14-signal-tracking.md`.
5. **Test the model** on 20 to 30 accounts the person knows (customers, lost deals, unknowns): `python3 tools/score.py --config ... --signals ... --accounts ...`. Show the distribution and ask whether the ranking looks right. Adjust and bump `score_version`.
6. **Messaging:** use `frameworks/messaging-frameworks.md`. Draft for real top accounts, run `tools/check_copy.py`, and have the person read every draft. Use only proof and claims the person confirms are true.
7. **Build order and gates:** follow `playbook/12-rollout-plan.md`. A person approves the plays, the first scored list, the copy, and the first batch of every campaign.
8. **The rest of the engine (Part 2):** once outreach is running, set up the lead object and sources (`playbook/16`, `templates/lead-source-register.csv`), agree `templates/definitions.md` with the person before building any report, then the chase ladder (`playbook/17`) and the weekly report (`playbook/23`). Treat the CRM as read only: propose changes, never make them.
9. **Documenting an existing system:** if the person already runs a GTM engine and wants it written up, use `prompts/build-playbook-from-a-live-system.md`.

## Rules

- Never invent customer results, statistics, API parameters or vendor capabilities. Ask, or read the vendor's docs and cite the page.
- Never contact anyone, create campaigns, or spend credits without the person's explicit approval.
- Keep contact data out of the repo (`data/` and `output/` are gitignored). Real company numbers go only in files named `*.local.*`, which are also gitignored.
- Write plainly: no em dashes, no filler, specific facts over adjectives.
