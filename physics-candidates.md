# Candidate physics entries for Frontier 2026

Compiled by Claude (Fable 5.2), 2026-12-11, by web search only (no subagents, no pages read in full). **Every fact below comes from search-result summaries** of the linked pages, so check each against its source before it goes in the list. Scores are first guesses on the site's scales. Rows already in the team spreadsheet are noted so they are not duplicated.

Method: went through the large programmes (fusion, LHC, dark matter, cosmology, gravitational waves, neutrinos, superconductivity, precision tests, quantum error correction, superheavy elements, collider planning), then AI contributions, then year-end lists (Physics World Top 10, Knowable).

## Hefty

| # | Result | Evidence | P | Big | Source |
|---|---|---|---|---|---|
| 1 | **Yang–Mills theory constructed (in part) by AI.** OpenAI (Lean proof published 26 Oct; a five-person panel chaired by David Gross said on 10 Nov that the formal proof passes) and, separately, an Anthropic model. Both build the 4D quantum Yang–Mills field at short distances; neither shows long-distance uniqueness or the mass gap, so the Millennium problem is not solved. An earlier OpenAI release proved existence *and* a mass gap for a simpler sigma model, which Roland Bauerschmidt reportedly called "the one to understand". Martin Hairer has a project to "humanize" one proof. | Demo, or Established fact for the Lean-checked statement | 0.9 | 6–7 | [Quanta, 9 Dec](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/) |
| 2 | **Navier–Stokes blow-up.** OpenAI announced on 8 Sept a Lean-certified (about 230,000 lines) proof of finite-time blow-up for the *forced* equations, which is not the Millennium problem. Alpöge and Buckmaster posted a proof for the unforced equations, not yet independently checked. Priority is disputed, and a Cambridge-led team reported that OpenAI's Lean file certifies a weaker step than its prose claimed. | Demo | 0.7–0.85 | 6–7 | [Knowable year review](https://knowablemagazine.org/content/article/physical-world/2026/the-top-science-stories-2026-in-physics); [Wikipedia list](https://en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence) |
| 3 | **Ambient-pressure superconductivity record: 151 K.** Paul Chu's Houston group raised the record in the cuprate Hg1223 from 133 K, where it had stood for over 30 years, by squeezing the crystal to 10–30 GPa and releasing the pressure fast at 4.2 K ("pressure quenching"), which locks in the high-pressure state. PNAS, March 2026. No independent replication found. | Demo | 0.7 | 5 | [arXiv 2603.12437](https://arxiv.org/abs/2603.12437); [Physics World](https://physicsworld.com/a/pressure-quench-increases-superconducting-transition-temperature/) |
| 4 | **Nickelates become a third high-temperature family at ambient pressure.** Thin films with onset at 63 K (zero resistance at 37 K); a USTC Nature paper (8 April 2026) with onsets of 50 K and 46 K; 92–96 K in crystals under pressure. | Demo | 0.85 | 4–5 | [arXiv 2512.04708](https://arxiv.org/pdf/2512.04708); [NSFC](https://www.nsfc.gov.cn/english/site_1/news/A2/2026/07-02/542.html) |
| 5 | **LZ sees one event it cannot explain.** A single 248 keV nuclear recoil in the world's most sensitive dark-matter detector, 2.6 sigma; if dark matter, a particle of at least 200 GeV. Spokesperson: "We are not claiming to have seen dark matter." Announced 1 Sept. A classic big-if-true entry. | Speculation | 0.05–0.1 | 7–8 | [Brown](https://www.brown.edu/news/2026-09-01/lz-dark-matter-results); arXiv 2609.02823 |
| 6 | **The proton radius puzzle is closed.** Two independent hydrogen-spectroscopy measurements (Max Planck Garching, Nature, Feb 2026; Colorado State, PRL) agree with the small muonic value, 0.8406 fm, ending a dispute that began in 2010. Would sit well beside row 115 (W mass, muon g-2) as a third anomaly retired. | RCT etc. | 0.95 | 4 | [Physics World](https://physicsworld.com/a/physicists-confirm-proton-radius-is-smaller-than-we-thought/); [MPQ](https://www.mpq.mpg.de/7224282/02-precision-to-the-thirteenth-decimal-place) |
| 7 | **Antihydrogen's hyperfine splitting measured to 4 parts per million,** a hundred times better than before, and equal to hydrogen's (ALPHA at CERN, Nature, mid-2026). A natural companion to row 114. | RCT etc. | 0.95 | 4 | [Physics World](https://physicsworld.com/a/matter-antimatter-symmetry-measurement-sets-new-precision-record/) |
| 8 | **Error correction far below threshold.** Quantinuum's 98-qubit Helios reports a logical memory failing about 5 times per million rounds, against Google Willow's 772 (arXiv 2610.24077). Atom Computing showed sustained error correction on neutral atoms (June). Belongs with rows 121–123, and may matter more than any of them. | Demo | 0.85 | 5 | [Live Science](https://www.livescience.com/technology/quantum/a-new-record-in-quantum-error-correction-scientists-say-breakthrough-brings-powerful-fault-tolerant-quantum-computers-closer-to-reality) |
| 9 | **LHCb: first evidence for the rarest B-meson decay,** B0 → μμ, at about 3.2 sigma, from the upgraded detector's first data; consistent with the Standard Model. Also a new doubly charmed baryon at over 7 sigma. | RCT etc. | 0.8 | 3–4 | [arXiv 2611.00230](https://arxiv.org/pdf/2611.00230) |
| 10 | **CERN chooses its next collider.** On 22 May the CERN Council made the electron–positron Future Circular Collider (about CHF 15 billion) the preferred successor to the LHC. Construction approval is hoped for in 2028. A decision, not a result; perhaps a "Social" entry. | Established fact | n/a | 4–5 | [CERN Courier](https://cerncourier.com/cern-council-updates-the-european-strategy/) |

## AI contributions to physics outside mathematics

Real but modest so far. The heavy AI results of 2026 are in mathematical physics (items 1 and 2, and the matrix-multiplication and Riemann results already in hand).

- **Superconductors found by machine learning and then made.** Aalto/Rice: two new compounds, YRu3B2 and LuRu3B2, predicted, synthesised and confirmed (June). Alibaba DAMO's "ElementsClaw" agent screened 2.4 million crystals; four new superconductors were synthesised, with transition temperatures of 2.5–6.5 K, and 41 of 58 targeted compounds were reportedly made (ICML 2026). All low-temperature: the method works, the materials are not useful. [Interesting Engineering](https://interestingengineering.com/innovation/ai-discovers-two-superconductors-machine-learning). Suggested: Demo, P 0.85, big 4.
- **A new chemical reaction in a month.** Molecule.one and Google ran an AI-plus-robot-lab sprint from hypothesis (2 Oct) to validated multi-substrate results (1 Nov); preprint. [TechCrunch](https://techcrunch.com/2026/11/30/ai-is-close-to-making-real-world-scientific-discoveries-on-its-own/). Chemistry, not physics.
- **Self-driving alloy lab.** Radical AI claims an alloy 125 times more corrosion-resistant at extreme temperature than the aerospace standard, found in 16 weeks. Company claim only. [TIME](https://time.com/collection/best-inventions/2026/radical-ai-autonomous-lab/).
- **AI designing experiments:** a Nature review (2 Sept 2026) on AI proposing whole experimental layouts. A review, not a result.
- Searched and found nothing specific: AI-led discoveries in plasma/fusion control, particle-physics analysis, or condensed-matter experiment this year. That may be a gap in the search.

## Delightful

- **Palm-sized 42-tesla magnets.** ETH Zurich wound two tiny all-superconducting coils (63 mm across, 3.1 mm bore) reaching 38 T and 42 T; the 45.5 T record-holder is a 20-megawatt facility. They already ran NMR in one. Science Advances. Also a Physics World Top 10 pick, and arguably "hefty" for lab science. [Physics World](https://physicsworld.com/a/miniature-magnets-break-field-strength-record/)
- **The biggest Schrödinger's cat yet.** A Vienna-led team saw quantum interference of sodium clusters of 5,000–10,000 atoms, about ten times more "macroscopic" than any earlier test. (Physics World Top 10.)
- **Why two identical things charge each other.** The ISTA group levitated single glass grains with sound and found that the stray carbon film every surface picks up from air decides which way charge flows. Nature. [ERC](https://erc.europa.eu/news-events/news/scientists-uncover-missing-link-static-electricity-mystery)
- **A glueball, probably.** BESIII's X(2370), a candidate particle made only of gluons, now has several new decay channels at over 9–20 sigma and the right mass and quantum numbers; "consistent with" a glueball is as far as anyone goes. (Physics World Top 10.)
- **Gears made of liquid** and a **splash-free urinal** shaped like a nautilus shell (Ig Nobel physics prize, 2026). Not verified beyond the lists.

## Co-worker's feedback on the hefty list (13 December) and my response

A colleague of Algon's reviewed items 1–10. Summary of their view, then mine.

| Item | Their view | My response |
|---|---|---|
| 1 Yang–Mills | Low importance; not real progress on the problem; belongs under AI doing maths | Agree it belongs under AI/maths, and that my 6–7 was too high as a physics score. I would not go as low as they do: specialists (Bauerschmidt, Hairer) are reported to be studying the proofs, which suggests content worth extracting. Whether a full solution would "start from scratch" cannot be known yet |
| 2 Navier–Stokes | Maths, no real-world relevance, less significant than the Riemann hypothesis | Agree on all three in substance. (The incompressible equations are a good model of liquids, so "everything is compressible" overstates it, but blow-up has no practical consequence either way) |
| 3, 4 Superconductors | Materials data; these materials are practically useless; the real problem is manufacturing cost | Agree, and it matches the "bottleneck is wire" section below. Include for reader interest only, at 4 |
| 7, 9 Antihydrogen, LHCb | Good work, unsurprising; one plain line at most | Agree. Fold into a single line, or into row 115 |
| 8 Quantinuum | The field is full of PR; needs to be special | Fair. The spreadsheet already has three quantum rows; do not add a fourth |
| 10 CERN collider | Out of scope | Agree; I had flagged it as a decision, not a result |
| AI-found superconductors, alloy lab | "AI-washing" of unexceptional results | Largely agree: the materials are low-temperature and the alloy claim is a company's. Drop both |
| Schrödinger's cat | Fine for "delightful" | Agree |

Not commented on by the colleague: the LZ event (5), the proton radius (6), mechanosynthesis, the palm-sized magnets, static electricity, the Planckian bound.

**Shortlist after feedback:** LZ event (big-if-true); mechanosynthesis; palm-sized 42 T magnets; proton radius folded into the "anomalies retired" row; the Planckian bound proof; superconducting tape as a trend (optional); delightful: the cat, static electricity. The AI mathematics items go to whoever handles AI and maths.

## Context for each candidate

Added 2026-12-11. **This section is from my own background knowledge (to about June 2026), not from new searching**, so the history is more reliable than anything about the 2026 results themselves. "Check" marks details I am unsure of.

### 1. Yang–Mills constructed in part
- **Before.** Yang–Mills theory (1954) underlies the strong and weak forces. Physicists calculate with it daily (perturbation theory, lattice QCD), but nobody had shown that the continuum quantum theory exists as a mathematical object in four dimensions. "Constructive field theory" built simpler models in two and three dimensions in the 1960s–80s (Glimm, Jaffe and others). Bałaban's 1980s papers controlled the short-distance behaviour of 4D Yang–Mills in a finite box but stopped short of a full construction. The Clay Institute made existence plus a mass gap a Millennium problem in 2000. Recent human progress came from stochastic methods (Hairer's regularity structures; Chandra, Chevyrev, Hairer and Shen on 2D and 3D) and from Chatterjee on lattice gauge theories.
- **The sigma model.** The 2D nonlinear sigma model shares Yang–Mills's key feature (interactions weaken at short distance) and has been the standard warm-up since Polyakov's 1975 conjecture that it has a mass gap. A rigorous proof of that would itself be a landmark.
- **Why people care.** The mass gap is the mathematical form of two physical facts: the strong force is short-ranged, and quarks are confined.
- **Feeds into.** Foundations: rigorous renormalisation, and techniques that might extend to other field theories. It will not change how physicists compute.
- **How rare.** On the scale of a generation for mathematical physics. No comparable step in 4D since the 1980s.
- **Next.** Humans digesting the proofs (the Bauerschmidt and Hairer efforts); extending from short distance to infinite volume; the mass gap itself.
- **Watch out.** "Existence" here is partial. Be exact about what the Lean statement says.

### 2. Navier–Stokes blow-up
- **Before.** Leray (1934) built weak solutions; whether smooth 3D flows can develop infinite velocities in finite time has been open since, and is a Millennium problem. Steps toward blow-up: Tao (2014) for an averaged version of the equations; Elgindi (2019) for the inviscid Euler equations with rough data; Chen and Hou (2022), a computer-assisted proof for Euler with a boundary; Buckmaster, Gómez-Serrano and colleagues with DeepMind (2023–25), neural-network discovery of unstable candidate singularities.
- **Forced versus unforced.** With an external force term the problem is easier and known to behave badly (non-unique solutions, Albritton, Brué and Colombo 2022). The prize problem is for unforced flow, or smooth forcing under conditions I have not checked against OpenAI's statement.
- **Why people care.** Whether the basic equations of fluids are mathematically complete, and what turbulence does at the smallest scales.
- **Feeds into.** PDE theory and numerical analysis. Engineering is unaffected: real fluids have molecules.
- **How rare.** If the unforced result holds, one of the largest results in analysis in decades.
- **Next.** Independent checking of the Alpöge–Buckmaster proof; resolving what the Lean file certifies; Clay's rules require journal publication and a two-year wait.

### 3. 151 K at ambient pressure
- **Before.** 1986: cuprates discovered. 1987: Chu's own group reached 93 K, above liquid nitrogen. 1993: Hg1223 at 133–135 K, the ambient record ever since; 164 K under pressure (1994). Since 2015, hydrides have reached 200–250 K, but only at over a million atmospheres. The room-temperature claims of 2020–23 (Dias; LK-99) were retracted or refuted, so the field is wary.
- **The method.** Pressure quenching freezes a high-pressure state in place, as diamond survives at the surface. Chu's group showed it on lower-temperature materials from about 2021.
- **Why people care.** Every kelvin above liquid-nitrogen temperature widens practical use; and the method might carry over to the hydrides.
- **How rare.** The first rise in this record in 33 years.
- **Watch out.** Single group; tiny samples; the quenched state is metastable and I do not know how warm it can get before reverting (check). The measurement is the kind (resistance and magnetisation in a pressure cell) that has misled before.
- **Next.** Replication; how stable the state is; trying it on other cuprates and on hydrides.

### 4. Ambient-pressure nickelates
- **Before.** Nickel sits beside copper in the periodic table, so nickel oxides were predicted to mimic cuprates in the 1990s. 2019: first nickelate superconductor (Stanford, thin films, about 15 K). 2023: La3Ni2O7 at 80 K, but under 14 GPa (Sun Yat-sen University). Late 2024 to early 2025: strained thin films superconduct at ambient pressure near 40 K (Stanford; SUSTech).
- **Why people care.** A second copper-like family lets theorists test what is essential to high-temperature superconductivity, unsolved since 1986.
- **How rare.** New families arrive about once in fifteen to twenty years (cuprates 1986, iron-based 2008).
- **Watch out.** Thin films only; "onset" temperatures flatter the result (zero resistance comes much lower).
- **Next.** Bulk crystals at ambient pressure; crossing 77 K, where liquid nitrogen suffices.

### 5. The LZ event
- **Before.** Forty years of direct searches, each more sensitive, all null. Past hints faded: DAMA's annual modulation (not reproduced by experiments using the same crystal); XENON1T's 2020 excess (gone in its successor). LZ, seven tonnes of liquid xenon in South Dakota, has set the tightest limits since 2022.
- **What is odd.** 248 keV is far above the energies where ordinary WIMP searches look, so it came from an extended analysis with few expected background events.
- **How rare.** Hints at this level appear every few years, and so far every one has gone away.
- **Next.** LZ runs to 2028; XENONnT (Italy) and PandaX-4T (China) hold comparable data and can check within a year or so.
- **Scoring.** The ideal "big if true": P no more than 0.05–0.1.

### 6. Proton radius
- **Before.** 2010: muonic hydrogen (a muon orbiting a proton) gave 0.842 fm, 4% below the accepted 0.877 fm, a 7-sigma clash that prompted talk of a new force acting on muons. Then results split: Garching 2017 small, Paris 2018 large, York 2019 small, a new scattering experiment (PRad, 2019) small. The official value was lowered in 2018, but with the disagreement unexplained.
- **Why people care.** The radius is tied to the Rydberg constant, the most precisely known constant in physics, and to tests of quantum electrodynamics.
- **How rare.** A clean closure; the answer is "older experiments were off", the dullest option.
- **Next.** The same measurements in deuterium; muon scattering at PSI (MUSE).

### 7. Antihydrogen hyperfine splitting
- **Before.** ALPHA first trapped antihydrogen in 2010. Since then: the 1S–2S line to 2 parts per trillion (2018); a first hyperfine measurement at 400 ppm (2017); laser cooling (2021); and antihydrogen seen to fall downward (2023).
- **Why people care.** CPT symmetry says antihydrogen's spectrum must equal hydrogen's exactly. The hyperfine line probes different possible violations from the optical one.
- **How rare.** A steady programme; hundredfold jumps come a few times a decade.
- **Next.** Laser-cooled atoms for another factor of 100. Hydrogen's own value is known to about a part in a trillion, so there is a long way to go.

### 8. Quantinuum error correction
- **Before.** Google's Willow (December 2024) first showed errors falling as a surface code grew, at about 0.14% per cycle. Quantinuum's trapped-ion machines have the best gates of any platform and can connect any pair of qubits, which permits denser codes (here reportedly 8 logical qubits in 30 physical).
- **Watch out.** Ion operations are about a thousand times slower than superconducting ones, so "errors per round" flatters ions when compared by wall-clock time; and a quiet memory is not yet computation.
- **Feeds into.** The same roadmap as rows 121–123: logical gates next, then magic states, then scale.
- **Next.** Logical operations at these error rates; Quantinuum's larger machines planned for 2027 and 2029 (check).

### 9. LHCb's B0 → μμ
- **Before.** These decays are heavily suppressed in the Standard Model, so new heavy particles could change their rates; in the 2000s they were the favourite indirect test of supersymmetry. The sister decay Bs → μμ (about 3 in a billion) was seen in 2012–14 and matched prediction. B0 → μμ is some thirty times rarer.
- **Why people care.** The ratio of the two rates tests whether any new physics treats quark generations the way the Standard Model does.
- **How rare.** A milestone long expected; no surprise in it. The upgraded LHCb detector working as intended is the larger news for the field.
- **Next.** A 5-sigma observation with more data; CMS has comparable sensitivity.

### 10. CERN's collider choice
- **Before.** The 2020 European strategy asked for a feasibility study of a 91-km ring; it reported in March 2025. Rivals: China's CEPC (similar design; not in the current five-year plan, check), Japan's linear collider (stalled for a decade), a muon collider (favoured for study in the US in 2023).
- **Why people care.** The LHC ends in 2041. The first stage would make millions of Higgs bosons and a trillion Z bosons, measuring them ten to a hundred times better; a proton machine near 100 TeV could follow in the same tunnel.
- **How rare.** A once-in-a-generation decision for the field.
- **Watch out.** A preference, not funding. Germany has voiced cost concerns (check).
- **Next.** Financing and a construction decision around 2028; operation in the mid-2040s.

### AI-found superconductors
- **Before.** DeepMind's GNoME (2023) predicted 380,000 stable crystals, and Berkeley's robotic A-Lab claimed to make dozens, a claim chemists disputed. Microsoft's MatterGen (2025) generated a material to a target property and had it made. Predicting superconductivity is harder than predicting stability.
- **How rare.** Predicted-then-confirmed superconductors existed before (the hydrides were predicted by conventional computation), so the novelty is the throughput and the hit rate.
- **Next.** Whether the approach finds anything above 30–40 K, where conventional theory stops being a guide.

### Palm-sized 42 T magnets
- **Before.** The steady-field record, 45.5 T (US national lab, 2019), used a small high-temperature-superconductor coil inside a 31 T resistive magnet drawing tens of megawatts. All-superconducting user magnets reach about 32 T. Fields above 40 T have meant a trip to a national facility.
- **Why people care.** Field strength sets the resolution of NMR and access to quantum states of matter. A benchtop 40 T source changes who can do such experiments.
- **Watch out.** A 3 mm bore holds very little sample.
- **Next.** Larger bores; field stability good enough for high-resolution NMR.

### The largest Schrödinger cat
- **Before.** Matter-wave interference: electrons (1927), C60 (Vienna, 1999), molecules of 2,000 atoms (Vienna, 2019).
- **Why people care.** Each step tests whether quantum mechanics holds unchanged at larger mass, and squeezes "collapse" theories that say it should fail.
- **Next.** Heavier clusters; proposed space experiments.

### Static electricity between identical materials
- **Before.** Contact charging has been known since antiquity and still lacks a predictive theory; even which material goes positive is poorly reproducible. In 2025 the same group showed samples' contact history matters.
- **Why people care.** Dust storms, volcanic lightning, industrial powder explosions, and planet formation (charged grains sticking).

### The glueball candidate
- **Before.** Particles made only of gluons were predicted in 1972; several candidates since have been ambiguous because glueballs mix with ordinary mesons. X(2370) was first seen in 2011, and its quantum numbers were fixed in 2024.
- **Watch out.** "Consistent with" is the strongest honest wording.

## Six further areas Algon asked about (11 December)

Web search only, plus the chat log of the final Nanosystems reading-group session in Algon's Drive (I did not read the full transcripts). Background lines are from memory.

### Atomically precise manufacturing: one strong candidate
- **Carbon mechanosynthesis demonstrated (CBN Nano Technologies).** Three preprints, all already linked in the reading group's chat: inverted-mode STM ([2512.24431](https://arxiv.org/abs/2512.24431)), carbon structures on hydrogenated silicon ([2605.27250](https://arxiv.org/abs/2605.27250), May 2026), and donation and abstraction steps ([2606.13876](https://arxiv.org/abs/2606.13876), June 2026). The May paper reports placing single C2 units at chosen silicon sites, patterning several sites, and building polyyne chains one bond at a time. In "inverted mode" the reactive tool molecules sit on the surface and a flat silicon chip acts as the probe.
- **Before.** Eigler's xenon atoms (1989); mechanical placement of single silicon atoms (Osaka, 2003–08); hydrogen depassivation lithography (1994 onward); IBM Zurich's tip-made molecules (triangulene 2017, cyclo[18]carbon 2019); Freitas and Merkle's theoretical toolset for carbon dimer placement (2008). Individual steps had been shown; controlled assembly of extended covalent carbon structures had not.
- **How rare.** The first experimental version of what Drexler-style proposals have assumed since the 1990s.
- **Watch out.** Company preprints, not peer-reviewed or replicated; flat chains on a surface, not 3D diamondoid; minutes per placement.
- **Next.** Three-dimensional structures; error rates over long sequences; parallel tips.
- **Suggested:** Demo, P 0.7, big 5 (higher only if it scales).
- Also found: an electrically driven, reversible single-molecule motor between gold electrodes (Augsburg, Nature, 22 Oct 2026). Smaller, but a clean result.

### Thermalisation of small systems: a field to watch, no 2026 headline found
- The work Algon probably has in mind: six atoms in an optical lattice thermalise locally as entanglement grows (Harvard, 2016), and about ten fermions already flow like a fluid (Heidelberg; preprint [2308.09699](https://arxiv.org/pdf/2308.09699)). A June 2026 review, "Few is different", collects this ([arXiv 2509.05049](https://arxiv.org/abs/2509.05049)).
- 2026 items found: a driven 1D gas that refuses to heat up under repeated kicks (press January 2026; the paper may be from 2025), and the quantum Mpemba effect (a system further from equilibrium relaxing faster) observed and tuned on a superconducting processor (PRL 2026).
- Nothing experimental here clearly merits its own entry. Spreadsheet row 197 (turbulence) is the nearest existing one.
- **Theory (second search).** Two proofs stand out, both read from search summaries only:
  - **A quantum speed limit on thermalisation, proved.** An information-theoretic proof that no system can thermalise faster than half the "Planckian time", ħ/(k_B T) ([Nature Physics, 2026](https://www.nature.com/articles/s41567-026-03397-y); [Phys.org, October](https://phys.org/news/2026-10-physicists-quantum-limit-thermalization.html)). Background from memory: the Planckian time was proposed around 2004 as the fastest possible relaxation, is seen in "strange metals" and matches the black-hole chaos bound of 2015, but had only been conjectured. Suggested: Established fact, P 0.9, big 3–4. The most entry-worthy item in this area.
  - **Thermalisation must happen.** A proof, without assuming the eigenstate thermalisation hypothesis, that translation-invariant qubit systems with local interactions thermalise ([Nature Communications 17:75, 2026](https://www.nature.com/articles/s41467-025-66777-7.pdf)). I did not see its conditions (from memory it is a high-temperature result; check).
  - Also: a system-agnostic rigorous route to thermalisation of pure states through out-of-time-order correlators ([arXiv 2604.02417](https://arxiv.org/abs/2604.02417)); a proof of exponentially long "prethermal" plateaus; numerical work on how fast the eigenstate thermalisation hypothesis sets in with size ([arXiv 2602.01809](https://arxiv.org/abs/2602.01809): two kinds of correction, one shrinking polynomially and one exponentially); and "deep thermalisation", where even the ensemble of states left after measuring the rest of the system becomes random, including a phase transition invisible to ordinary observables (PRL, March 2026).
  - Not found: a theorem giving the number of particles at which thermal behaviour begins. A 2025 preprint on few-body systems obeying the hypothesis ([2506.09011](https://arxiv.org/pdf/2506.09011)) is the nearest.

### High-entropy alloys: nothing beyond what the spreadsheet has
- Search found only incremental 2026 papers outside Nature and Science. One hit, an oxygen-doped alloy listed with a 2026 date, is from memory a 2018 Nature paper, so treat that listing as wrong. Spreadsheet row 130 (ductile alloys at 2,400 °C) is probably already the year's refractory-alloy entry.

### Amplituhedron programme: mathematics, no headline
- A proof that the m=2 amplituhedron is a positive geometry, settling a conjecture in a special case (preprint [2610.27903](https://arxiv.org/pdf/2610.27903)); a new "associahedral grid" geometry (PRL, January 2026). No new result from Arkani-Hamed's group turned up. Not an entry on this evidence.

### Foundations of quantum mechanics
- Spreadsheet row 198 already covers a no-go theorem. The matching 2026 paper I found is a time-ordered version of the "local friendliness" theorem (Physical Review Research, April 2026): quantum theory cannot keep all of locality, free choice and observer-independent measurement outcomes. Its premise, that an observer can be treated as a quantum system, is far from testable.
- The experimental item is the Vienna interference of 5,000–10,000-atom sodium clusters, already listed under "Delightful". It is the stronger foundations entry.

### Testing quantum gravity
- **No experiment in 2026.** The proposed test is gravity-induced entanglement: if two masses become entangled through gravity alone, gravity cannot be classical. It needs masses near 10^-14 kg in superpositions about 100 µm wide; experiments are far below that, and electrostatic forces swamp gravity at those distances.
- **The live 2026 argument is about theory-independence**, which is Algon's interest. A Physical Review D paper (Di Biagio) argues the entanglement test is *not* a theory-independent witness; Marletto's group defends it; others propose single-system and measurement-disturbance tests.
- Background: gravity has been measured from a 90 mg source mass (Vienna, 2021) and felt by a 0.4 mg levitated particle (2024).
- Not an entry yet. Worth a line in a "watch next year" list if the post has one.

## Context for the six further areas

From my own background knowledge (to about June 2026), not new searching. "Check" marks details I am unsure of. The mechanosynthesis result already has its context above.

### Planckian bound on thermalisation (proved)
- **Before.** In the 1990s Sachdev noted that systems near a quantum critical point relax in a time of order ħ/(k_B T), with no other scale. Zaanen (2004) named this "Planckian dissipation" and suggested it was a ceiling. "Strange metals", including cuprates above their transition, show scattering at just this rate (measured across many materials in 2013 and 2019). Separately, Maldacena, Shenker and Stanford (2015) proved a bound of the same form on how fast quantum chaos can grow, saturated by black holes. A bound on thermalisation itself stayed a conjecture.
- **Why people care.** It would explain why very different materials share one relaxation rate, and it ties laboratory matter to black-hole physics.
- **Feeds into.** Theories of strange metals and high-temperature superconductors; the near-perfect fluidity of quark–gluon plasma; limits on how fast a quantum computer can prepare thermal states.
- **How rare.** Proofs of conjectured universal bounds come a few times a decade.
- **Watch out.** Everything hangs on how "thermalisation time" is defined; read the theorem's statement, including where the factor of one half comes from.
- **Next.** Whether the bound is tight, which systems saturate it, and whether a matching bound holds for transport (resistivity).

### Proof that thermalisation must occur
- **Before.** Von Neumann's quantum ergodic theorem (1929); the eigenstate thermalisation hypothesis (Deutsch 1991, Srednicki 1994), confirmed numerically from 2008; "typicality" arguments (2006) that almost every state of a large system looks thermal. Known exceptions: integrable systems, many-body localisation, "scar" states. Rigorous proofs for interacting systems have been almost absent; Shiraishi and Tasaki managed a free-fermion example in 2023.
- **Why people care.** It is the foundation of statistical mechanics: why the textbook ensembles work for an isolated system.
- **How rare.** Very; this is a field with far more numerics than theorems.
- **Watch out.** Such proofs usually hold in a restricted sense (most initial states, or high temperature) and say little about how long it takes.
- **Next.** Lower temperatures; timescales; connecting to the Planckian bound above.

### Deep thermalisation, and how fast thermal behaviour sets in
- **Before.** Ordinary thermalisation concerns averages over a subsystem. In 2021–23 groups at Caltech, MIT and Stanford found something stronger: measure the rest of the system, and the states the subsystem is left in are spread uniformly at random. A Rydberg-atom experiment showed it (Nature, 2023), and it is now used to benchmark quantum simulators.
- **Size dependence.** The standard numerical result (2014) is that deviations from thermal values shrink as one over the square root of the number of quantum states, which grows exponentially with particle number. That is why a handful of particles can already look thermal.
- **Next.** Experiments on the measurement-invisible transition; using these ensembles as a source of certified randomness.

### Few-atom fluids, the gas that will not heat, and the Mpemba effect
- **Heidelberg.** Jochim's group builds systems one atom at a time (first shown 2013). Their finding that about ten interacting atoms expand like a fluid echoes a puzzle from particle colliders, where droplets from proton collisions flow collectively although they contain few particles.
- **The gas that refuses to heat.** A single quantum particle kicked periodically stops absorbing energy ("dynamical localisation", predicted 1979, seen with cold atoms in 1995). Whether interactions destroy this was argued over for decades; the Innsbruck result says a strongly interacting 1D gas keeps it.
- **Mpemba.** Hot water sometimes freezing faster than cold was reported by a Tanzanian schoolboy in 1963. A general theory came in 2017, a quantum version was predicted in 2023 and seen in trapped ions in 2024.

### Molecular motor in a junction
- **Before.** Feringa's light-driven rotary motor (1999; Nobel Prize 2016). Electrically driven single-molecule rotors on surfaces under a microscope tip (2011). The step here is a motor wired between two electrodes that reverses with voltage and conducts better while turning.
- **Why people care.** Electrical drive and read-out is what a device would need.

### Amplituhedron programme
- **Before.** Arkani-Hamed and Trnka (2013) proposed that particle-collision probabilities in a highly symmetric cousin of the strong force are volumes of a geometric object, with locality and quantum unitarity emerging from the geometry. Extensions followed: "positive geometries" (2017), geometries for simpler theories, "surfaceology" and "hidden zeros" (2023) which reach towards pions and gluons, and cosmological versions.
- **The 2026 item.** A proof that the m=2 amplituhedron is a positive geometry. The physically relevant case is m=4, so this is a lemma on the way.
- **Why people care.** It is the most developed attempt to describe physics without assuming spacetime at the start.
- **Next.** The m=4 case; contact with the real strong force.

### Quantum foundations
- **Before.** Bell (1964); loophole-free tests (2015); Nobel Prize 2022. The newer line asks about observers: Wigner's friend (1961), Frauchiger and Renner (2018), and the "local friendliness" theorem (Bong and colleagues, 2020), which assumes less than Bell and was violated in a photon experiment where the "observer" was a single photon. A real test needs an observer in superposition; proposals use an AI agent on a quantum computer.
- **Collapse models.** Theories (GRW 1986 and successors) in which large superpositions fail spontaneously. Interference of ever heavier objects squeezes them; underground X-ray searches ruled out the simplest gravity-linked version in 2020.
- **How rare.** Theorems arrive yearly; an experiment that shifts the picture is rare, and the 10,000-atom interference is the year's.

### Testing quantum gravity
- **Before.** Feynman (1957) argued a mass in superposition must put its gravitational field in superposition. In 2017 two groups (Bose and colleagues; Marletto and Vedral) turned this into an experiment: gravity-induced entanglement.
- **Other routes, less tied to one theory.** Oppenheim's 2023 framework, in which gravity stays classical, predicts a trade-off between random noise in gravity and loss of quantum coherence, so precise weighing experiments can test it without entanglement. Astronomical tests look for energy-dependent photon speed from distant gamma-ray bursts (the bright 2022 burst gave strong limits). Interferometers look for "spacetime noise" (Fermilab's found none; a Caltech successor is being built, check).
- **How rare.** No direct evidence of quantum gravity exists; any positive result would be the largest entry on the list.
- **Next.** Entanglement experiments are generally expected in the 2030s. Nearer term: larger superpositions, and shielding electrostatic forces.

### High-entropy alloys
- **Before.** Introduced in 2004 (Cantor; Yeh): five or more elements in near-equal parts, against the usual one main metal plus additions. Highlights: a chromium–cobalt–nickel alloy with the highest fracture toughness on record at 20 K (Science, 2022), and refractory versions for extreme heat (from 2010). The composition space is vast, which is why it attracts machine-learning searches.

## Foundations of thermodynamics and statistical mechanics: where things stand

Asked by Algon on 11 December. The twenty-year picture is from my background knowledge; the 2025–26 items are from search summaries.

**What has changed in two decades**
- **Ergodicity is no longer the foundation.** The modern justification is *typicality*: for a large system, almost every microstate consistent with the constraints looks like equilibrium, so the dynamics only has to avoid being conspiratorial. The quantum version (2006) is sharper: one pure state of a large system has thermal-looking parts because of entanglement, so no ensemble or ignorance is needed. The eigenstate thermalisation hypothesis says when this holds.
- **Experiments mapped the exceptions.** The "quantum Newton's cradle" (2006) did not thermalise and was explained by a generalised ensemble with extra conserved quantities, confirmed in 2015. Thermalisation driven by entanglement was seen directly in six atoms (2016). Many-body localisation and "scar" states supplied further exceptions; whether localisation survives in large systems has been in doubt since about 2020.
- **The second law became exact for small systems.** Fluctuation theorems (1993–99) turn the inequality into an equality about probabilities of entropy-decreasing fluctuations, tested on single molecules from 2002. Maxwell's demon was settled quantitatively: information counts as a thermodynamic resource (theory 2008–10; experiments 2010–12, including Landauer's erasure cost).
- **Relativity.** The gas distribution is settled (Jüttner's, confirmed by simulation in 2007). On the temperature of a moving body, the growing consensus is that there is no unique answer: the well-defined object is an inverse-temperature four-vector, and "hotter or colder" depends on convention. Real progress came in relativistic fluid dynamics, where a causal and stable first-order theory was found in 2018–22 after decades of trouble.
- **The low-entropy beginning is still open.** The "Past Hypothesis" (the universe began in a very low-entropy state) remains a postulate. Proposals to avoid it exist (Carroll and Chen 2004; Barbour and colleagues' gravitational "Janus point", 2014) without consensus. What improved is the understanding of gravitational entropy: black-hole evaporation was shown consistent with information conservation (2019), and since 2022 the entropy assigned to horizons has been derived as an ordinary quantum entropy once an observer is included, with empty de Sitter space as the maximum-entropy state.

**2025–26**
- The two proofs above (the Planckian speed limit; thermalisation in translation-invariant systems) are the clearest advances.
- Horizon entropy: "Generalized Entropy is von Neumann Entropy II" (Physical Review D, 2026; [arXiv 2601.07910](https://www.arxiv.org/abs/2601.07910)) and an extension to an expanding universe.
- Relativistic temperature: a 2025 Cambridge University Press paper argues ordinary thermodynamics already covers moving bodies; a 2026 Physics Letters A paper restates the four-vector view ([arXiv 2606.00521](https://arxiv.org/abs/2606.00521)). No experiment.
- Arrow of time: a survey, "Foundations of Quantum Statistical Mechanics" (arXiv 2612.02098, check the ID), covering quantum versions of the Past Hypothesis; a July 2026 preprint on a gravitational arrow without a special initial condition. No settled result.
- Experiments: erasing a bit for about 20% less than Landauer's bound by using a bath with a built-in demon (preprint, [arXiv 2602.06560](https://arxiv.org/abs/2602.06560)); a quantum Maxwell's demon verifying the second law under feedback (Tokyo and Harvard, 2025). Confirmations, not surprises.

**Context for the 2025–26 items** (from background knowledge; the two proofs have their own context above)

*Horizon entropy as ordinary quantum entropy*
- **Before.** Bekenstein and Hawking (1972–75) gave black holes an entropy proportional to horizon area, and Gibbons and Hawking (1977) did the same for the horizon of an expanding universe. What that entropy counts was unclear for fifty years. String theory counted states for special black holes (1996). In 2019 the "island" calculations reproduced the entropy curve expected if evaporation preserves information. In 2022–23 Witten, and then Chandrasekaran, Longo, Penington and Witten, showed that including an observer changes the mathematical type of the algebra of observables so that entropy becomes well defined, and equals area plus the entropy of matter.
- **Why people care.** It turns a thermodynamic analogy into a derived quantity, and for an expanding universe it says empty space is the state of maximum entropy, which bears on the arrow of time.
- **How rare.** Part of a steady stream since 2022; the 2026 papers are consolidation.
- **Watch out.** Entropy is defined only up to a constant, and results hold for small perturbations around fixed backgrounds. No experiment is in sight.
- **Next.** Realistic cosmologies; what plays the role of the observer; a link to the low-entropy beginning.

*Temperature of a moving body*
- **Before.** Planck and Einstein (1907–08) said a moving body appears cooler; Ott (1963) said hotter; Landsberg (1966) said unchanged. The dispute ran for decades because each used a different definition of heat. Van Kampen and Israel recast temperature as part of a four-vector in the late 1960s, and simulations in 2007 confirmed the equilibrium velocity distribution.
- **Why people care.** Practical relativistic thermodynamics (heavy-ion collisions, neutron-star mergers, the early universe) needs a consistent framework; the moving-thermometer puzzle itself is mostly of conceptual interest.
- **How rare.** These are clarifications, not discoveries.
- **Next.** Nothing experimental is planned that I know of.

*Arrow of time and the low-entropy beginning*
- **Before.** Boltzmann saw that the second law needs a special early state. Penrose (1979) estimated how special, and tied it to smooth gravity. Albert (2000) named the "Past Hypothesis". Inflation does not remove the need, since it requires its own special start. Alternatives: Carroll and Chen (2004), where entropy can grow without bound in both time directions; Barbour, Koslowski and Mercati (2014), where gravity alone gives each half of a two-sided universe an arrow.
- **Why people care.** Every time-asymmetric fact, including memory and causation, is thought to trace to it.
- **How rare.** Proposals are regular; decisive progress has not happened.
- **Watch out.** Much of this literature is philosophy of physics, where a "result" is an argument, and P(generalises) does not apply well.

*Demons and Landauer's bound*
- **Before.** Maxwell (1867) imagined a being sorting molecules to defeat the second law. Szilard (1929) and Landauer (1961) located the cost in handling information; Bennett (1982) put it in erasing memory. Sagawa and Ueda (2008–10) wrote the second law with an information term. Experiments converted information to work (Tokyo, 2010) and measured the erasure cost of one bit (Lyon, 2012).
- **The 2026 preprint.** Erasing below the bound does not break it. The bound assumes a heat bath in equilibrium; this bath is not, and the "saving" is paid for elsewhere. The interest is in engineering baths as a resource.
- **Why people care.** Heat from erasure is a floor for computing; present chips sit thousands of times above it (check the factor), so this is about principle for now.
- **How rare.** Routine for this field: one or two such demonstrations a year.

**For the list.** Nothing here beyond the two proofs already suggested. The conceptual shift worth a sentence in any entry is the first bullet: statistical mechanics now rests on typicality and entanglement, not ergodicity.

## Reversible computation

Asked by Algon on 11 December. Recent items from search summaries; background from memory.

- **Found for 2025–26.**
  - Vaire Computing's "Ice River" test chip (22 nm CMOS, 2025): its resonator recovered about half the energy on average, with recovery factors of 1.77 on a capacitor array and 1.41 on an adder ([EE Times](https://www.eetimes.com/vaire-demos-energy-recovery-with-reversible-computing-test-chip/)). No new chip result in 2026; a partially reversible AI chip is reportedly planned for 2027.
  - Superconducting shift registers dissipating less than Landauer's limit per bit-shift, at delays up to about 0.7 ns (Tolpygo and colleagues, preprint December 2025, [arXiv 2512.22791](https://arxiv.org/abs/2512.22791v1)). No violation: shifting a bit destroys no information.
  - The irreversible side: ordinary memory erasure measured against the limit and found not to reach it even when done arbitrarily slowly (NTT, PRL, March 2026).
- **Before.** Landauer (1961): erasing a bit costs at least kT ln 2 of heat. Bennett (1973): computation need not erase, so it has no minimum energy in principle. Fredkin and Toffoli (1982) gave reversible logic gates. "Adiabatic" CMOS, which recovers charge instead of dumping it, was built in the 1990s (MIT's Pendulum processor, 1999), then set aside while ordinary scaling kept delivering. Japanese groups showed superconducting reversible gates below the Landauer energy from 2014. Drexler's rod logic in *Nanosystems* and Merkle and Freitas's later mechanical designs are reversible for the same reason.
- **Why people care.** Conventional chips dissipate thousands of times the Landauer energy per switching event (check the factor), and that heat now limits data centres. Reversible logic is the only known route far below it.
- **The catch.** Energy saved scales with how slowly you switch, so there is a trade against speed, and the clocking and energy-recovery circuitry must itself be nearly lossless.
- **How rare.** A foundry-made reversible test chip was a first, but it belongs to 2025. Nothing from 2026 matches it.
- **Next.** A reversible chip doing useful work at a net saving over a conventional one; Vaire's 2027 part is the test.
- **For the list.** No 2026 entry. The superconducting sub-Landauer register could be a line under hardware if the preprint has been published.

## Towards a practically useful superconductor

Added 11 December after Algon's note that this is what he cares about. From search summaries.

- **Higher temperature at ambient pressure:** the 151 K pressure-quenched cuprate and the ambient-pressure nickelates (items 3 and 4 above) are the year's results.
- **Hydrides at lower pressure.** Mg2RhH6 was made and superconducts near 30 K at about 30 GPa, a pressure industrial presses can reach (Chinese Academy of Sciences, JACS 2026, [EurekAlert](https://www.eurekalert.org/news-releases/1150738)). Modest, but it is the experimental end of a programme whose predictions include Mg2IrH6 at up to 160 K at ambient pressure and dozens of other candidates from a screen of 150,000 compounds. None of the high-temperature predictions has been made yet. One quench of a hydride to ambient pressure succeeded structurally but did not superconduct there.
- **The practical bottleneck is wire.** Today's useful high-temperature superconductor is REBCO tape (1987 material, liquid-nitrogen range). About 15 makers produce over 5,000 km a year; fusion companies are now the main buyers (one reported order of over 10,000 km, unverified), and the cost target is a several-fold drop. China published a national roadmap in January 2026, and Proxima Fusion signed for European production in September. The ETH palm-sized 42 T magnets are made from this tape.
- **Work on the wire bottleneck in 2026** (second search; mostly engineering, no single breakthrough found):
  - *Supply.* One conference slide gives capacity for fusion-grade tape rising from 1,600 km a year (2024) to 3,000 km (2026), in 12 mm-width equivalent; producers not named. SuperPower announced a tape formulation tuned for fusion magnets (20 K, 20 T) for launch in 2026.
  - *Process.* Karlsruhe's pilot line reported the first 30 mm-wide tape of this type, 2.5 times the standard width, with uniform performance (IEEE Trans. Appl. Supercond., 2026). Wider tape means more conductor per production run. I found no named manufacturer announcing a faster or cheaper deposition process.
  - *Alternatives.* Iron-based superconductor wires, cheaper to make as round wire, set a record in 2025 (Chinese Academy of Sciences: about five times the previous best current density, still carrying useful current at 33 T) and made a first tesla-class insert coil. Nothing found for 2026 on these or on magnesium diboride.
  - *Use.* A 110 kV superconducting cable ran for six months under a Munich street (150 m demonstration; paper April 2026). Microsoft put $75 million into Veir, a firm building superconducting power delivery for data centres (February 2026). Berkeley Lab set a record of 6 T for an accelerator-style dipole magnet made from the tape (December 2026).
  - *Unchanged.* Cost. One fusion-sector estimate is that a hundredfold rise in volume would cut cost only 3.6-fold, so scale alone will not do it.
- **Do these add up? (my opinion, 11 December.)** Individually none is an entry. Together they support one trend entry, in the manner of the spreadsheet's "solar and battery production continues": *high-temperature superconducting tape is becoming an industrial material.* Capacity roughly doubled in two years on fusion orders; the tape ran in a city grid, drew data-centre investment, and made palm-sized 42 T magnets and a record accelerator dipole. Suggested: Real-world, P 0.9 for the trend, big 4–5. Against: cost per unit has barely moved, and demand leans on fusion startups that have yet to show net energy (SPARC, 2027). If fusion stalls, so does this.
- **Reading.** No 2026 result brings a room-temperature, ambient-pressure superconductor visibly closer. The nearest things to progress on that goal are the pressure-quench method (if it replicates and transfers to hydrides) and cheaper tape.

## Looked for, nothing new this year

- **Fusion:** no new record. NIF's best is still April 2025 (8.6 MJ, gain 4.1); SPARC's first plasma has slipped to 2027; Helion's Polaris reached 150 million °C with deuterium–tritium in February, a private first.
- **Element 120:** no result.
- **Neutrino mass (KATRIN), double-beta decay:** nothing new found.
- **Cosmology:** DESI's evolving-dark-energy hint is from 2025; the Dark Energy Survey's final analysis (January 2026) is probably spreadsheet row 193.
- **Gravitational waves:** the catalogue grew by 161 signals in May; no single new landmark beyond row 117.

## Already in the spreadsheet

Nuclear clocks (113), the exosatellite (149), faster quantum code-breaking estimates (199), GW250114 (117), geoneutrinos (196).

## Context, not entries

The 2026 Nobel Prize in Physics went to Francis Halzen for IceCube. The Roman Space Telescope launched on 30 August and released first images in December.
