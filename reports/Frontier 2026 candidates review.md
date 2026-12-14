# In-depth review of seven further candidates

By Claude (Fable 5.2), 14 December 2026, working alone (no subagents). Covers: the LZ event, carbon mechanosynthesis, the proton radius, LHCb's rare decay, the palm-sized 42 T magnets, the largest Schrödinger's cat, and superconducting tape as a trend.

**How each claim is sourced.**
- **[read]**: I fetched the arXiv abstract or full text myself and read the passage. This applies to the LZ paper, the three mechanosynthesis preprints (one in full, two as abstracts), and the abstracts of the LHCb, Colorado State and Houston papers.
- **[search]**: from a web-search summary of the page linked. Not read by me.
- **[memory]**: my background knowledge (to about June 2026), not re-checked.

I could not read the Nature, Science Advances or press pages directly.

## Summary

| Item | Earlier guess (P / big) | Now | Why |
|---|---|---|---|
| LZ unexplained event | 0.05–0.1 / 7–8 | **0.03–0.05 / 7–8** | The paper itself lists reasons for caution that the press did not: the event came 25 minutes after a calibration source was removed, the blinding step failed, and one background tag could not be applied |
| Carbon mechanosynthesis | 0.7 / 5 | **0.75 / 5 (6 defensible)** | The statistics are better than I expected: 327 of 351 placements on target. But the largest structure is four carbon atoms, at 4 K, and nobody outside the company has commented |
| Proton radius | 0.95 / 4 | 0.95 / 4 | Confirmed. The Nature paper's own headline is a 0.7 parts-per-trillion test of quantum electrodynamics, which may be the better framing. Two scattering experiments have yet to report |
| LHCb rare decay | 0.8 / 3–4 | **0.8 / 3** | Confirmed, and unsurprising. The same decay had "evidence" in 2015 that later went away |
| Palm-sized 42 T magnets | none | **0.85 / 4–5** | Highest field from a stand-alone superconducting magnet that I could find, in a 3 mm bore. Usefulness for precise NMR is unshown |
| Largest Schrödinger's cat | none | **0.95 / 3–4** | Solid record. "An order of magnitude" is on a logarithmic scale; the mass is about seven times the previous record |
| Superconducting tape trend | 0.9 / 4–5 | 0.9 / 4–5 | The 10,000 km order is confirmed and named. Capacity figures conflict between sources |

**Corrections to what I wrote earlier**
- Mechanosynthesis: I described "polyyne chains built one bond at a time". The abstract uses the word polyyne, but the structures shown are two-carbon and four-carbon units. "Chains" oversells it.
- Tape: the large order I called unverified is Commonwealth Fusion Systems buying from Fujikura, announced 30 September 2026.
- The cat: Physics World's "5,000–10,000 atoms" and the paper's "more than 7,000 atoms" are both in circulation; use the paper's.

---

## 1. The LZ event

**Takeaway.** One event, honestly reported, with more caveats in the paper than in the coverage. A textbook "big if true" at a probability of a few percent.

**What the paper says [read, arXiv 2609.02823; published in PRL on 1 December per OpenAlex].**
- Exposure of 2.84 tonne-years; search window extended up to about 270 keV to look for kinds of dark matter that give harder recoils than the standard search assumes.
- One event consistent with a nuclear recoil of 248 ± 23 (stat) ± 23 (sys) keV, "in a region where the known background expectation is low".
- Global significance 2.6 sigma after allowing for the number of models tried; 3.4 sigma locally at best, "typically for WIMP masses above 200 GeV".
- "Several rare background processes and detector effects were studied in detail but none could be identified as a likely explanation."
- The paper never says it has seen dark matter; "increased scrutiny of the analysis is warranted" is its own phrase.

**Details that lower confidence, all from the paper [read].**
- The event was recorded on 16 June 2023, 25 minutes after a cobalt-57 calibration source was withdrawn (from the opposite side of the detector), and eight days after a neutron calibration.
- "An attempt to mitigate possible analyzer bias by injecting the dataset with artificial signal-like events, a process known as 'salting', was unsuccessful." So the analysis was not blind in the intended way.
- The detector's tag for one common radioactive background (lead-214) "cannot be applied to the event of interest" because of the detector's flow state at the time.
- If the event were an electron recoil instead, its energy would be about 64–67 keV, close to known double-vacancy decays of xenon-124 and iodine-125; the paper notes an unincluded systematic uncertainty in modelling the tail of those.
- The event dates from 2023. LZ "has continued to take data with the same electric field conditions since 1 April 2024", so more data exist that are not in this paper.

