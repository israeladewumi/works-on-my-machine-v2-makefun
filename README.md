# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/israeladewumi/works-on-my-machine-v2-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/israeladewumi/works-on-my-machine-v2-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Bounty: https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

## What this is

An entry for make.fun's "It Works on My Machine: One Line Excuse" bounty.
The task: one line, at most 200 characters, the excuse that comes right
after "it works on my machine" when it very clearly does not work anywhere
else. Lines are compared two at a time on humour, specificity and
relatability.

The entry program, `main.py`, writes the line to `/output/entry.txt`,
which is what the harness reads and the gate checks (UTF-8, 1–200
characters, not only white space).

## The line

> It works because I have been logged in since January; at 9:01 Maya logged out, tried to log back in, and found our login page was decorative.

141 characters. The unbroken login since January is the exact thing that
differed between the author's machine and everyone else's; 9:01 and Maya
give the failure an exact hour and an exact person; and the closing turn,
that the login page was decorative, reframes months of green local tests
as never having tested the front door at all, which is the excuse every
developer has reached for after staying logged in through every deploy.

## How the line was chosen

This is the second-round challenger. The first-round entry, a
double-click excuse, finished round 1 at rank 356 of 2,848 (61.62%),
with env-var and localhost confessions clustered at the same level, so
the mechanism did not separate. Ten challengers across distinct
mechanisms (a Sydney date flip, a cached March build, a demo undone by
a self-update, Node 18 against Node 20, lazy test users meeting an
apostrophe, a Mac filesystem forgiving what Linux would not, a 512MB
container meeting a report, a leap-day birthday job, an unbroken login,
and an emoji in a surname) were scored in two independent blind passes
against the standing line and three archetypes (an env-var confession,
the plain cache joke, the plain demo-gods shrug). The winning line beat
the standing line in both passes (18.0 vs 16.0, then 18.0 vs 15.0, out
of 20) and the best archetype by 4.0 and 4.5 points, clearing the swap
gate that requires a challenger to win on both a first read and a fresh
read before it may replace a standing entry.

## Running it locally

You need Python 3. From this directory:

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line against the gate before writing it,
character count, single line, not only white space, encodable as UTF-8,
and writes exactly the gated bytes, with no trailing newline, so every
run produces a byte-identical file. It reads no input, uses no network
and needs no secrets; everything it runs is in this repository.

## Licence

MIT — see LICENSE.
