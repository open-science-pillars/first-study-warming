# Review of the lead of EXPLORATION-1, version 3

Reviewer: agent:review (model claude-opus-5-5), the reviewer named at log line 2. I did none of this work. I read none of the author's account of it, nor W/coordinator-notes.md. My earlier reviews are REVIEW-001 and REVIEW-002 (log lines 24 and 37). Lead read: lead.json sha256 84427a446da4757891e72a31c792fe274106b99db04b20b476221757d90d80a4.

Verdict: no holes found. Every item left open in REVIEW-002 is now closed or written in, the new words match the receipts, and nothing else moved. Two small slips of wording are noted at the end. Neither changes any reading, and one of them repeats my own words in REVIEW-002.

## What I checked

The record. `check-log` passes: 39 events, fingerprint 38:0e563452.... After REVIEW-002 (line 37), the log holds one choice (CHOICE-016, line 38) and lead version 3 (line 39). No new look was run; the count is still 11 looks and 394 declared comparisons.

Nothing else moved:
- No file in looks/, receipts/ or figures/ was written after LOOK-011 (21:41:57 local).
- A diff of leads/lead-v2.md against leads/lead-v3.md shows changes only in the opening paragraph, the open explanations, two figure captions, the order section (which the tool writes), the new CHOICE-016, the plan's quantity, a new "Plain first" item and the hard cases.
- Every other number and sentence is as it was in version 2, which REVIEW-002 checked.

## Each open item of REVIEW-002

- **Hole 2, what the scan corrects for:** written in. The opening now says the shares allow for the scan of break years only, not for the 2000 to 2018 range, the 1970 start or the two sources.
- **Hole 4b, independence of the first new months:** written in as a hard case, with the 0.030 C of the 2026 months above the midpoint (LOOK-007).
- **N1, the noise conclusion:** closed.
  - The opening states the residual autocorrelation (LOOK-011).
  - It says the models fitted to this record put the change away from zero: ordinary least squares t 2.66 and 3.57 (LOOK-003), the block bootstrap ranges and ARMA(1,1) z 2.02 and 2.79 (LOOK-008). It says the change fails only under AR(1) noise with rho of 0.4 or more.
  - It explains why the bootstrap is narrower than ordinary least squares, with numbers that match LOOK-008 (0.039 to 0.199 against a half width of 0.091 about 0.121).
  - It now rests the NOAA judgement on the leave outs (t 1.27 and 1.71, LOOK-010) and on variation longer than the record, not on any rho.
  - "Moderate for NASA and moderate to weak for NOAA" is a judgement, tied to those numbers. It claims no more than they show.
- **N2, the rho choice:** closed. CHOICE-016 records rho 0.5 for both lines and the normal multiplier. It names the alternatives (each line's own 0.03 and 0.28, rho 0.3, the t quantile), says they were not run, and says the half width is slightly too narrow. It marks the rho 0.3 point as my arithmetic, not a look. The plan's quantity now matches the script.
- **N3, the worth of the check:** closed. "Plain first" says the check is expected to come out inconclusive whichever idea is true, says why waiting does not fix that, and sets out the three options for the person without choosing one. "About 0.1 C outside both lines" fits LOOK-007: 0.179 minus 0.102 is 0.077 at rho 0.65, and 0.199 minus 0.102 is 0.097 at rho 0.75.
- **N4, the cut on the largest residuals:** closed. The opening says it is not symmetric in leverage and that part of the fall in t is by construction.
- **N5, smaller points:** closed. The scan-null caption says only the block bootstrap null is drawn and that the rho 0.6 null is not. The two-lines caption says line B is drawn outside its fitting span. The known answer test now reports each verdict under both ideas. My recollection of the change point study is labelled unverified and unused.

## Noted, not holes

- "Negative at lags 2 to 6": lag 4 is 0.00 for the NOAA hinge and minus 0.00 for NASA (LOOK-011), so the residuals are negative at lags 2, 3, 5 and 6 and about zero at 4. REVIEW-002 used the same words. It changes nothing.
- "It fails only under first order noise with rho 0.4 to 0.6, above what the residuals show": this holds for NOAA. For NASA the interval excludes zero at rho 0.4 and includes it only at 0.6 (LOOK-008), as the same paragraph says earlier. And 0.4 is at the upper edge of what an estimate of 0.10 to 0.15 from 56 points allows, rather than plainly above it. The sentence leans slightly one way for NOAA and the other way for NASA; neither changes the reading.

Neither is worth a version 4 on its own. If the lead is corrected for any other reason, these two can be fixed in passing.

## Ready for a person's so what

Yes. The lead says what the record shows on the narrower question, what it does not answer (the adjusted question), how far the result depends on the years kept and on the noise model, and that the proposed check, as designed, is expected to be inconclusive. It gives the person three options. The so what belongs to the owner.
