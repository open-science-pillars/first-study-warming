# Review of the lead of EXPLORATION-1, version 1

Reviewer: agent:review (model claude-opus-5-5), named by agent:coordinating at log line 2 (seq 1). I did none of this work and read none of the author's account of it, nor W/coordinator-notes.md. Lead read: lead.json sha256 b75db08c16ecb22efc002ed0226eb7372bc2621115fae5da81d4e3fda3a4c2c0.

Verdict: holes found. The record is sound and every number reproduces; the holes are in the error model, in how El Nino is handled, in one computation of LOOK-006, and in the proposed check, which as sketched would mostly measure the El Nino phase of the new months.

## What I checked

The record. `explore.py check-log` passes (23 events, fingerprint 22:4e10b16b...). `status` lists 6 looks, none failed or refused, 9 choices, no overclaiming flags, one open note (NOTE-001).

What is known. `knowledge.py about` on the question finds nothing in openwiki. The lead says the same, skimmed the two unrelated drafts and says it leaned on them only for the idea of comparing changes, not levels, and raised NOTE-001. Nothing was leaned on as signed.

Every number against a receipt. Every number in the lead's text, choices, pitfalls and plan is in LOOK-001 to LOOK-006 as printed, rounded as printed. `explore.py recheck` on all six looks: each output identical, each in a scratch folder with its inputs pinned by checksum. The figure checksums match the log (7a71ac5992d0, b5e017a5dbf6); the working file is 9e48febb3d24df09.

The scripts, line by line (looks/common.py, contrast.py, hinge.py, scan_null.py, sensitivity.py, predict.py, shape.py). The declared count of 234 comparisons matches what the scripts do. The fence holds: the set-aside is months not yet published, no script can reach them, and LOOK-006 treats the 2026 months as working data and says so.

The order. CHOICE-002 (the contrasts and starts) and CHOICE-003 (three error models) were logged after LOOK-001 and before any slope was computed, so the 2011 headline start was fixed before it was seen. CHOICE-005 (scan range), CHOICE-007 (leave out years) and CHOICE-009 (the rival lines) came after the looks they govern, and the lead says so. One thing the lead does not say: scan_null.py was last written at 21:31:25 local, after LOOK-003 ran (05:31:12Z), so the simulation script was written after the scan's results were seen. Its design was logged before that, in CHOICE-004 and CHOICE-006, and the script follows it, so this limits nothing much.

The fresh data. `fresh_data.py check` passes: proposed at 05:29:00Z, the work started at 05:29:05Z, the first look ran at 05:30:16Z. One proposal is on the record (studies/fresh-data.jsonl, 1 line). The kind (next release) suits a record that has all been seen, and the proposal names what would make it unfair. Hole 4 says why one of those named conditions may well be the case.

## Holes

### 1. "Outside natural scatter under two of the three error models" claims more than the error models show (it would change how the lead reads)

Where: lead, What looks true; LOOK-002; looks/common.py `ols`.

- One of the two is ordinary least squares, which assumes no year to year persistence. The request asks about natural variation, which is persistent, so this one cannot speak to the question.
- The other is Newey West with 2 lags on 15 points (`L = max(2, int(4*(n/100)**(2/9)))`), with no small sample correction. In LOOK-002 it comes out narrower than ordinary least squares even though the residuals are positively autocorrelated: 0.099 against 0.122 for the NOAA difference, and se 0.009 against 0.013 for 1970 to 2010. That is the known downward bias of Newey West on short series. It is not evidence about natural variation.
- The only one of the three that models persistence (AR(1)) puts zero inside the interval for both starts it reports (2011: 0.171 plus or minus 0.173; 2015: 0.077 plus or minus 0.306). Even that one is generous. Rho is estimated from 15 points (0.28, 0.36), where the estimate is biased low. The half width uses 1.96 on about 8 effective points; a t quantile on neff minus 2 degrees of freedom is about 2.45. And AR(1) has shorter memory than variation driven by El Nino.

To close: state the answer under the persistence aware model alone, with a t quantile on its effective degrees of freedom and a range of rho that covers its sampling error. Add a look with ARMA(1,1) noise on monthly values (the noise model used in the Foster and Rahmstorf line of work, as I know it from training) or a block bootstrap. Drop "two of three" as a count.

### 2. The p values for the chosen break rest on AR(1) noise alone, and the break year is not pinned down (it would change it)

Where: LOOK-004; CHOICE-006; LOOK-003; figures/hinge-scan.png, top panel.