**What argues for taking it seriously [read].** A neutron would need at least 8 MeV to deposit this much, and would almost always leave several lower-energy events too; the same "where are the smaller ones" argument applies to accidental coincidences and neutrinos. The background models were validated in side regions (p = 0.7).

**Before.** Forty years of null results [memory]. Earlier hints faded: DAMA's annual modulation; XENON1T's 2020 excess [memory]. A late-2025 combined analysis of high-energy events in LZ, PandaX-4T and XENONnT found at most about 1 sigma for the inelastic models now being invoked [search, arXiv 2512.05850]; that predates this event's release.

**Reaction.** Dozens of theory papers within three months: Higgsino dark matter, inelastic models, cosmic-ray-boosted dark matter, and at least one arguing the Sun already rules out the Higgsino reading [search; titles also in the OpenAlex list]. No statement from XENONnT or PandaX was found. XENONnT posted an inelastic dark-matter search in August 2026 (arXiv 2608.15149); I could not see its result [search].

**Raises importance:** if either rival detector, or LZ's own post-2024 data, shows a second event.
**Lowers it:** the calibration timing; the failed salting; the history of such hints.

**Score.** Speculation; P 0.03–0.05 that this is dark matter; big 7–8 if it is.

**Not verified:** XENONnT's and PandaX's current high-energy data; any LZ statement after September.

## 2. Carbon mechanosynthesis (CBN Nano Technologies)

**Takeaway.** A real and carefully counted demonstration of placing carbon by mechanical positioning, at the scale of two to four atoms. Unreviewed, and so far discussed only by its authors.

**What the main paper says [read in full, arXiv 2605.27250, 26 May 2026].**
- Method: "inverted-mode" scanning tunnelling microscopy at 4 K. Tall "molecular tools" stand on a silicon surface; a flat silicon chip is lowered onto them and is itself the build site. The tool here is a germanium-substituted adamantane cage carrying a C2 unit capped with iodine, anchored by three legs.
- Sequence: create two reactive sites on hydrogen-covered silicon with voltage pulses; knock the iodine off the tool; press the tool's C2 onto the sites. All energy barriers are overcome by mechanical work, per their simulations.
- Results, with counts:
  - a single C2 bridging two silicon rows: 93% (184 of 197);
  - two adjacent C2 units: 97% (71 of 73);
  - extending a C2 to a C4 by adding a second C2 on top: 92% (45 of 49);
  - two adjacent C4 units: 84% (27 of 32).
- Off-target outcomes of no identified cause: 3% (11 of 351). One repeatable wrong product appears when building adjacent C4 units.
- The C4 structure "has not been reported previously".
- Their closing claim: "opening avenues to the assembly of bespoke, three-dimensional carbon architectures on silicon". That is a prospect, not a result.
- Supplementary information is "available upon request", so not public.
- Funding: the Government of Canada's Strategic Innovation Fund and the Canadian Bank Note Company.

**Companion papers [read, abstracts].** Inverted-mode STM itself, with reproducible removal of hydrogen atoms from the probe (arXiv 2512.24431, December 2025). Donation of carbon and removal of silicon atoms, described as "the first demonstrations of an emerging ability to manipulate radical chemistry with positional control" (arXiv 2606.13876, June 2026).

**Before.** The paper's own account: "Individual mechanosynthetic operations have recently been demonstrated, but not yet in the controlled assembly of extended covalent structures" [read]. From memory: single silicon atoms placed mechanically (Osaka, 2003–08); hydrogen removal lithography (1994 on); IBM Zurich's tip-made molecules (2017–19); Freitas and Merkle's theoretical toolset for C2 placement with germanium-based tools (2008), which this closely resembles. Freitas and Merkle are co-authors [search].

**Reaction.** No independent expert assessment found. Commentary is from a co-author (Damian Allis) and from enthusiast sites; one news piece notes that speed and throughput "need to be significantly improved" [search].

**Raises importance:** counted yields above 90% over hundreds of attempts; an iterated step (C2 then C4); three papers forming a toolkit (add carbon, remove silicon, remove hydrogen); it realises a twenty-year-old theoretical design.
**Lowers it:** four atoms is the largest structure; 4 K and ultra-high vacuum; one probe; no timing or throughput figures in the text I read; not peer-reviewed; supplementary data not public; no outside replication, which would need the company's custom tools and molecules.

