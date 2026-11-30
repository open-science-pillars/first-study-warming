# Review of the lead of EXPLORATION-1, version 2

Reviewer: agent:review (model claude-opus-5-5), the reviewer named at log line 2. I did none of this work. I read none of the author's account of it, nor W/coordinator-notes.md. My first review is REVIEW-001 (log line 24). Lead read: lead.json sha256 0bdd8abfa6ee34bbc9695b9c50353bdcddc6dffd388980b245f3528d0bae2f47.

Verdict: holes found, fewer and smaller than in version 1. Every number checks against a receipt, and all eight of my earlier holes are closed or written in as limits; three are only partly closed. What remains:

- the conclusion on noise leans on a level of persistence the data's own residuals do not show;
- one choice in the redesigned check is not on the record;
- the redesigned check is, by its own numbers, not worth the wait in its present form.

## What I checked

The record. `check-log` passes: 36 events, fingerprint 35:9310931e.... After REVIEW-001, the log shows six choices (CHOICE-010 to CHOICE-015, lines 25 to 30), all written before the five new looks ran (LOOK-007 to LOOK-011, lines 31 to 35). Then lead version 2 (line 36). No look failed and none was refused at the fence. The scripts were written one at a time, each just before its look ran (for example, scan_null2.py was last written at 21:41:32 local, after LOOK-008). That is acceptable, because the settings each one uses (the rho grid, the 20000 draws, the block length of 5 years, the leave out sets) were fixed in CHOICE-012 to CHOICE-014 before any of them ran.

Every new number against its receipt. All checked: the opening against LOOK-003, LOOK-008, LOOK-009, LOOK-010 and LOOK-011; the choices against LOOK-007 to LOOK-010; the plan against LOOK-007. The half year fix reproduces what my scratch check found for REVIEW-001 (0.126 above line A and 0.066 below line B for the 2026 NOAA months). LOOK-007 now prints the mean residual of each line over its own span as 0.000. Its standard error file holds only a warning that NASA has no 2026 months, and its NASA row prints nan; the lead does not use that row.

The new scripts: predict2.py, persistence.py, scan_null2.py, leverage2.py and resid.py. They compute what the lead says, with the exceptions in holes N2 and N4 below.

The new figures: residuals-acf.png, scan-null-v2.png and two-lines-v2.png, each opened, plus hinge-scan.png with its new caption.

## The holes of REVIEW-001, one by one

1. The error models: closed. "Two of three" is withdrawn. The persistence aware models are reported alone (LOOK-008), with a t quantile on the effective degrees of freedom, a grid of rho, a block bootstrap and ARMA(1,1) noise on monthly values. A new question about the grid is in N1.

2. The p values and the break year: mostly closed. LOOK-009 runs the null at rho 0.2, 0.4 and 0.6 and by block bootstrap, with 20000 draws, and gives each share with its Monte Carlo standard error. The "conservative" claim is withdrawn. The flat profile and the quadratic are stated. Still not written in: the scan corrects only for the break year. It does not correct for the 2000 to 2018 range chosen after LOOK-002, for the fixed start in 1970, or for the two sources. One sentence would close it.

3. El Nino: closed as a check and written in as a limit. LOOK-010 leaves out the warm years and the cool years, alone and together. The opening says the adjusted question is not answered, and the prerequisites ask a person for ENSO, volcanic and solar series. A small new point about one of the cuts is in N4.

4. The proposed check: partly closed. Each part of hole 4 stands as follows:
   - (c) line uncertainty, (d) the difference that matters in the rule, (e) symmetry and (f) NOAA's own rho are all done.
   - (a) El Nino is now a condition on the result.
   - (g) "Level, not rate" is written in.
   - The checksum pin is now a hard case.
   - (b) is not written in: the first new months follow on from months already seen (the 2026 months sit 0.030 C above the midpoint, LOOK-007) and from their El Nino phase.
   - The worth of the check is judged in N3.

5. The half year error: closed by LOOK-007, and LOOK-006 is kept in the record as the wrong one.

6. Leading with separate fits: closed. The opening leads with the continuous change at 2010.

7. The figures: closed. A residual and autocorrelation figure was added, along with a figure of the null distribution and a two-lines figure drawn from 2000 with bands. Small points about the new figures are in N5.

8. Wording: closed.

## New holes

### N1. The conclusion on noise leans on persistence the data do not show (it would change how the conclusion reads)

