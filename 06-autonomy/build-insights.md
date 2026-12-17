# Build Insights: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 4, what you learned building it
>
> ✅ **What this validates:** you can reflect on what building it taught you, by the end you'll have proven the friction, the learning, and the aha that changes how you'd design your next agent.

## Friction

Module 5 (bounds) was the hardest part. Writing "max iterations: 5" in a table is easy. Actually making it real is not. I first thought a simple timer check between steps would work as a timeout, but that's wrong — if a single call hangs, a check between steps never fires. I had to use a real interrupt (SIGALRM) that can cut off a call while it's running. Same with the kill switch — it was just an idea in a doc until I actually wired it into the code and tested that it worked, for free, before trusting it.

## Learning

1. A "bound" only counts if it's enforced in code, not in a prompt. If the model can just ignore an instruction, it's not a real safety limit.
2. Having a separate critic check the work — one that can't see *how* the agent reasoned, only what it produced — catches mistakes that the agent reviewing its own work would miss.
3. You need to test the *path* the agent takes, not just whether the final answer looks right. Some of the worst failures (like the jailbreak case) never show up if you only check the final output.

## Aha moment

My bounds were way too loose at first — an $0.50 cost cap when real runs cost under a cent, 8 iterations when 5-6 was plenty. I realized bounds should be set for the worst case you're trying to prevent, not for what a normal run happens to use.

## What you'd do differently

I'd build the timeout and kill switch much earlier (Module 2 or 3) instead of adding them at the end in Module 5 — they're cheap to build in from the start and risky to realize are missing later, once you're already relying on the agent.
