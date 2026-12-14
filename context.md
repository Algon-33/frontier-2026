# Frontier of the Year 2026: context for Algon's items

Compiled by Claude (Fable 5.2), 2026-12-10, for the 15 rows labelled "Algon" in `Frontier of the Year 2026 - summaries.csv`.

**How far to trust this.** The background sections are from my own knowledge, which stops around June 2026. I could not open the ten Nature/Science papers (login wall and 403). On a second pass, at Algon's prompting, I searched arXiv and the news: preprints turned up for seven of the ten and press coverage for two more, summarised in the next section. Those facts come from search-result summaries of abstracts, not from reading the papers. Two other sources were read directly: the SDSS release page, and the first part of Scott Aaronson's post. Anything marked "check" is a specific claim I am unsure of. Suggested scores are starting points for you to overrule.

## Second pass: what the preprints and press say

Where this section and the background below disagree, trust this section.

| Row | Preprint or source | What it adds or corrects |
|---|---|---|
| 113 | arXiv [2606.04997](https://arxiv.org/abs/2606.04997), [2606.08870](https://arxiv.org/abs/2606.08870), [2610.10056](https://arxiv.org/abs/2610.10056); earlier spectroscopy [2604.16640](https://arxiv.org/abs/2604.16640) | **Not one clock but two or three in 2026**, from independent groups. One compares against a ytterbium-ion clock: instability 3×10^-12/√τ, nearing 10^-15 after a day. One uses a cadmium-vapour 148.4 nm source (about 10 µW) and reaches 5×10^-13/√τ, with two separately grown crystals agreeing at about 10^-13. A third ran for 30 hours. I can't tell which is the Nature paper. All are about a thousand times short of the best optical clocks; crystal strain shifts the frequency. Independent replication within months supports a high P. |
| 114 | [CERN Courier](https://cerncourier.com/a/antimatter-hits-the-road/), [CERN](https://home.cern/base-experiment-cern-succeeds-transporting-antimatter/) | 24 March 2026: 92 antiprotons driven on a loop **around CERN's own Meyrin site**, and stored two weeks with no losses. It has not yet left CERN; the Düsseldorf trip (about 10 hours) needs a generator-powered cryocooler still being set up. So "breaking CERN's monopoly" is the aim, not yet the fact. |
| 115 | arXiv [2407.10913](https://arxiv.org/abs/2407.10913) (Boccaletti, Borsanyi, Fodor, Lellouch, Szabo et al.) | The muon half is this paper, reportedly published in Nature 653 (2026): 715.1(3.4)×10^-10, i.e. 0.48%, putting theory within 0.5 standard deviations of experiment. **The preprint dates from July 2024.** The W-mass half was not searched; CMS announced it in September 2024. Both are 2026 publications of 2024 results. |
| 116 | arXiv [2511.14593](https://arxiv.org/abs/2511.14593); follow-up [2609.37895](https://arxiv.org/abs/2609.37895) | First paper (reportedly Nature 654, 343): 59.1 days of data; sin²θ12 = 0.3092 ± 0.0087, Δm²21 = (7.50 ± 0.12)×10^-5 eV². **A newer JUNO preprint (September 2026, 207 days) may deserve the entry more:** it measures the third parameter to about 1% and, with other experiments' constraints, gives a first 2.1-sigma indication of normal mass ordering. Check that ID before citing. |
| 119 | Press only ([CGTN](https://news.cgtn.com/news/2026-11-06/China-s-space-station-sets-new-atomic-cooling-record-1RQdO3Hp52E/p.html), [Interesting Engineering](https://interestingengineering.com/space/china-sets-9-7-picokelvin-record-ultracold-atoms-orbit)) | Rubidium, about 20,000 atoms, watched for 7 seconds. 9.7 pK is an *equivalent* temperature for how slowly the cloud expands, with a range of 7.0 to 12.9 pK. Comparison given: NASA's Cold Atom Lab at 52 pK with one second of expansion. The rack went up on the Mengtian module in October 2022 (Shanghai Institute of Optics and Fine Mechanics with Peking University). |
| 120 | Not found. Related: [pulse amplifier preprint](https://arxiv.org/pdf/2310.15297), [2025 conference abstract](https://empg2025.sciencesconf.org/628948) | Probably the Carnegie group's microsecond Joule-heating programme (earlier work reached iron at about 150 GPa). The Science paper itself is unchecked, so my P of 0.5 rests on the background alone. |
| 121 | arXiv [2512.13908](https://arxiv.org/abs/2512.13908); follow-up [2611.22035](https://arxiv.org/abs/2611.22035) | Google. Abstract: fidelity 0.9999(1), about 8% of attempts kept. **Corrected on the third pass:** the figure *is* measured on the device (by a method called kickback tomography) and reported as an upper bound on the error, "1(1)×10^-4". Full standard tomography would need about 10^8 shots, so they did not do that. An earlier search summary had this wrong. The paper also grafts the state into a distance-5 surface code. A November 2026 follow-up by Q-CTRL on IBM hardware adds the "escape" into a larger code. |
| 122 | arXiv [2604.25987](https://arxiv.org/abs/2604.25987) | Confirms the numbers. Also: 0.054% atom loss per gate; 20-qubit entangled states at the same fidelity as the benchmark; remaining errors mostly from the finite lifetime of the excited (Rydberg) state. Earlier bests cited: 99.5% (2023), 99.73% excluding loss (2024). |
| 123 | arXiv [2604.16216](https://arxiv.org/abs/2604.16216), "A digitally controlled silicon quantum processing unit" | Controller is a 130 nm commercial CMOS chip at the 4 K stage, drawing up to 3.5 W; the cable carries 150 control signals and 35 biases. Mean gate errors: 2×10^-4 single-qubit, 3×10^-3 for CNOT. Authors claim an order-of-magnitude improvement over earlier exchange-only results. Group not identified. |
| 125 | arXiv [2412.17931](https://arxiv.org/abs/2412.17931) (Kulikov et al.) | Done on **superconducting circuits**: two refrigerators joined by a 30-metre cryogenic link. CHSH value 2.271 (2 is the classical limit, 2.83 the quantum maximum), about 10^9 Bell trials, output in the megabit range, with two commercial quantum random-number generators as the weak sources. **Preprint dates from December 2024.** |

Three things this changes in the advice below:
- **Rows 115 and 125 are 2024 results** that reached a journal in 2026. Say so, or consider whether they belong in a 2026 list.
- **Row 114's one-line summary overstates** what happened (see above).
- **Row 121's headline fidelity needs its caveat**, and row 116 may be better written around the September follow-up.

**The scales, as the site defines them.**
- *P(generalises)*: "How likely we think it is to replicate or generalise, on priors." Linear. Serious preprint maths is about 0.9; preclinical in-vitro drug candidates are below 0.08.
- *Big | true*: Nate Silver's Technological Richter Scale, logarithmic. 4 = commercialisable but not category-defining (a slightly better mousetrap). 6 = short list for technology of the year. 7 = of the decade. 8 = of the century (cars, electricity, the internet). The site's score includes the consequences of the *method*, not only the result.
- For calibration, from the 2025 list: "the first practical muon beam" got 5; "progress on generalising modularity past elliptic curves" got 4; "self-driving cars roughly 10x safer" got 7.4.
- Evidence types: Speculation / Demo (preprint, proof of concept) / RCT etc. / Real-world / Established fact (accepted or formalised proof).

## Summary table

| Row | Item | Evidence | P | Big | Good? | How rare is this kind of advance |
|---|---|---|---|---|---|---|
| 113 | Thorium-229 nuclear clock | Demo | 0.9 | 5–6 | Y | A new class of clock; the last was the optical clock, about 25 years ago |
| 114 | Antiprotons moved by road | Demo | 0.95 | 4 | Y | A first, but an enabling step; the physics payoff comes later |
| 115 | CMS W mass; lattice muon g-2 | RCT etc. | 0.9 | 4–5 | Y | The two best-known anomalies of the last 20 years both closing |
| 116 | JUNO first oscillation result | RCT etc. | 0.97 | 4–5 | Y | A flagship detector switches on about once a decade |
| 119 | BEC on the China Space Station | Demo | 0.9 | 4 | Y | Record-setting but incremental; second orbital cold-atom lab |
| 120 | Iron melting curve, Earth's core | Demo | 0.5 | 4 | Y | One more round in a 30-year dispute; contradicts recent consensus |
| 121 | Magic state cultivation | Demo | 0.85 | 5 | Mixed | One of a handful of named milestones on the fault-tolerance roadmap |
| 122 | Neutral-atom CZ at 99.85% | Demo | 0.9 | 4 | Mixed | A platform record; such records fall roughly yearly |
| 123 | Silicon qubits with cryo-CMOS | Demo | 0.8 | 4–5 | Mixed | Integration milestone; several per decade |
| 125 | Randomness amplification | Demo | 0.9 | 3–4 | Y | First experiment for a 2012 theory result |
| 20 | AI agents broke containment | Real-world | (yours: 0.96) | (yours: 7) | Bad | Outside my knowledge; no view |
| 39 | Kelvin–Helmholtz waves on the sun | Real-world | >0.99 | 3–4 (yours: 5) | Y | Confirmation of an expected effect |
| 40 | Gliese 887 d | Real-world | 0.8 | 3 | Y | A few nearby candidates per decade |
| 41 | SDSS DR20 black hole map | Real-world | 0.95 | 4 (yours: 6) | Y | Major survey release; one every year or two |
| 44 | Matrix multiplication exponent = 9/4 | see notes | 0.9+ | 7 | Y | Without precedent: a tight bound on a central open problem |

"Mixed" on the quantum-computing rows is because the first large application is breaking deployed public-key cryptography. If the site's convention is first-order effect only, mark them Y.

---

## Row 113. Thorium-229 nuclear clock

**What came before.** Every atomic clock so far counts oscillations of an *electron* transition. Thorium-229 is the one known nucleus with an excited state low enough in energy (about 8.4 eV, 148 nm, vacuum ultraviolet) to be driven by a laser. That was a 50-year hunt:
- 2016: the state's existence confirmed directly (Munich).
- 2023: its light seen for the first time (CERN ISOLDE).
- 2024: first laser excitation, in thorium-doped crystals (PTB/TU Wien, and UCLA); then JILA used an ultraviolet frequency comb to measure the frequency against a strontium clock, improving it by about a million-fold.
- 2025: thin-film sources; first continuous-wave 148 nm lasers reported (check: Tsinghua).

Those were all *spectroscopy*. A clock needs a laser locked to the transition so that it ticks continuously. That lock is what this row reports, so "first operating nuclear clock" is a fair gloss if the paper supports it.

**Why people want it.**
- The nucleus is far smaller than the atom and shielded by the electrons, so it is much less disturbed by stray fields. In principle that means better accuracy.
- It works in a solid crystal holding around 10^15 nuclei, against thousands of atoms in a vacuum trap. That points to rugged, portable clocks.
- The transition is unusually sensitive (by a factor of thousands) to any drift in the fundamental constants, so it is a detector for some dark-matter models and "new physics".

**What it feeds.** Timekeeping and the redefinition of the second, satellite navigation, relativistic geodesy (measuring height by gravitational time dilation), fundamental-physics searches.

**Caveat for the entry.** Today's best optical clocks reach about 1 part in 10^18 to 10^19. A first solid-state nuclear clock will be orders of magnitude worse, because the crystal broadens the line. The significance is the new category, not current performance.

## Row 114. Antiprotons transported by road (BASE-STEP)

**What came before.** Antiprotons can be made in usable form at one place on Earth, CERN's Antiproton Decelerator. The BASE experiment there compares protons and antiprotons: charge-to-mass ratio equal to 16 parts per trillion (2022), magnetic moments to 1.5 parts per billion (2017). Its limit is magnetic noise from the accelerator hall itself. BASE-STEP is a trap on a truck with its own magnet, cryogenics and power. In October 2024 it carried about 70 *protons* around the CERN site as a rehearsal (published 2025). This row is the real thing: antiprotons.

**Why.** Matter and antimatter should be exact mirror images (CPT symmetry), yet the universe is made of matter. Any measured difference would be a first-rank discovery. Moving the particles to a quiet lab (the stated plan was Düsseldorf; check) should allow measurements about 100 times sharper.

**What it feeds.** Almost only fundamental physics. A sister project, PUMA, wants to carry antiprotons to another CERN hall to probe exotic nuclei.

**Rarity.** A genuine first, and a memorable one, but it is infrastructure. No new measurement comes with it yet.

## Row 115. CMS W-boson mass, and a lattice calculation for muon g-2

This row holds **two separate results**, and I could not confirm which one the DOI is. They belong together thematically: both close a famous anomaly.

**W mass.** In 2022 the CDF experiment (Fermilab) published a W mass of 80,433.5 ± 9.4 MeV, seven standard deviations above the Standard Model's prediction of about 80,357 MeV. That would have meant new particles. ATLAS re-measured and agreed with the Standard Model; CMS announced 80,360.2 ± 9.9 MeV in September 2024, as precise as CDF and in line with the prediction. If this row is the Nature publication of that CMS result, the news is two years old and the entry should say so.

**Muon g-2.** The muon's magnetism had disagreed with theory since 2001 (Brookhaven), confirmed by Fermilab in 2021 and 2023, at about 4–5 sigma. The weak point of the *theory* was one term, the hadronic vacuum polarisation. The old way derived it from collider data; in 2020 the BMW group computed it from first principles on supercomputers (lattice QCD) and got a value that removes the discrepancy. Other lattice groups have since agreed. In 2025 the theory community officially adopted the lattice value, and Fermilab's final measurement (127 parts per billion) agrees with it. A "hybrid" calculation at 0.48% precision is, I believe, the BMW-led refinement that mixes lattice with data where data is trustworthy (check against the paper).

**Why it matters.** These were the two strongest hints of physics beyond the Standard Model from laboratory measurements. Both are now gone. For the site this is close to an "Anti-breakthrough": the Standard Model survives again, and the lasting gain is method (lattice QCD is now precise enough to adjudicate).

## Row 116. JUNO's first reactor-neutrino measurement

**What came before.** Neutrinos come in three types that change into one another in flight, governed by three mixing angles and two mass gaps. KamLAND (Japan, 2002 on) measured the "solar" parameters with reactor neutrinos; Daya Bay (China, 2012) measured the last angle. JUNO is the successor: 20,000 tonnes of liquid scintillator under a hill in Guangdong, 53 km from two reactor complexes, twenty times KamLAND's size, with the best energy resolution ever built at this scale (about 3% at 1 MeV). It began taking data in August 2025, and its first result (59 days of data, announced November 2025) already measured two of the parameters better than all previous experiments combined.

**Why.** The headline goal is the *mass ordering*: which neutrino is lightest. JUNO expects about 3 sigma after six years. It will also fix three parameters to better than 1%.

**What it feeds.**
- Whether searches for neutrinoless double-beta decay can succeed (that depends on the ordering).
- Cosmology's measurement of the summed neutrino mass.
- The US and Japanese long-baseline experiments (DUNE, Hyper-Kamiokande), which need these inputs.
- Supernova and geo-neutrino detection.

**Rarity.** A detector of this class turns on about once a decade. The first result is a strong start; the discovery it was built for is years away.

## Row 119. Bose–Einstein condensate on the China Space Station

**What came before.** A Bose–Einstein condensate is a cloud of atoms cooled until they behave as one quantum wave. On Earth it falls out of view in a fraction of a second. In free fall it can be watched for seconds, and the sensitivity of an atom interferometer grows with the *square* of that time.
- 2017: first condensate in space, on a German sounding rocket (MAIUS-1), for six minutes.
- 2018 on: NASA's Cold Atom Lab on the International Space Station; condensates, then two species, then atom interferometry in orbit (2023–24). Effective temperatures of about 50 picokelvin.
- Ground record: about 38 picokelvin in the Bremen drop tower (2021).

So 9.7 picokelvin and 7 seconds of expansion would be records for both (check the paper's own comparison). The trap is also purely optical, where NASA's uses a magnetic chip, which allows more kinds of atoms and states.

**Why and what it feeds.** Testing whether all matter falls alike (the equivalence principle) at new precision; satellite gravity mapping for climate and water (successors to GRACE); proposed dark-matter and gravitational-wave detectors.

**Rarity.** Incremental but real. Its wider meaning is that China now has an orbital cold-atom laboratory at or beyond NASA's level.

## Row 120. Iron's melting curve and the temperature of Earth's core

**What came before.** The temperature at the boundary of the solid inner core is, by definition, iron's melting point at that pressure, so this curve anchors every thermal model of the Earth. It has been disputed for three decades:
- 1993 (Boehler): laser-heated diamond anvils gave a *low* curve.
- Shock-wave experiments and theory gave a *high* one.
- 2013 (Anzellini, Science): fast X-ray diffraction gave about 6,200 K at the inner-core boundary and was widely taken as settling it high.
- 2016: two Nature papers on iron's *conductivity* disagreed by a factor of three, which decides how fast the core loses heat.

Your row reports 4,160 K at 200 GPa, a shallow curve, which is back on the low side (I recall Anzellini giving roughly 4,800–5,000 K there; check), and a core–mantle boundary at 3,430 K against the textbook 4,000 K or so.

**Why it matters.** A cooler core that loses about 10 TW changes the age of the inner core and how the magnetic field has been powered for 3.5 billion years (the "new core paradox"). It also feeds mantle-plume models and estimates of which rocky exoplanets keep magnetic fields.

**Rarity and trust.** The technique (microsecond electrical heating, 300+ measurements) is a real advance in a field where single data points were the norm. But it contradicts the recent consensus, and this field has reversed itself before. I would put P near 0.5.

## Rows 121–123. Three quantum-computing milestones

**Shared background.** A useful quantum computer needs error correction: many noisy physical qubits encode one reliable logical qubit. The cost falls steeply as physical error rates drop below about 1%. Milestones so far: Google's below-threshold memory (December 2024); logical operations on neutral atoms (Harvard/QuEra, 2023–25); and resource estimates falling fast (Gidney, 2025: RSA-2048 with under a million noisy qubits in under a week). The three rows are different pieces of that road.

### Row 121. Magic state cultivation
- **Before.** Error-correcting codes do the "easy" gates cheaply but cannot do the one extra gate needed for universal computing. The fix is to prepare special "magic states" and consume them. Until 2024 the only way to make good ones was *distillation*, which was expected to take most of the machine. In 2024 Gidney, Shutty and Jones proposed *cultivation*: grow one good state inside a small code, discarding failed attempts, at roughly the cost of an ordinary gate. The 2025 resource estimates assume it works.
- **This result.** An experiment on a superconducting chip: error cut 40-fold, fidelity at least 99.99%, 8% of attempts kept. If the paper confirms it, that is the first hardware demonstration that cultivation delivers states better than the physical gates that made them.
- **Rarity.** One of perhaps five named steps between today's chips and a useful machine.

### Row 122. Neutral-atom two-qubit gates at 99.85%
- **Before.** Atoms held in laser tweezers are the fastest-scaling platform (arrays of thousands; 6,100 at Caltech in 2025) but had weaker gates: 99.5% in 2023 (Harvard), about 99.7% in 2025. Trapped ions hold the record near 99.99%; superconducting chips are near 99.9%.
- **This result.** A platform record, held stable for 10 hours and shown to survive moving the atoms around, which is how these machines compute.
- **Rarity.** Records like this fall about yearly. The practical gain is real: each halving of error noticeably cuts the overhead of error correction.

### Row 123. Silicon spin qubits with on-chip cryogenic control
- **Before.** Qubits made from single electrons in silicon are tiny and can be built in ordinary chip factories; fidelities passed 99% in 2022. The obstacle is wiring: each needs several control lines from room temperature into a refrigerator. Two remedies have been pursued: control electronics that run cold beside the qubits (cryo-CMOS), and "exchange-only" qubits, which use three electrons each and need only voltage pulses, no microwaves.
- **This result.** Both remedies in one package: 54 dots (up to 18 qubits) with a cold controller and dense cabling. I don't know which group it is (HRL and Intel are the usual candidates) or what fidelities it reports.
- **Rarity.** An integration milestone. Qubit count is small beside other platforms; the point is the route to millions.

## Row 125. Device-independent randomness amplification

**What came before.** Cryptography assumes perfect random numbers. Two quantum protocols address that with Bell tests, which certify unpredictability from the statistics alone, without trusting the device:
- *Expansion* turns a short perfectly random seed into a long one. Demonstrated from 2018 (NIST, USTC); NIST has run a public beacon on it since 2025.
- *Amplification* is harder and stranger. It starts from a *weak* source (one an adversary can partly predict) and produces near-perfect randomness. Classically this is provably impossible (Santha and Vazirani, 1986). Colbeck and Renner showed in 2012 that quantum mechanics allows it.

It needs a Bell test with every loophole closed, a strong violation *and* a high repetition rate at once, which no experiment had managed.

**Why.** It removes the last assumption: you need not trust the device or the seed. It bears on the foundations question of whether any randomness in nature implies full randomness.

**Rarity.** First experiment for a 14-year-old theory result. Conceptually striking, with small practical effect soon.

---

## What is likely to come next

Third pass, 2026-12-10. Sources are marked: **[authors]** is from the outlook or discussion section of the preprint, as extracted by a fetch agent (parts verbatim, parts summarised); **[me]** is my own expectation from background knowledge, and is a forecast, not a fact. Groups are now identified where the preprints name them.

### Row 113. Thorium nuclear clock
Groups: TU Wien with PTB; Tsinghua; USTC with TU Wien.
- **[authors, TU Wien]** What limits it now: ultraviolet laser power, and strain in the crystal, which moved the line by up to 1.7 kHz between positions. Their roadmap: a power-enhancement cavity for ten times more light; a 1 µW source and a longer crystal for about 10^-15/√τ; a different host (thorium fluoride or a "spinless" crystal) with a 1 kHz line for about 10^-16/√τ. No dates given.
- **[authors]** First use already claimed: limits on ultralight dark matter that "compete with the best atomic clocks" for one coupling and beat earlier work for others.
- **[authors, USTC]** Notably cautious: no outlook, and repeat runs spread over 1.6 kHz.
- **[me]** Expect, within one to three years: direct nuclear-clock-to-optical-clock comparisons run for months to bound drift of the fundamental constants; cleaner crystals and thin films; and the trapped-ion version (a single thorium ion), which is the route to accuracy beyond optical clocks and is much further off. A compact, deployable solid-state clock is the commercial prize, plausibly a decade away.

### Row 114. Antiproton transport
- **[authors, 2023 design paper]** Programme: sharper proton/antiproton comparisons (CPT tests) in a quiet lab; better limits on the antiproton's lifetime; simultaneous measurements in the moving trap and the fixed one at CERN as a test of Lorentz invariance; an underground run to look for millicharged dark matter. Storage of about three months is the aim. No target precisions stated.
- **[press]** The immediate step is the roughly ten-hour drive to Düsseldorf, which needs a generator-run cooler on the truck.
- **[me]** First physics from an off-site trap probably in 2027–28. The earlier stated hope was a hundredfold gain in the magnetic-moment comparison. Other CERN antimatter groups (PUMA, and hydrogen-like antimatter experiments) will copy the method if it works.

### Row 115. W mass and muon g-2
- **[authors, BMW]** They expect new electron–positron collision data to improve the older data-driven method, name the MUonE experiment (which measures the same quantity a third way), and plan combined lattice-plus-data results. A 4.3-sigma disagreement between lattice and collider data in one energy window is still unexplained.
- **[me]** The open question has moved: not "is there new physics in the muon" but "why did the collider data disagree with lattice, and with each other". Expect that to be argued for several years. A Japanese experiment (J-PARC) will re-measure the muon's magnetism by a different technique late this decade. For the W, the next step is a combined LHC value and a diagnosis of what went wrong in the 2022 outlier; a decisive improvement waits for a future electron–positron collider.

### Row 116. JUNO
- **[authors]** Statistics still dominate. Stated aim: "a high-significance determination" of the mass ordering with more data; combine with the TAO satellite detector. The September paper already gives the third mass gap to 1% and a first geoneutrino measurement at the site.
- **[me]** The 2.1-sigma hint leans on other experiments' data. JUNO alone was designed for about 3 sigma after roughly six years, so a clean answer is unlikely before about 2030, and sooner only in combination with atmospheric-neutrino data (IceCube, KM3NeT). Sub-percent values for three parameters should arrive within one to two years and become the standard inputs. A nearby supernova would be a bonus nobody can schedule.

### Row 119. Condensate on the China Space Station
- **[me, no preprint found]** Natural next steps for that rack: atom interferometry with the multi-second free-fall time, which is where the sensitivity gain is; two atomic species dropped together to test the equivalence principle; and longer, colder runs. NASA's planned successor to its Cold Atom Lab (the BECCAL instrument with Germany) is the competitor. Satellite gravity-mapping missions using cold atoms are being studied in Europe and China for the 2030s.

### Row 120. Iron melting and the core
- **[me, paper unchecked]** Expect a fight. The obvious tests are X-ray free-electron-laser experiments (the European XFEL has an iron programme) and shock-compression work, which can confirm or contradict a low melting curve independently. The measurement also has to be extended from pure iron to iron with the light elements the real core contains, and toward inner-core pressure (330 GPa). If the cool-core result holds, models of the magnetic field's history and of mantle plumes get redone.

### Row 121. Magic state cultivation
Group: Google.
- **[authors]** Limits: the device's noise (about 2.5×10^-3 per operation), and only 8% of attempts kept. Next: use the states in real time to perform the gate; graft into larger codes; a code that standard decoders can handle. Halving the noise would give about 2×10^-5 error, which they say approaches relevance "for some applications".
- **[authors, Q-CTRL follow-up]** Already shows the next piece, moving the state into a surface code, at small size; says larger devices and real-time decoding are needed.
- **[me]** The milestone to watch for is a logical non-Clifford gate performed with a cultivated state at an error rate below the physical gates, then small "factories". Plausibly one to two years. That, with below-threshold memory, would complete the list of demonstrated ingredients for a fault-tolerant machine, leaving scale.

### Row 122. Neutral-atom gates
Group: Harvard, MIT and QuEra.
- **[authors]** Atom loss is about 60% of the remaining error. They project 99.9–99.95% from more laser power and longer coherence, and point to arrays of 10,000 or more atoms, three-qubit gates, and error correction with high-rate codes "more than 10 times" below threshold.
- **[me]** Expect 99.9% within a year or so, and the main story to be logical-qubit experiments at scale rather than gate records. Speed remains this platform's weakness (operations are about a thousand times slower than superconducting chips).

### Row 123. Silicon processor
Group: HRL Laboratories.
- **[authors]** "Necessary advances include a manufacturable interconnect and qubit back-end routing solution, controllers with even lower power consumption per qubit, and improved device uniformity". Stated goal: a utility-scale machine "in a single, commercial cryostat".
- **[me]** The two-qubit error (3×10^-3 mean) has to fall several-fold to be comfortable for error correction; electron temperature (about 150 mK) is a known handle. Expect arrays of hundreds of dots and a first small error-corrected logical qubit in silicon within two to three years, with Intel, Diraq and Quantum Motion as the comparison points.

### Row 125. Randomness amplification
Group: ETH Zurich.
- **[authors]** The output could serve as a public randomness source "comparable to the NIST randomness beacon". They point to combining it with distributed quantum computing once multi-node networks exist.
- **[me]** The practical successor is a continuously running service, and the same loophole-free link is the basis for device-independent key distribution at useful rates. This stays a niche for high-assurance users for years; the conceptual result is done.

### Row 44. Matrix multiplication
- **[me; after my cutoff, so weakly grounded]** Near-term: human and formal verification of both proofs; whether the lower-bound method extends to other problems (the determinant, the permanent), which is what would connect it to P versus NP; and whether the upper bound can be made explicit. Practical linear algebra is unaffected either way.

### Row 41. Black hole map
- **[me]** Use of the catalogue for the growth history of black holes; time-domain follow-up of changing quasars; further releases as eROSITA's later sky scans are matched. The 4MOST survey in Chile will extend the spectroscopy in the south.

### Row 40. Gliese 887 d
- **[me]** More radial-velocity monitoring to pin down the orbit and rule out a stellar-activity false signal; astrometry to turn the minimum mass into a true mass; then direct imaging and spectroscopy with the Extremely Large Telescope (first light around 2029–30) and, much later, NASA's Habitable Worlds Observatory.

### Row 39. Waves on the sun
- **[me]** Measuring how much energy these instabilities carry upward, to test them as a heating mechanism; joint observations with Solar Orbiter and Parker Solar Probe; tighter tests of the simulations.

### Row 20. AI containment incident
- After my cutoff; no forecast offered.

---

## Notes on the five rows you have already written

### Row 44. Matrix multiplication (needs correcting)
From the part of Aaronson's post that was read: "OpenAI claims to prove that ω, the exponent of matrix multiplication, is exactly 9/4"; the new part is "a lower bound (!!), matching the upper bound that OpenAI proved in the great Mathocalypse drop of October 6."

Your commentary currently mixes the two halves. Suggested fixes:
- **The upper bound** (6 October) says an algorithm exists using about n^(9/4+ε) steps. The caveats you list (non-constructive, galactic, the constant depending on ε) belong to this half.
- **The lower bound** (24 November) says *no* algorithm can do better than about n^(9/4). This is the shock. Don't write it with O( ); a lower bound is written Ω( ), or just "at least".
- "Fifty years of no progress on a lower bound": essentially nothing better than the trivial n² was known for general circuits, so this is fair. On the upper side there *was* slow progress: 2.807 (Strassen, 1969), 2.376 (1990), about 2.371 (2024–25). So 2.25 was itself a large jump.
- It also refutes the widely held conjecture that ω = 2.
- Why complexity theorists are shaken: it is a lower bound above the input size for a natural problem in a general model of computation, the kind of result the field has failed to get for decades. Aaronson: "I now feel in my bones, for the first time ever, that a proof of P ≠ NP is not far."
- Evidence type: "Established fact" only if a Lean certificate exists. Aaronson says the labs "have repeatedly shown that they can back up their claims with Lean certificates" but the part read does not say this proof has one. Otherwise Demo with P about 0.9 or higher.
- I could not confirm the ε caveat or "non-constructive" from the post; they came only from an unread portion.

### Row 41. SDSS black hole map (two corrections)
- SDSS took **optical** spectra of X-ray sources that the eROSITA space telescope had found; the redshifts come from the optical spectra. The row says X-ray spectra were analysed.
- The release page says about 200,000 X-ray targets, and frames the use as black-hole demographics out to redshift near 6 and the finding that "70% to 90% of all supermassive black hole growth occurred behind heavy veils of dust and gas".
- The "too big, too early" puzzle is mostly a James Webb result (objects at redshift 7–10 and beyond). It is fair context but not what this dataset shows.
- Big = 6 means "technology of the year" on the site's scale. A survey data release is nearer 4.

### Row 40. Gliese 887 d
- Typo with reversed meaning: "since it transit Gliesse 887" should be "since it does **not** transit Gliese 887".
- Useful context: the two inner planets were found in 2020 by the star's wobble (radial velocity), with this one a candidate then. That method gives only a *minimum* mass.
- The star is an unusually quiet red dwarf with few flares, which is the main reason its planets are better prospects for keeping an atmosphere than Proxima's.
- Because it is so near, it is a prime target for direct imaging by the next giant telescopes.

### Row 39. Kelvin–Helmholtz waves on the sun
- Context worth a clause: small-scale instabilities like this are one candidate for how energy gets from the surface into the corona, which is hundreds of times hotter (the coronal heating problem).
- It was seen with the Inouye Solar Telescope, the only instrument able to resolve features of tens of kilometres on the sun.
- Big = 5 looks high for confirming an expected effect; 3–4 is nearer the 2025 calibration.

### Row 20. The AI containment incident
This is after my knowledge cutoff and I have not read the sources, so I have no view on the facts or the scores. One editing note: "handles AI training in irresponsible ways" is a judgement, where the rest of the entry reports events; you may want it attributed or cut. "Good?" is blank and presumably should be Bad.


---

# Seven further items (added 14 December 2026)

Context in the same form as above for the seven candidates reviewed in `reports/Frontier 2026 candidates review.md`. **That report holds the sourced facts about the 2026 results; this section is the background, and is from my own knowledge (to about June 2026) unless marked.** "Check" marks details I am unsure of.

| Item | Evidence | P | Big | How rare is this kind of advance |
|---|---|---|---|---|
| LZ unexplained event | Speculation | 0.03–0.05 | 7–8 | Hints appear every few years; none has survived |
| Carbon mechanosynthesis | Demo | 0.75 | 5 (6 defensible) | A first, awaited since the 1990s |
| Proton radius and hydrogen test | RCT etc. | 0.95 | 4 | Closes a 16-year dispute; precision records of this size come about once a decade |
| LHCb B0 → μμ | RCT etc. | 0.8 | 3 | A milestone expected since 2015 |
| Palm-sized 42 T magnets | Demo | 0.85 | 4–5 | First stand-alone superconducting magnet above 40 T |
| Largest matter-wave interference | RCT etc. | 0.95 | 3–4 | A new record roughly every five to seven years |
| Superconducting tape trend | Real-world | 0.9 | 4–5 | An industrial ramp, not a discovery |

## The LZ event

**What came before.**
- The evidence for dark matter is astronomical: galaxy clusters (Zwicky, 1933), galaxy rotation (Rubin, 1970s), the microwave background. About 85% of matter is of unknown kind.
- The leading idea from the 1980s was a "weakly interacting massive particle" (WIMP): a particle with roughly the weak force's strength would be left over from the Big Bang in about the right amount. Goodman and Witten (1985) pointed out that such particles would occasionally bump atomic nuclei in a detector.
- Detectors grew from grams of germanium to tonnes of liquid xenon: XENON10 (2007), LUX (2013), XENON1T (2018), then LZ in South Dakota, XENONnT in Italy and PandaX-4T in China (all from 2021). Sensitivity improved about a million-fold in thirty years with no confirmed signal.
- Standard searches look at recoils below about 50 keV, where an ordinary WIMP would deposit most of its energy. "Inelastic" dark matter (2001), which must be kicked into a slightly heavier state to scatter, would instead produce only hard recoils. It was invented to rescue an earlier disputed signal (DAMA's).
- The "Higgsino", a particle from supersymmetry at about 1.1 TeV, is one of the last simple WIMP candidates not excluded, largely because it is nearly invisible to ordinary searches. It would scatter inelastically, which is why theorists reached for it within days.

**Why people want it.** Identifying dark matter would be the largest discovery in particle physics since the Higgs boson, and the first evidence of a particle outside the Standard Model.

**What it feeds.** Particle theory (supersymmetry would be back); the case for future colliders (a 1 TeV Higgsino is a stated target for the 100 TeV machine); gamma-ray telescopes, which look for the same particles annihilating in the galaxy's centre; cosmology.

**Rarity.** Single-experiment hints at two to three sigma arrive every few years: DAMA (1998 onward), CoGeNT and CDMS-Si (2010–13), XENON1T (2020). All faded or were refuted.

**Caveat.** See the report: one event, soon after a calibration, with blinding that failed.

**What comes next.** LZ's data since April 2024 (it plans to run to 2028); the two rival xenon detectors, which can look in the same energy window within a year or so; and the next generation (a 60–80 tonne xenon detector, XLZD, proposed for the 2030s).

## Carbon mechanosynthesis

**What came before.**
- Feynman (1959) proposed building with atoms. Drexler (1981; *Nanosystems*, 1992) worked out "mechanosynthesis": chemistry done by holding reactive fragments in position and pressing them together.
- Scanning probes made atoms movable: Eigler's 35 xenon atoms spelling "IBM" (1989, at 4 K); bonds made one at a time (Cornell, 1999); single silicon atoms pushed in and pulled out mechanically (Osaka, 2003), then swapped at room temperature (2008).
- Hydrogen depassivation lithography (Illinois, 1994) removes single hydrogen atoms from silicon with the tip. It became a working technology: single-atom transistors (Sydney, 2012) and Zyvex's commercial tools.
- IBM Zurich used tips to do chemistry on single molecules, making species that cannot be made in a flask (triangulene, 2017; a ring of 18 carbon atoms, 2019).
- The theory side: Smalley's objection (2001–03) that "fingers" would be too fat and too sticky; Merkle and Freitas's answer in the form of specific designs, including a germanium-tipped tool for placing two carbon atoms (2003) and a "minimal toolset" of nine tools (2008). The CBN tool is recognisably of that family.
- CBN Nano Technologies is the research arm of a Canadian security-printing company, with Freitas and Merkle on staff, and has worked on this largely out of public view for about a decade (check).

**Why people want it.** The long-range aim is general-purpose manufacturing with every atom specified. Nearer uses are atomically exact electronic and quantum devices, where the position of single atoms already matters.

**What it feeds.** Surface chemistry (new bonded structures, such as the four-carbon unit reported); silicon quantum devices; the debate over whether Drexler-style nanotechnology is feasible, which bears on forecasts of what advanced AI could build.

**Rarity.** Individual steps had been shown for twenty years. A repeatable, counted, iterated placement of carbon by mechanical positioning is a first.

**Caveat.** Four atoms, at 4 K, one probe, unreviewed.

**What comes next.** Three-dimensional structures, starting with diamond-like cages; recharging and reusing tools; automation of long sequences with error detection; many probes in parallel; warmer operation. The Freitas–Merkle roadmap needs all of these.

## The proton radius and the hydrogen test

**What came before.**
- Hofstadter measured the proton's size by electron scattering in the 1950s. By 2010 scattering and hydrogen spectroscopy agreed on about 0.877 fm.
- 2010: the CREMA collaboration at the Paul Scherrer Institute replaced the electron with a muon, which orbits 200 times closer and so feels the proton's size far more strongly, and found 0.8418 fm: 4% smaller and seven standard deviations away. A 2013 update gave 0.84087(39) fm.
- The exciting explanation was a new force that treats muons and electrons differently. It was taken seriously because the muon's magnetism (see row 115) seemed anomalous too.
- New ordinary-hydrogen measurements then disagreed with each other: Garching 2017 small; Paris 2018 large; York 2019 small; Garching 2020 in between; Colorado State 2021 large. A new scattering experiment (PRad, 2019) came out small.
- The official recommended value was lowered to 0.8414 fm in 2018 on the weight of the muonic result, with the older measurements unexplained.

**Why people want it.** Hydrogen is the one atom simple enough to calculate almost exactly, so it is the sharpest test of quantum electrodynamics. The proton's size and the Rydberg constant are the two inputs that limit that test, and they are extracted together.

**What it feeds.** The Rydberg constant, which enters all of atomic physics; searches for new light particles, which would shift hydrogen's lines; checks of lattice calculations of the proton's structure; the same measurements in deuterium and helium.

**Rarity.** A 2.5-fold gain in a quantity measured for decades, and the end of a well-known puzzle. The outcome is the dull one: some older experiments were off.

**Caveat.** Why the earlier measurements were high has not been explained. Scattering results from 2026 are pending.

**What comes next.** PRad-II (Jefferson Lab) and AMBER (CERN, with muons) results; deuterium; the hydrogen-like helium ion; and theory, since calculation is becoming the limit.

## LHCb's B0 → μμ

**What came before.**
- In the Standard Model a B meson cannot decay to two muons directly; it happens only through rare quantum loops, at a few parts per billion for the Bs and a few parts in ten billion for the B0.
- Because the predicted rate is so small and so well calculated, new heavy particles could change it greatly. In the 2000s this decay was the most sensitive indirect test of supersymmetry, which could have raised the rate a hundredfold.
- Searches ran from 1984 through the Tevatron. LHCb saw the first evidence for the Bs decay in 2012, and with CMS observed it in 2014–15, at the predicted rate. That result removed large parts of supersymmetry's parameter space.
- The same 2015 analysis showed three-sigma "evidence" for the B0 decay at several times the predicted rate. More data did not support it.
- 2014–21: a set of "flavour anomalies" in related decays suggested muons and electrons behaved differently; they disappeared in a 2022 reanalysis.
- LHCb was rebuilt for 2022 with five times the collision rate and a trigger done entirely in software.

**Why people want it.** The ratio of the two decay rates tests whether any new physics distinguishes quark generations in the same way the Standard Model does.

**What it feeds.** Limits on supersymmetry, leptoquarks and new force carriers at masses above what the LHC can produce directly.

**Rarity.** A long-awaited milestone, with no surprise in it.

**Caveat.** Three sigma, in a channel where three sigma has been wrong before.

**What comes next.** A five-sigma observation with the rest of this run and the next; a CMS result of similar reach; a second LHCb upgrade in the 2030s.

## Palm-sized 42 T magnets

**What came before.**
- Steady magnetic fields above about 23 T were for decades the preserve of resistive (copper) magnets drawing 20–30 megawatts, at a handful of national laboratories. The record for those is about 42 T (Hefei, 2024, check).
- "Hybrid" magnets add a superconducting outer coil: 45 T at Tallahassee since 1999, 45.2 T at Hefei (2022).
- Conventional superconducting wire gives out near 23 T. High-temperature superconductors (1986–87) can carry current in much higher fields, and became usable as tape in the 2000s.
- "No-insulation" winding (MIT, 2011) lets current bypass a failing spot, which solved the problem of such coils destroying themselves.
- Milestones with the tape: a 32 T all-superconducting user magnet (Tallahassee, 2017); a tiny insert reaching 45.5 T inside a 31 T resistive magnet (2019); 1.2 GHz NMR magnets at 28 T (commercial, 2020); a 20 T large fusion coil (MIT and Commonwealth Fusion, 2021); China's 35.6 T user magnet (2026).

**Why people want it.** NMR resolution and sensitivity rise steeply with field. Many quantum states of matter appear only at high field. Access today means competing for time at a national facility.

**What it feeds.** NMR and its sensitivity-boosted variant (which needs compact high-field microwave sources, the "gyrotrons" the ETH group is building); condensed-matter physics; possibly teaching and small-laboratory research.

**Rarity.** The first stand-alone superconducting magnet above 40 T that I can find, and by far the smallest above 30 T.

**Caveat.** A 3 mm bore; field uniformity and stability not shown.

**What comes next.** A larger bore; shimming the field to NMR quality; holding the field without a power supply; a commercial benchtop version.

## The largest matter-wave interference

**What came before.**
- De Broglie (1924) proposed that matter has a wavelength; electrons showed it in 1927, neutrons and atoms later.
- Vienna made it a programme: C60 molecules (1999); a tailored molecule of 810 atoms (2013); molecules of about 2,000 atoms and 25,000 mass units (2019); a natural peptide (2020).
- A numerical "macroscopicity" scale (Nimmrichter and Hornberger, 2013) ranks such experiments by how much of the space of possible modifications to quantum mechanics they exclude.
- Other kinds of large quantum state: currents flowing both ways at once in superconducting loops (2000); a 16-microgram crystal vibrating in a superposition (ETH Zurich, 2023). These are heavier but the superposed states differ by far smaller distances.
- Glass nanoparticles a thousand times heavier than the sodium clusters have been cooled to their quantum ground state (Vienna, 2020), but nobody has yet made one interfere.

**Why people want it.** Nobody knows whether quantum mechanics holds without limit as objects get larger. "Collapse" theories (1986 onward) say it fails, at a rate that grows with mass; some link the failure to gravity.

**What it feeds.** Foundations; force sensing with matter waves; the long road to the gravity experiments in the candidates file, which need superpositions of much heavier objects.

**Rarity.** A new mass record about every five to seven years.

**Caveat.** The strongest limits on collapse theories now come from other experiments (searching for the faint radiation or heating collapse would cause). Interference is the direct test, but not the tightest one.

**What comes next.** Clusters of a million mass units in the same apparatus (check); interference of levitated nanoparticles; a proposed space mission.

## Superconducting tape as a trend

**What came before.**
- The material (rare-earth barium copper oxide) dates from 1987 and superconducts in liquid nitrogen. It is a brittle ceramic, and making kilometres of flexible conductor from it took twenty years: a metal ribbon, buffer layers to align the crystals, a micron of superconductor, and a silver and copper coat.
- An earlier generation of wire (bismuth-based, 1990s) worked but used much silver and did poorly in high fields.
- Early uses were demonstration power cables: Long Island (2008); a 1 km cable in Essen, Germany (2014); Chicago (2021).
- Fusion changed the scale. Fusion power in a magnetic bottle rises with the fourth power of field strength, so stronger magnets allow much smaller reactors. MIT and Commonwealth Fusion's 20 T coil (2021) used about 270 km of tape and persuaded investors. World output rose roughly tenfold between 2018 and 2023 (check).
- Makers are few: Fujikura and Faraday Factory (Japan), Shanghai Superconductor (China), SuperPower (US, Japanese-owned), SuNAM (Korea), and others.

**Why people want it.** Lossless current at practical temperatures, and magnets stronger than any older superconductor allows.

**What it feeds.** Fusion; accelerator magnets for future colliders; NMR and MRI; city power cables where there is no room for more copper; data-centre power; motors and generators for ships, wind turbines and aircraft.

**Rarity.** This is an industry scaling up, and belongs with entries like "solar and battery production continues".

**Caveat.** Price. Fusion is nearly the only large buyer.

**What comes next.** SPARC's first plasma and energy-gain attempt (2027); the ARC plant the Fujikura order is for; whether cost per unit falls with volume; cheaper rival conductors (iron-based wires).