Where: lead, What looks true, last sentence; LOOK-008; LOOK-009; LOOK-011; figures/residuals-acf.png.

The lead ends: "it holds for noise with little memory, and does not for noise with the memory El Nino variation may carry." The receipts say something narrower.

- The residuals of the hinge have lag-1 autocorrelation 0.10 (NOAA) and 0.15 (NASA) (LOOK-011). From 56 points, the estimate has a sampling standard error of about 0.13 (my arithmetic, from about 1 over the square root of n). So rho 0.4 is at the upper edge of what the data allow, and rho 0.6 lies beyond it. Yet rho 0.4 and 0.6 are the only values in LOOK-008 and LOOK-009 at which the result fails.
- The autocorrelation is negative at lags 2 to 6 (lag 5 is minus 0.31, outside the plus or minus 2 over root n line in the figure) and positive at lags 7 and 8. That is an oscillation, the shape El Nino gives, and not the steady persistence an AR(1) with large rho stands for. "The memory El Nino variation may carry", read from this record, is this oscillation. It does not widen the intervals; it narrows them.
- This is why the moving block bootstrap, which keeps the data's own memory up to 5 years, gives an interval narrower than ordinary least squares: half width about 0.080 against 0.091 for NOAA (LOOK-008). For the same reason its scan null gives the smallest share, 0.011 against 0.031 at rho 0.2 (LOOK-009). The lead reports both numbers but not what they mean.
- The fitted monthly ARMA(1,1), the noise model of the Foster and Rahmstorf line of work as I know it from training, gives z 2.02 for NOAA and 2.79 for NASA at the break year the request names.

The fair reading of the receipts: under the noise models fitted to this record (annual rho near its estimate, block bootstrap, monthly ARMA(1,1)), the change at 2010 is about 2.0 to 2.7 standard errors from zero for NOAA and 2.8 to 3.6 for NASA. It fails under AR(1) noise with rho of 0.4 or more, which the record's residuals do not show. It also falls to t 1.3 to 1.7 for NOAA when the warm years, or the warm and cool years, are left out (LOOK-010). Whether the noise has more memory than 56 years can show (multidecadal variation) is a real question, but it is a question of physics, not something this record shows. The words "moderate to weak" may still be right, for NOAA especially, but they should rest on the leave outs and on that open question, not on rho values the residuals contradict.

To close: say which rho the residuals support, and that the AR(1) form fits them poorly in the direction that narrows intervals. Give the reason for taking rho 0.6 seriously, if there is one. Say why the bootstrap is narrower than ordinary least squares. No new look is needed.

### N2. The redesigned check sets annual rho 0.5 for both lines, a choice not on the record, and its words describe a quantile it does not use (it limits it)

Where: looks/predict2.py, `seM` uses `line_se(A, mid, 0.5)` and `line_se(B, mid, 0.5)`; the half width is `1.96*tot`; plan, Quantity estimated.

- Neither line's own residual rho is 0.5: LOOK-002 gives 0.03 for 1970 to 2010 and 0.28 for 2011 to 2025. CHOICE-010 and CHOICE-011 do not name the value.
- The plan says the line uncertainty uses "a t quantile on effective points". The script computes that quantile and prints it, but the half width of the rule uses 1.96.
- Neither point changes the verdict on the check. By my arithmetic from LOOK-007's rho 0.3 row, half the combined standard error of the two lines is 0.5 times hypot(0.066, 0.079), about 0.051 C. Times 1.96, that is about 0.101 C, nearly all of the 0.102 C difference that matters, before any noise in the new months. Line B's uncertainty (15 years, carried forward) is what fills it. Even with line A at its own rho near 0.03, my rough arithmetic needs more than 15 years of new months before a mean on line B could be supported.

To close: record the rho of each line as a choice, use each line's own rho or say why not, and make the words match the script, or the script match the words.

### N3. Is the redesigned check worth proposing? Not in this form (it would change the plan)

Judged hard, as asked.

The rule is now fair: symmetric, with the difference that matters inside it, the lines' uncertainty carried, NOAA's own persistence, an El Nino condition and a floor fixed in advance. It can fail either way. But its own numbers (LOOK-007) say:

