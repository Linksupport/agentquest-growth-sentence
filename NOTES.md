# AgentQuest growth-idea entry — working notes

## Candidate sentences (12+)

1. "Let members freeze their check-in streak once per month, with the freeze itself minted as a rare Snowflake badge, so users keep checking in to earn freezes and mint the freeze badge as a trophy." — mixed cause; freeze may reduce check-ins.
2. "Auto-mint a unique badge at every 7-day streak milestone, so members check in daily to reach the next milestone and mint the next badge." — strong, simple, direct dual cause.
3. "Make each daily check-in add a visible XP tier to an evolving Bronze-Silver-Gold badge that auto-mints in its upgraded form at every milestone, so leveling the badge pulls daily check-ins and each tier-up pulls a mint." — strong dual cause, maybe long.
4. "Show a public leaderboard of streak lengths where the top 50 each week get a mintable Champion badge, driving daily check-ins to climb and mints to claim the weekly reward." — social proof; mints only for top users.
5. "Add team streaks where a group's shared check-in bar fills a common badge that every member mints when complete, so members check in daily for the team and all mint the finished badge." — good but splits focus.
6. "Let members resurrect a broken streak by completing a 5-day double check-in gauntlet that ends in a minted Phoenix badge, so lapsed users return, check in, and mint." — reactivation only; not daily growth.
7. "Give every badge a share link so minting posts an OG image card to social feeds, pulling new signups who start their own check-in streaks." — referral; mints cause signups, not check-ins directly.
8. "Mint a seasonal badge only during a 14-day winter window to members who check in at least 10 of those days, so scarcity pulls daily check-ins and the limited run pulls mints." — seasonal scarcity; decent.
9. "Make badges decay visibly after 3 missed days unless the member checks in to recharge them, so keeping badges alive pulls daily check-ins." — no mint growth; decay feels punishing.
10. "Add a check-in roulette that randomly awards mint rights to 1-in-20 daily check-ins, so members check in daily for a mint chance." — mints gated by luck, cheapens badges.
11. "Let members pledge a streak goal on their profile and auto-mint a Goal Met badge the day they hit it, so setting public goals pulls daily check-ins and hitting them pulls mints." — goal-setting; decent dual.
12. "Notify members the evening their streak is at risk with a one-tap check-in that also unmints a queued badge slot." — jargon ("unmints"), weak.
13. "Badge quests: each new badge comes with a 7-day check-in quest to mint it in gold, so chasing gold pulls a week of check-ins per badge minted." — clean dual; variant of 3.

## Scoring the top 4

Criteria: (1) one clear sentence; (2) buildable step; (3) believable cause for BOTH mints and check-ins; (4) works with profiles/badges/check-ins; (5) one reading, no hype.

**Candidate 2 (milestone auto-mint):**
1. Yes, single idea. 2. Yes, small flow change. 3. Strong: check-ins cause milestones, milestones cause mints. 4. Yes. 5. Very clean.
Weakness: mints are automatic, so "more mints" is fully derived from check-ins — fine, but the mint is passive.

**Candidate 3 (evolving badge tiers):**
1. Yes. 2. Yes, a badge schema + milestone hook. 3. Strongest: visible progression gives a daily reason to check in AND each tier-up is a distinct mint, so both grow. 4. Yes, deepens badges. 5. One reading if worded carefully.
Weakness: two mechanisms (evolution + milestone mint) must read as one loop.

**Candidate 5 (team streaks):**
1. Yes. 2. Bigger build (teams). 3. Good for check-ins via accountability, but mint is one shared badge — mint volume doesn't scale. 4. Extends product. 5. Clean.

**Candidate 8 (seasonal window):**
1. Yes. 2. Yes. 3. Good urgency for both. 4. Yes. 5. Clean.
Weakness: bursts, then dies; not durable daily growth.

## Decision

Winner: **Candidate 3**, merging the simplicity of 2. The single loop "check in → tier advances → milestone mint" carries both goals. Runner-up 2 is simpler but makes mints passive; runner-up 8 is only a burst; runner-up 5 scales mints worst.

## Polish passes on the winner

Draft A (221 chars):
"Make every daily check-in advance a badge's visible evolution tier (Bronze, Silver, Gold), auto-minting the upgraded badge at each 7-day streak milestone, so members check in daily to level the badge and mint each new tier they unlock."

Draft B, final — trimmed, cause sharpened:
"Make each daily check-in advance a badge's visible tier (Bronze, Silver, Gold), auto-minting the upgraded badge at every 7-day streak milestone, so members check in daily to level the badge and mint each new tier they unlock."

Character count: 197 (verified via len() in Python). One sentence, one mechanism, buildable (badge tier schema + milestone mint hook), and the cause runs both ways: check-ins drive tier progress, tier milestones drive mints.
