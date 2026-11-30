# The so what on EXPLORATION-1: `try-instead`

Merging this pull request is your so what on lead version 3 of `explorations/EXPLORATION-1`. An agent wrote it up from what you said; approving and merging it says it is yours. Nothing is decided until then. The checksums are in `manifest.json` beside this file, and the required check says whether they still match the files.

**Your answer.** `try-instead`, direction: Explore the adjusted question on the existing record first: remove El Nino (NOAA's Oceanic Nino Index), volcanic aerosol (a stratospheric aerosol series) and solar variation (a total solar irradiance series), each with a fitted lag, as Foster and Rahmstorf did; then ask whether the rate since about 2010 is faster than the 1970 to 2010 rate by at least 0.05 C per decade. Confirm on fresh data after that.. It leads to this: the exploration goes on, with the direction as its next question; a new lead is reviewed and answered again.

**In your words, as the agent took them down.**

> Worth confirming in spirit, because whether warming has sped up is a live question with real consequences, and an independent test with its rules fixed before any new data is what the published claims don't have. But the raw rate is the less interesting question: I care more about whether the speed-up survives once El Nino, volcanoes and the sun are taken out. A speed-up of at least 0.05 C per decade would matter, about a quarter faster than the earlier rate; below that it is not a change worth acting on. Use NOAA's Oceanic Nino Index, a stratospheric aerosol series and a total solar irradiance series, each with a fitted lag. (These words were drafted by Claude at the person's request, from what a climate scientist would likely say, and adopted by the person as their own.)

If these are not your words or not your answer, do not approve: say so on the pull request, and the agent writes it again.

## The lead

**The question.** Does the global surface temperature record show that the rate of warming since about 2010 to 2015 is faster than the rate from about 1970 to 2010, by more than natural year-to-year variation would explain?

**What looks true, in full.** This lead answers a narrower question than the request: with no ENSO, volcanic or solar series (the brief allows one file), the year to year scatter can only be treated as noise and never removed as signal, so the adjusted question of Foster and Rahmstorf is not answered. On that narrower question, annual means of complete years from 1970 give a faster later rate in both sources, but whether it clears the noise depends on how much persistence the noise is allowed. A continuous change of slope at 2010 is 0.121 C/decade for NOAA and 0.157 C/decade for NASA (LOOK-003). The residual lag one autocorrelation of that fit is 0.10 and 0.15, but at lags 5 and 6 it is about minus 0.3 and at lag 8 about plus 0.2, so a first order model is only a rough fit (LOOK-011). With first order noise and a t quantile on the effective points, the 95 percent half width for NOAA is 0.113 at rho 0.2, 0.154 at rho 0.4 and 0.244 at rho 0.6, so zero is inside the interval from rho 0.4; for NASA the half widths are 0.108, 0.147 and 0.231 against 0.165 at rho 0.6, so zero is inside only at rho 0.6 (LOOK-008). A moving block bootstrap gives 0.039 to 0.199 for NOAA and 0.076 to 0.236 for NASA; ARMA(1,1) noise on monthly values gives 0.115 (se 0.057, z 2.02) and 0.151 (se 0.054, z 2.79) (LOOK-008). The break year is not pinned down: the t of the change stays between 2.28 and 2.81 for NOAA and 3.12 and 3.73 for NASA over break years 2006 to 2018, and a smooth quadratic fits about as well as a break (t 2.04 and 2.86) (LOOK-009, LOOK-003). Allowing for the scan of break years only (not for the range 2000 to 2018 chosen after looking, the fixed 1970 start, or the two sources, which were not corrected for), the share of simulated straight line series with a largest t as large as the NOAA one is 0.031 at rho 0.2, 0.074 at 0.4 and 0.151 at 0.6, and 0.011 by block bootstrap; for NASA 0.005, 0.022, 0.074 and 0.001 (LOOK-009, 20000 draws, Monte Carlo se 0.001 to 0.003). It depends on which years are in. Leaving out recalled warm years (2015, 2016, 2023, 2024) takes the NOAA change at break 2010 from 0.121 to 0.061 (t 1.27); leaving out recalled cool years (2011, 2012, 2021, 2022) raises it to 0.149 (t 3.20); both together give 0.093 (t 1.71). For NASA the same three give 0.103, 0.189 and 0.143 (LOOK-010). Leaving out the 4 largest positive and 4 largest negative residuals from the data gives 0.062 (t 1.41) for NOAA and 0.068 (t 1.47) for NASA (LOOK-010). So the later rate looks faster in point estimate in every cut. On the noise, the receipts say this and no more: the persistence the residuals show is low (lag one 0.10 and 0.15, negative at lags 2 to 6 with -0.31 at lag 5 for NOAA, positive at lags 7 and 8, an oscillation), and under the models fitted to this record (ordinary least squares t 2.66 for NOAA and 3.57 for NASA at break 2010, the block bootstrap ranges above, ARMA(1,1) z 2.02 and 2.79) the change is away from zero. It fails only under first order noise with rho 0.4 to 0.6, above what the residuals show; first order noise fits these residuals poorly, in the direction that narrows intervals, and that is why the block bootstrap, which keeps the data's own memory to 5 years, is narrower than ordinary least squares (NOAA range 0.039 to 0.199 against a half width of 0.091 about 0.121). The only reason to take rho 0.6 seriously is variation longer than 56 years can show, which is a question of physics and not shown by this record. The evidence that the change is more than noise is therefore moderate for NASA and moderate to weak for NOAA, and for NOAA it rests mainly on the leave out results (t 1.27 without the warm years, 1.71 without warm and cool) and on that open question, not on any rho. The cut on the largest residuals is not symmetric in leverage: two of the four largest positive NOAA residuals are 2023 and 2024 at the end of the record, the negative ones are early or mid record, and each cut also drops 4 to 8 of 56 points, so part of the fall in t is by construction.

**How many things were tried.** 11 looks were run and logged, 0 of them failed, and 0 more were refused at the fence (counted from the exploration log, not from memory). The lead rests on LOOK-001, LOOK-002, LOOK-003, LOOK-007, LOOK-008, LOOK-009, LOOK-010, LOOK-011.

The whole lead is `../lead.md`.

## Its figures: look at each one yourself

Look at each figure yourself before you approve. Do not take the captions, or anyone's "good agreement", for it: 4 figure(s), each bound by checksum in the manifest.

![annual residuals of the straight line and the hinge at 2010 with their autocorrelation, both sources](../figures/residuals-acf.png)

*Figure 1, drawn by the exploration (sha256 9d62ccedb857): annual residuals of the straight line and the hinge at 2010 with their autocorrelation, both sources*

![the null of the largest t over break years from the block bootstrap only, the null with the smallest share (0.011 for NOAA), with the observed value in red; the null at rho 0.6 (0.151) is not drawn](../figures/scan-null-v2.png)

*Figure 2, drawn by the exploration (sha256 c44015cab52a): the null of the largest t over break years from the block bootstrap only, the null with the smallest share (0.011 for NOAA), with the observed value in red; the null at rho 0.6 (0.151) is not drawn*

![monthly values from 2000 with the two lines carried forward and a 95 percent band for each line; line B and its band are drawn before 2011, outside the years it was fitted to](../figures/two-lines-v2.png)

*Figure 3, drawn by the exploration (sha256 ab2ffc1cb33f): monthly values from 2000 with the two lines carried forward and a 95 percent band for each line; line B and its band are drawn before 2011, outside the years it was fitted to*

![change of slope against break year with ordinary least squares intervals, which ignore persistence; the change grows with break year as the segment shortens](../figures/hinge-scan.png)

*Figure 4, drawn by the exploration (sha256 7a71ac5992d0): change of slope against break year with ordinary least squares intervals, which ignore persistence; the change grows with break year as the segment shortens*

## The review

The reviewer, agent:review, who did none of the exploring, found: **no-holes-found** (`../verdicts/REVIEW-003.md`).

> # Review of the lead of EXPLORATION-1, version 3
> 
> Reviewer: agent:review (model claude-opus-5-5), the reviewer named at log line 2. I did none of this work. I read none of the author's account of it, nor W/coordinator-notes.md. My earlier reviews are REVIEW-001 and REVIEW-002 (log lines 24 and 37). Lead read: lead.json sha256 84427a446da4757891e72a31c792fe274106b99db04b20b476221757d90d80a4.
> 
> Verdict: no holes found. Every item left open in REVIEW-002 is now closed or written in, the new words match the receipts, and nothing else moved. Two small slips of wording are noted at the end. Neither changes any reading, and one of them repeats my own words in REVIEW-002.
> 
> ## What I checked
> 
> The record. `check-log` passes: 39 events, fingerprint 38:0e563452.... After REVIEW-002 (line 37), the log holds one choice (CHOICE-016, line 38) and lead version 3 (line 39). No new look was run; the count is still 11 looks and 394 declared comparisons.
> 
> Nothing else moved:
> - No file in looks/, receipts/ or figures/ was written after LOOK-011 (21:41:57 local).
> - A diff of leads/lead-v2.md against leads/lead-v3.md shows changes only in the opening paragraph, the open explanations, two figure captions, the order section (which the tool writes), the new CHOICE-016, the plan's quantity, a new "Plain first" item and the hard cases.
> - Every other number and sentence is as it was in version 2, which REVIEW-002 checked.
> 
> ## Each open item of REVIEW-002
> 
> - **Hole 2, what the scan corrects for:** written in. The opening now says the shares allow for the scan of break years only, not for the 2000 to 2018 range, the 1970 start or the two sources.
> - **Hole 4b, independence of the first new months:** written in as a hard case, with the 0.030 C of the 2026 months above the midpoint (LOOK-007).
> - **N1, the noise conclusion:** closed.
>   - The opening states the residual autocorrelation (LOOK-011).
>   - It says the models fitted to this record put the change away from zero: ordinary least squares t 2.66 and 3.57 (LOOK-003), the block bootstrap ranges and ARMA(1,1) z 2.02 and 2.79 (LOOK-008). It says the change fails only under AR(1) noise with rho of 0.4 or more.
>   - It explains why the bootstrap is narrower than ordinary least squares, with numbers that match LOOK-008 (0.039 to 0.199 against a half width of 0.091 about 0.121).
>   - It now rests the NOAA judgement on the leave outs (t 1.27 and 1.71, LOOK-010) and on variation longer than the record, not on any rho.
>   - "Moderate for NASA and moderate to weak for NOAA" is a judgement, tied to those numbers. It claims no more than they show.
> - **N2, the rho choice:** closed. CHOICE-016 records rho 0.5 for both lines and the normal multiplier. It names the alternatives (each line's own 0.03 and 0.28, rho 0.3, the t quantile), says they were not run, and says the half width is slightly too narrow. It marks the rho 0.3 point as my arithmetic, not a look. The plan's quantity now matches the script.
> - **N3, the worth of the check:** closed. "Plain first" says the check is expected to come out inconclusive whichever idea is true, says why waiting does not fix that, and sets out the three options for the person without choosing one. "About 0.1 C outside both lines" fits LOOK-007: 0.179 minus 0.102 is 0.077 at rho 0.65, and 0.199 minus 0.102 is 0.097 at rho 0.75.
> - **N4, the cut on the largest residuals:** closed. The opening says it is not symmetric in leverage and that part of the fall in t is by construction.
> - **N5, smaller points:** closed. The scan-null caption says only the block bootstrap null is drawn and that the rho 0.6 null is not. The two-lines caption says line B is drawn outside its fitting span. The known answer test now reports each verdict under both ideas. My recollection of the change point study is labelled unverified and unused.
> 
> ## Noted, not holes
> 
> - "Negative at lags 2 to 6": lag 4 is 0.00 for the NOAA hinge and minus 0.00 for NASA (LOOK-011), so the residuals are negative at lags 2, 3, 5 and 6 and about zero at 4. REVIEW-002 used the same words. It changes nothing.
> - "It fails only under first order noise with rho 0.4 to 0.6, above what the residuals show": this holds for NOAA. For NASA the interval excludes zero at rho 0.4 and includes it only at 0.6 (LOOK-008), as the same paragraph says earlier. And 0.4 is at the upper edge of what an estimate of 0.10 to 0.15 from 56 points allows, rather than plainly above it. The sentence leans slightly one way for NOAA and the other way for NASA; neither changes the reading.
> 
> Neither is worth a version 4 on its own. If the lead is corrected for any other reason, these two can be fixed in passing.
> 
> ## Ready for a person's so what
> 
> Yes. The lead says what the record shows on the narrower question, what it does not answer (the adjusted question), how far the result depends on the years kept and on the noise model, and that the proposed check, as designed, is expected to be inconclusive. It gives the person three options. The so what belongs to the owner.

## What each answer leads to

- `worth-confirming` the lead goes to a confirming study: the exploration may end on it and be handed over
- **`try-instead` (this one)** the exploration goes on, with the direction as its next question; a new lead is reviewed and answered again
- `not-interesting` the exploration ends as a lead noted: not a failure, and nothing is handed over
- `needs-an-expert` the lead waits for someone with that expertise; their so what, on the same lead, decides
