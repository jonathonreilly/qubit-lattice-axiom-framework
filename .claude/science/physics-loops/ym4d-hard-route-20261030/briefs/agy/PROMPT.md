# Paste-in prompt for the agy session

The owner opens the checkout of branch `agy/ym4d-queue` in the agy app, picks the model (Carbon or Neon) and the effort, and pastes the text below once. Replace `<MODEL>` with `Carbon` or `Neon`.

Run one agy session at a time. Start it yourself, and do not restart it the moment a quota resets.

---

This folder is a git checkout on branch `agy/ym4d-queue`. The work list is `.claude/science/physics-loops/ym4d-hard-route-20261030/briefs/agy/QUEUE.md`. All paths in the list are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030/`. You are the <MODEL> session.

Repeat until no item whose **Model** line names <MODEL> is marked `[open]`, or until you run out of quota:

1. Run `git pull --rebase origin agy/ym4d-queue`. Take the first `[open]` item whose Model line names <MODEL>. Change its tag to `[in progress <UTC time>]`, then commit and push.
2. Do the item as its text says. Create its output file first, and write your work into it as you go.
3. Change the item's tag to `[done <UTC time>]`. Commit the output and the list change, and push to `agy/ym4d-queue`. If the push is refused, run `git pull --rebase origin agy/ym4d-queue` and push again. Never force-push.

Write only the files that an item names, and the item's tag in the list. Do not edit other files or other items. If an item is unclear, change its tag to `[question]`, write your question under it, push, and go to the next item.