**Score.** Demo; P 0.75; big 5. A 6 is defensible under the site's rule that the method's consequences count, which is Algon's inclination.

**Not verified:** time per placement; whether anything larger than C4 has been built; any journal submission.

## 3. The proton radius

**Takeaway.** Confirmed and well sourced. The spectroscopy side of the puzzle is closed. The better headline may be the test of quantum electrodynamics.

**The two results.**
- Garching: Maisenbacher and colleagues, "Sub-part-per-trillion test of the Standard Model with atomic hydrogen", Nature 650, 845–851, published 11 February 2026. The 2S–6P transition gives a radius of 0.8406(15) fm, "at least 2.5-fold more precise than other atomic hydrogen determinations" and in agreement with the muonic value; the Rydberg constant to 1.3 parts per trillion; the Standard Model tested to 0.7 parts per trillion [search].
- Colorado State: Bullis and colleagues, PRL 136, 123001 (2026). Three transitions (2S to 8S, 9S, 10S), each to 2.6 parts per trillion, give 0.8433(31) fm, "in good agreement with the CODATA 2022 recommended values" [read, abstract, arXiv 2604.26401].

**Before.** 2010: muonic hydrogen gave about 0.842 fm against an accepted 0.877 fm [memory]. Results then split. One detail worth knowing: the same Colorado State group measured a different transition in 2021 and got 0.8584(51) fm, three sigma above the then-recommended value [read, abstract, arXiv 2111.08554]. Their 2026 result supersedes the tension from their own laboratory.

**What remains.** Electron scattering. PRad-II at Jefferson Lab ran from March to July 2026 aiming at 0.43% uncertainty, and AMBER at CERN ran muon scattering from March to August 2026; neither has reported [search]. An April 2026 review still treats the scattering question as open [search].

**Raises importance:** the 0.7 parts-per-trillion test is one of the most precise checks of any physical theory.
**Lowers it:** the answer is the unexciting one; the recommended value had already moved in 2018.

**Score.** RCT etc.; P 0.95; big 4. Suggested wording for the entry: lead with the precision test, mention the puzzle as closed on the spectroscopy side.

**Not verified:** the Nature paper itself; PRad-II and AMBER results.

## 4. LHCb: B0 → μμ

**Takeaway.** Confirmed as reported; consistent with the Standard Model; the colleague's "good work, unsurprising" is right.

**What the paper says [read, abstract, arXiv 2611.00230; submitted to Physical Review X per search].** "The first single-experiment evidence for the rare decay B0 → μ+μ− and the world's most precise measurements of the B0s → μ+μ− branching fraction and effective lifetime", from 18 fb^-1 of 2024–25 data with the upgraded detector. "All measurements are found to be in agreement with the Standard Model expectations."

**Numbers [search].** 3.0 sigma from the new data alone, 3.2 sigma combined with earlier runs. Branching fraction 1.14 × 10^-10 combined, against a prediction of about 1.03 × 10^-10. For the sister decay, 3.25 × 10^-9 against 3.66 × 10^-9. Presented at CERN on 3 November 2026.

**Before.** Searches began in 1984. A 2015 LHCb–CMS combination observed the sister decay and also reported three-sigma evidence for this one, at several times the predicted rate; later data did not confirm it [search; the rate detail is from memory].

**Lowers importance:** three sigma has failed here before; no new physics. **Raises it:** the upgraded detector, with its software-only trigger, works as designed, which matters for the next decade of LHCb.

**Score.** RCT etc.; P 0.8; big 3. One line, as the colleague suggests.

**Not verified:** any CMS or ATLAS response.

## 5. Palm-sized 42 T magnets

**Takeaway.** A striking engineering result with a clear use, limited by a 3 mm bore and by open questions about field quality.

**What was done [search].** Gao and colleagues (ETH Zurich), "40 Tesla Miniature Magnets", Science Advances, DOI 10.1126/sciadv.adz5826. Two all-superconducting magnets wound from REBCO tape: 38 T from two flat "pancake" coils, and 42.3 T at 1,038 A from four. Outer diameter 63 mm, bore 3.1 mm. "No-insulation" winding (turns in electrical contact, which protects the coil), reinforced with solder. A Hall probe stayed linear to 42 T. Proton NMR was performed in the 38 T magnet.