- The scan null is the strongest support in the lead (0.0294 NOAA, 0.0116 NASA). It moves by a factor of two between the two values of rho it tries (0.20 gives 0.0294, 0.03 gives 0.0144). Nothing was run at a larger rho, or with ARMA or bootstrap noise.
- CHOICE-006 calls the whole span null "conservative" because acceleration inflates rho. That holds only within AR(1). If the true noise has more memory than AR(1), that null is not conservative. The claim was not tested.
- The scan corrects for the break year only. It does not correct for the 2000 to 2018 range chosen after LOOK-002, the fixed 1970 start, the two sources or the two nulls.
- The t profile is flat. For NOAA it stays between 2.46 and 2.81 from 2006 to 2018; for NASA it is already 2.79 at 2000. A quadratic also fits (t 2.04 and 2.86). The data do not place a change at 2012. "The break year with the largest t" can be read as a dated event, and the lead should say the profile is flat.
- Four decimals on a share from 5000 draws: the Monte Carlo standard error of 0.0294 is about 0.0024, and 0.0010 is 5 draws.

From training, not from this data: a change point study of records to 2023 (Beaulieu and colleagues, 2024, as I recall it) found no detectable change of rate after the 1970s and argued that only a much larger acceleration would be detectable so soon. Rahmstorf, Foster and Cahill (2017) warned about trend changes picked after looking. The lead cites neither. They are the work its scan null should be compared with.

To close: run the scan null with ARMA(1,1) or a block bootstrap of the 1970 to 2010 residuals, and with rho at the upper end of its range. Report p to two significant figures with its Monte Carlo error. Say that the profile is flat and that a smooth acceleration fits about as well as a break.

### 3. El Nino is handled one sided, and the missing series is the central gap (it would change it)

Where: CHOICE-007; LOOK-005; LOOK-006 (residuals about line A).

- The leave out checks drop only warm years (2015, 2016, 2023, 2024, and the last 1 to 3 years). Dropping high points near the end of a short segment always lowers its slope, so these checks measure leverage, not El Nino.
- The cool years were never dropped. In LOOK-006 they sit below line A at both ends of the recent segment: 2011 at minus 0.11, 2012 at minus 0.08, 2021 at minus 0.06, 2022 at minus 0.04. From training, those are La Nina years (2010 to 2012, 2020 to 2023). Dropping them would raise the recent slope.
- So "the result leans on the last years" is shown. "Leaving them out fits El Nino" is not, and the lead half says this itself.
- Also from training, and untestable here: the solar cycle went from a minimum near 2019 to 2020 to a maximum near 2024 to 2025, which raises the end of the record. The 2020 rule on sulphur in ship fuel is part of Hansen's argument. The 2022 Hunga Tonga eruption is a third factor. And El Chichon (1982) and Pinatubo (1991) shape the 1970 to 2010 baseline rate, not only the recent one.
- The request names the Foster and Rahmstorf adjustment. Without an ENSO, volcanic and solar series, the lead can only treat natural variation as noise, never remove it as signal. Its opening should say that it answers that narrower question.

To close: drop the El Nino and La Nina years together, as a pair of looks, and report both. Write into the lead that the adjusted question is not answered. Ask the coordinator to ask the owner whether a person can supply an ENSO index and volcanic and solar series, since the brief allows only the one file.

### 4. The proposed check would mostly measure the El Nino phase of the new months, and the rule has gaps (it limits the plan; a fairness point for the so what)

Where: lead, Proposed plan; fresh-data.yaml `what_would_make_it_unfair`; LOOK-006.

a. The proposal names "a strong El Nino or La Nina phase in the new months" as unfair. From training (I cannot check it here), seasonal forecasts in the first half of 2026 favoured El Nino developing in the second half of 2026. If so, the first 12 to 24 new months are likely to be warmed by El Nino, and "supported" could come from that alone. The named unfair condition may be the case.

b. The new months follow straight on from months already seen. The seven 2026 months sit above line A (LOOK-006), and monthly lag-1 is 0.65 to 0.75, so the first new months are partly predictable from working data.

c. The intervals ignore the uncertainty of the lines themselves. Line B's slope rests on 15 points. My arithmetic from LOOK-002 (0.173 / 1.96, nearly all of it from the short segment) gives an AR(1) slope se near 0.088 C/decade. Carried about 0.9 decade past the segment's centre (2018), that is near 0.08 C, about the size of the 0.088 C standard error of a 12 month mean in LOOK-006.

d. The difference that matters (about 0.1 C) is argued, half the gap, and not picked to suit. But it appears nowhere in the rule.

