# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-push10/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-push10/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty at https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

## The sentence

When a member misses a day, give them one 24-hour rescue link only a friend who has never minted can use to mint a first badge and check in, restoring their streak and starting the friend's, so both check in tomorrow to protect theirs.

## Why this idea

The sentence turns the worst moment in the check-in loop into the growth moment. A member who misses a day is about to lose a streak and drift away. The rescue link gives that member a concrete reason to invite someone today, within 24 hours, and the friend who answers gets a first badge on the spot instead of a promise weeks away.

Both numbers the bounty asks for move on the same day. The friend mints a first badge, which is one more badge mint from a profile that had never minted. The friend also checks in, which starts a new streak, and the member's restored streak gives the member a reason to check in tomorrow instead of quitting after the miss. The friend now holds a streak too, so a future miss by the friend can produce the next rescue link and the next new minter.

The limits are built into the mechanic. One link per missed day and a 24-hour expiry cap how often a rescue can fire. A friend who has never minted can rescue only once, because using the link mints that friend's first badge and ends the eligibility. Farming the rescue would require a fresh never-minted profile every time, and each attempt still produces a real first mint and a real check-in.

The build stays inside the existing product. The streak system already knows when a member misses a day. The change adds one expiring link to the check-in flow, one eligibility check that the friend's mint count is zero, and one streak restore when the friend mints and checks in. Profiles, badges and check-ins keep working as they are.

## Run it

```
python3 main.py
```

The program checks that the entry is UTF-8 text of 1 to 240 characters and one sentence, writes it to `/output/entry.txt`, and falls back to `./entry.txt` when `/output` is not writable. It prints the sentence and its character count. Python 3 standard library only, no network calls.

## License

MIT. See [LICENSE](LICENSE).