**Comparison [search unless marked].**
- 45.5 T (2019) and 48.7 T (a later test coil) at the US national laboratory were small superconducting coils *inside* a 31 T resistive magnet that draws tens of megawatts.
- The highest stand-alone, all-superconducting *user* magnet is China's 35.6 T (reported January 2026), which passed the US laboratory's 32 T.
- So 42 T appears to be the highest field from a stand-alone superconducting magnet, in a far smaller working space. I did not find a source stating that comparison outright.

**Open questions.**
- Power: a conference abstract says "less than a few hundred watts"; press coverage says under one watt. Unresolved [search].
- Field uniformity and stability, which decide whether this does high-resolution NMR or only coarse measurements: not found. No-insulation coils are known for slow charging and for stray "screening" currents that distort the field [memory].
- Mechanical strain on the tape at this bore is flagged by the authors [search].

**Raises importance:** fields above 40 T currently mean applying for time at a national facility; a benchtop source changes who can do such work, and the team is building miniature gyrotrons (microwave sources) around it.
**Lowers it:** 3 mm of space; unproven field quality; needs liquid-helium-range cooling [memory].

**Score.** Demo; P 0.85; big 4–5.

**Not verified:** the paper itself; operating temperature; how long the field was held.

## 6. The largest Schrödinger's cat

**Takeaway.** A clean record in a long-running programme. Delightful, and modestly important for testing quantum mechanics at larger scales.

**What was done [search].** Pedalino, Ramírez-Galindo, Ferstl, Hornberger, Arndt and Gerlich, "Probing quantum mechanics with nanoparticle matter-wave interferometry", Nature 649, 866–870, published 21 January 2026 (University of Vienna and Duisburg-Essen). Sodium clusters of more than 7,000 atoms, over 170,000 atomic mass units, showed interference. "Macroscopicity" of 15.5, "surpassing previous experiments by an order of magnitude".

**Before [memory].** Electrons (1927); C60 (Vienna, 1999); molecules of about 2,000 atoms and 25,000 mass units, macroscopicity 14.1 (Vienna, 2019). The macroscopicity scale is logarithmic, so 15.5 against 14.1 is a factor of about 25 on that measure; in plain mass the step is about sevenfold.

**Why people care.** Each step narrows the room for "collapse" theories in which large superpositions fail on their own. The tightest limits on those theories now come from other kinds of experiment (underground X-ray searches, a space gravity mission) [memory], but interference is the direct test and assumes least.

**Raises importance:** metal clusters are a new material class for this technique, with a route to much heavier particles. **Lowers it:** no surprise; no practical use.

**Score.** RCT etc.; P 0.95; big 3–4. Best placed under "delightful", as the colleague says.

**Not verified:** the paper itself; the bound it places on collapse models.

## 7. Superconducting tape as a trend

**Takeaway.** The trend is real and now has a named anchor. The numbers are soft.

**The anchor [search].** On 30 September 2026 Commonwealth Fusion Systems agreed to buy more than 10,000 km of tape from Fujikura (Japan) for its ARC power plants, which it called the largest such order in the fusion industry's history, and measured as three gigaampere-metres. A machine of SPARC's class is said to need about 10,000 km, so this is roughly one reactor's worth.

**Other 2026 evidence [search].** A 110 kV, 500 MVA cable ran for six months in Munich's grid (150 m). Microsoft invested $75 million in Veir for data-centre power delivery. China's 35.6 T all-superconducting user magnet. Karlsruhe's 30 mm-wide pilot tape. Berkeley's 6 T accelerator dipole. China's national roadmap (January) and Proxima Fusion's European production agreement (September).

**Conflicting numbers [search].** Annual world capacity is given as "less than two thousand kilometres" by one undated source, "over 5,000 km" by another, and "3,000 km of 12 mm-equivalent for fusion-grade tape in 2026" by a conference slide. These may differ by tape width and grade; I could not reconcile them. No reliable price was found; stated targets are $50 per kiloampere-metre soon and $10–20 later.

**Raises importance:** a single order equal to one or more years of world output forces capacity to be built. **Lowers it:** cost per unit has not visibly fallen; one estimate says a hundredfold volume increase cuts cost only 3.6-fold; demand depends on fusion companies that have yet to show net energy.

**Score.** Real-world; P 0.9 for the trend; big 4–5.

**Not verified:** the original press release; capacity and price.