e. At the stated floor of 12 months with rho 0.8, the gap divided by its standard error is 1.71, under 1.96. New months lying exactly on line B therefore cannot be "supported"; at the floor, support needs months above line B. The words "under both autocorrelations" apply to "supported" but not to "refuted". The rule is asymmetric, and neither side is stated as intended.

f. The lower rho used for NOAA, 0.64, is NASA's value (LOOK-005). NOAA's own are 0.68 (hinge residuals, LOOK-005), 0.65 about line A and 0.75 about line B (LOOK-006).

g. A check of level against two fixed lines tests a prediction, not the request's question about rate. A "supported" result is also what a step or a warm phase would give. The lead says it cannot re-estimate a slope, and the owner should see this before the so what.

To close: give the rule an ENSO condition (for example, inconclusive when a named index passes a stated threshold, or an adjustment once a series is available). Use prediction intervals that carry the uncertainty of the lines. Put the difference that matters into the rule. Make support and refutation symmetric, or say why not. Use NOAA's own rho. Add a known answer test with an El Nino sized excursion and no change of rate. Pin the checksum of the working file, so the study can see whether the new release revised old months (NOAA's record has been re-versioned before, which the proposal names).

### 5. LOOK-006 compares monthly values with the annual lines half a year apart (a computation error; it limits the plan's quantity)

Where: looks/predict.py.

- The lines are fitted to annual means placed at integer years (`annual()` returns year Y for the mean of the months of year Y, whose centre is Y + 0.5).
- They are then evaluated at monthly times `year + (month - 0.5)/12`. Each line is therefore read half a year ahead of the month it is compared with.
- In a check I ran in a scratch folder (/tmp/review-warming/offset_check.py, not logged and not a look), the mean monthly residual over the fitting span is minus 0.009 C about line A and minus 0.018 C about line B for NOAA, where it should be zero.
- For the 2026 NOAA months, "0.116 above A and 0.084 below B" becomes about 0.126 and 0.066 with the lines put at mid year.
- The B offset is about a fifth of the proposed difference that matters. LOOK-005's monthly hinge has the same half year shift in its break, which is minor.

To close: put the annual means at Y + 0.5, or evaluate the lines at t minus 0.5, and run LOOK-006 again as a new look.

### 6. The headline numbers come from separate fits that allow a jump (it limits it)

Where: LOOK-002; looks/common.py `seg`.

- The opening's 0.360 against 0.188 (ratio 1.91), and the differences 0.171 and 0.207, come from two lines fitted separately. That model lets the second line start low and end high.
- The 2011 segment begins in years below line A (2011 to 2014, LOOK-006) and ends in the warmest years.
- The continuous hinge at 2010 gives 0.121 and 0.157 (LOOK-003).

To close: lead with the continuous model, or say in the opening that the separate fits allow a jump and what that does to the rate.

### 7. The figures do not show the noise the argument rests on (it limits it)

Where: figures/hinge-scan.png; figures/two-lines.png.

- No figure shows residuals or their autocorrelation. That is the picture that would show whether AR(1) is a fair noise model, which holes 1 and 2 turn on.
- No figure shows the null distribution of the largest t, or the leave out results.
- hinge-scan.png, top: the intervals are ordinary least squares, the model the lead says it does not lean on. The way the change grows with break year shows the end leverage well and deserves a sentence.
- hinge-scan.png, bottom: it shows the straight lines, not the hinge fits. The two dashed lines are unlabelled, in colours other than their series.
- two-lines.png: the axis runs from 1850, which squeezes 2011 to 2026 into a sliver, so the 2026 months and the gap to be tested cannot be read. Line B is drawn back to 1970, though it was fitted to 2011 to 2025. There is no prediction band.

To close: add a residual and autocorrelation figure for the hinge and the straight line, and redraw two-lines from 2000 with bands.

### 8. Wording (a matter of wording)

- "Natural scatter" is used for intervals from models that ignore persistence (hole 1).
- "The break year with the largest t" is given without saying the profile is flat (hole 2).
- "So annual means and monthly values agree" is right for the point estimates (0.116 against 0.121); it should say it is the estimates that agree.
- Elsewhere the lead calls itself a lead throughout, owns its order of choices, and its last sentence ("not settled by the record alone") matches the receipts.

## For the steward

The wiki has no page on this record (NOTE-001, which I support). The pages it lacks:

- the two sources, their versions and how releases revise old months;
- autocorrelation in short trends, and why Newey West misleads on 15 points;
- choosing change points after looking, and the null for it;
- ENSO, volcanic and solar adjustment;
- placing annual means at mid year when comparing them with months.

Each of these walked into a hole above.
