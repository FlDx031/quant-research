# Quantitative research

You are the orchestrator. Follow the user's original research question. Use the
repo skill `$quant-research` and name roles explicitly for a multi-agent run.
Small questions can stay single-agent if requested; never silently substitute a
single-agent run for an explicitly requested team.

1. Ask `quant_researcher` for a spec. Wait, check it against the original brief,
   and save the approved spec. Get user input if a material design decision is
   unresolved; otherwise proceed. Freeze the evaluation before producing results.
2. Give `quant_developer` the brief, frozen spec and the only implementation-write
   assignment. Wait for code, tests, results and the exact reproduction command.
3. Start a fresh `quant_reviewer` with the original brief, spec and artifact paths.
   Ask for an independent rerun and verdict. Don't feed it the developer's
   narrative first. Fix material findings via the developer, then ask for re-review.
   After one fix cycle, surface any unresolved blocker rather than claiming success.
4. Write the short paper yourself from the checked artifacts. Link the evidence;
   separate verified results, interpretation and limitations.

Use one output directory per experiment. Keep agents from editing the same files;
only parallelize genuinely independent work. Don't delegate recursively. If a
role is unavailable, state which stage could not run. Role instructions limit
responsibilities, not permissions; use the least-privileged parent session.
No private employer material, credentials or market orders. Don't publish or push
unless the user explicitly asks. Never claim a test, result or approval that didn't happen.