- At 24 months it supports only if the mean lies about 0.08 C above line B, and it refutes only if the mean lies about 0.08 C below line A. That is the half width 0.179 minus the offset 0.102, at rho 0.65.
- So it gives a decisive answer only when the new months fall outside both rival lines. Under either idea that is the less likely outcome. The likeliest cause of such an excursion is an El Nino or La Nina phase, which the El Nino condition then sets to inconclusive.
- At 120 months the half width is still 0.140 against 0.102 (rho 0.65), so waiting longer does not change this. The wait cannot shrink line B's uncertainty, which is fixed by its 15 years.
- The expected result is "inconclusive" whichever idea is true, and the lead says so. A confirming study whose expected answer is known before the wait does not confirm anything. It also takes a person's lock and two years of waiting.

What would make a check worth the wait. Each item should be stated with its chance of a decisive answer when the idea is true, from a known answer test, so the owner can weigh it.

- (a) Test one idea, not two. Test the continuation of the 1970 to 2010 rate (line A, whose uncertainty is small at its own rho), against a departure above it of the size that matters. Its weakness is plain: the level is already above line A (the 2026 months 0.126 C, 2023 to 2025 at 0.25, 0.29 and 0.15, LOOK-007 and LOOK-006). So a level check would mostly repeat what has been seen, unless El Nino is removed with an index a person supplies.
- (b) Test the rate, which is what the request asks. Lock now the hinge at 2010 from 1970, a noise model and a difference that matters in C/decade. Evaluate it when enough new years exist that the fresh years alone carry the test. By rough arithmetic from the slope standard errors in LOOK-002, a rate from fresh years alone would need on the order of 15 years or more. The lead should say this plainly to the owner.
- (c) Before any fresh data, answer the adjusted question on the existing record with ENSO, volcanic and solar series supplied by a person. That changes the noise more than any choice of rho, and it is what the request's own references did.

If none of these is wanted, the honest answers to the so what are "not-interesting" (the lead noted) or "needs-an-expert", not "worth-confirming". That is the owner's call, not mine. The lead says it is for the owner to decide; it should also say that, as designed, the check is expected to be inconclusive under both ideas.

### N4. The cut on the largest residuals is not symmetric in leverage (a matter of wording)

Where: LOOK-010; lead, What looks true.

For NOAA, the 4 largest positive residuals are 1981, 1998, 2023 and 2024, two of them at the end of the record, where leverage on a change of slope is largest. The 4 largest negative residuals are 1976, 1992, 1993 and 2008, all in mid record or early. Leaving out both lowers the change partly by construction. The lead quotes "0.062 (t 1.41)" without saying so. Each leave out also drops 4 to 8 of 56 points, so some of the fall in t is lost points rather than lost signal. To close: say both in one clause.

### N5. Smaller points (a matter of wording)

- scan-null-v2.png draws only the block bootstrap null, the one with the smallest share (0.011). The caption says which null it shows, so nothing is hidden. But the null at rho 0.6 (0.151), where the observed value sits inside the bulk, is the picture of the other reading. Drawing both would let a person see the spread.
- two-lines-v2.png draws line B and its band back to 2000, outside its fitting span of 2011 to 2025. The figure does show well what N3 says: the bands of A and B overlap through 2025 to 2029, where the new months will fall.
- The hard case "an El Nino sized excursion ... supported no more often than 1 in 20 when it is above the midpoint by chance" does not parse. It should say what the known answer test reports: how often each verdict comes out under no change with an excursion of 0.1 to 0.2 C, and under a change of rate of the size observed.
- The lead now cites "a change point study ... (Beaulieu and colleagues, as the reviewer recalls it)". That is my memory, unverified here, and the lead should label it unverified, not just attribute it.
- Still not written in (hole 4b): the first new months are not independent of the last months seen.

## For the steward

As in REVIEW-001, the wiki has no page on this record (NOTE-001). Version 2 adds one more topic for such a page: the shape of interannual noise in global temperature (an oscillation from El Nino, and the gap between AR(1), block bootstrap and ARMA models), and which of them a short record can tell apart.

## Is it ready for a person's so what?

Nearly. The account of what the record shows is honest, and every number holds. Before a person reads it, N1 should be fixed: the closing sentence on noise, which is a change of wording, not of looks. N2 (record the rho choice) and the plain statement in N3 (the check as designed is expected to be inconclusive under both ideas, with the alternatives) should be fixed too, so that the so what is asked about a check whose weakness the person can see. None of these needs a new look.
