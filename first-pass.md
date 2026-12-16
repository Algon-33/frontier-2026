# First pass over the most-cited 2026 physics papers

By Claude (Fable 5.2), 13 December 2026. Source list: `top-cited-2026.md` (OpenAlex, filtered for junk, reviews and preprints older than July 2025).

**How these notes were made.** Links are the DOIs given by OpenAlex. From each paper's title, the first few lines of its abstract, and my background knowledge (to about June 2026). No searching and no reading of papers. Every P and "big" is a quick guess to help decide what deserves a closer look, on the site's scales (4 = commercialisable but not category-defining; 6 = technology of the year).

"Verdict": **Look** = worth a deeper dive; *Have* = already in the spreadsheet or candidates file; Skip = not for the list.

## Worth a closer look (my picks from this pass)

| Paper | What it is, and why anyone cares | How new | P | Big |
|---|---|---|---|---|
| [Entanglement-assisted non-local optical interferometry in a quantum network](https://doi.org/10.1038/s41586-026-10171-w) (Nature) | Combining light from separated telescopes gives the resolution of one giant telescope, but at optical wavelengths the light must be physically brought together, which limits the separation. A 2012 proposal was to use shared quantum entanglement instead. This appears to be a first laboratory demonstration | First demonstration of a decade-old idea | 0.8 | 4–5 |
| [Evidence of the pair-instability gap from black-hole masses](https://doi.org/10.1038/s41586-026-10359-0) (Nature) | Stellar theory says stars of a certain size blow themselves apart completely, leaving no black holes between about 50 and 130 solar masses. Gravitational-wave catalogues had not shown the gap clearly; this claims to see it | Long-predicted feature, first claimed evidence | 0.7 | 4 |
| Flow in oxygen–oxygen and neon–neon collisions at the LHC ([one experiment, not named in the abstract](https://doi.org/10.1103/gymp-vp87), [CMS](https://doi.org/10.1103/26wx-tg6f), PRL) | The LHC collided light nuclei for the first time in July 2025. The debris flows like a fluid even from these tiny systems, and the flow pattern carries the shape of the nucleus (neon is elongated like a bowling pin). Connects to Algon's interest in how few particles make a fluid | First data of its kind | 0.9 | 3–4 |
| [LZ: evidence of solar neutrinos scattering off whole nuclei](https://doi.org/10.1103/jvqf-njpj) (PRL) | A dark-matter detector now sees neutrinos from the Sun's core at 4.5 sigma. This is the long-anticipated "neutrino fog": the background that will eventually limit such searches, and a new way to observe the Sun | Earlier hints were under 3 sigma | 0.9 | 3–4 |
| [Single-shot parity readout of a minimal Kitaev chain](https://doi.org/10.1038/s41586-025-09927-7) (Nature) | A two-quantum-dot device that mimics the Majorana states sought for topological quantum computing, with its state read out in one shot. A bottom-up route to the same goal as Microsoft's disputed nanowire devices (spreadsheet row 124) | A needed step towards a qubit of this kind | 0.8 | 4 |
| [Solving the Hubbard model with neural quantum states](https://doi.org/10.1038/s41467-026-74028-6) (Nat. Commun.) | The Hubbard model is the standard minimal model of high-temperature superconductors and has resisted solution for decades. A transformer-based wavefunction reportedly reaches state-of-the-art accuracy. An AI-in-physics result with more substance than the materials-screening ones | Incremental in method, notable in reach | 0.7 | 4 |
| [Evidence for neutrino emission from X-ray-bright active galaxies](https://doi.org/10.3847/2041-8213/ae4aad) (IceCube, ApJL) | High-energy cosmic neutrinos have had only one or two identified sources. With 13 years of data, a class of sources emerges: galaxies whose central black holes are shrouded in gas. Timely, given the 2026 Nobel Prize for IceCube | From single sources to a population | 0.75 | 4 |
| [Refrigeration down to 0.16 K using a frustrated magnet](https://doi.org/10.1038/s41467-025-68278-z) (Nat. Commun.) | Cooling below 1 K normally needs helium-3, which is scarce. Magnetic cooling with a better solid refrigerant is an alternative that matters for quantum computers and sensors | Better material in a known technique | 0.8 | 3–4 |
| [Quantum charging advantage in superconducting solid-state batteries](https://doi.org/10.1103/sp5l-c6m8) (PRL) | "Quantum batteries" are predicted to charge faster collectively than their cells would separately. An experimental demonstration in a superconducting device. More delight than use | Early demonstration | 0.7 | 3 |

## Every paper on the filtered list

All 75 papers in `top-cited-2026.md` are covered below, singly or in groups. P and Big are quick guesses for every row, including the ones I would skip, so you can disagree with the verdict. "n/a" means the scale does not apply (a tool, a perspective, or off-topic).

### Nuclear and high-energy physics

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| JUNO, first reactor-neutrino data (Nature) | New giant detector's first measurement of how neutrinos change type | First result from a flagship | 0.97 | 4–5 | *Have* (row 116) |
| LZ, extended energy window (PRL, 1 Dec) | The single unexplained 248 keV event. 141 citations by mid-December, about three and a half months after the preprint | Rare kind of hint; all earlier ones faded | 0.05–0.1 | 7–8 | *Have* (candidate 5) |
| Higgsino interpretation of the LZ event (PRL) | A heavy supersymmetric particle that scatters "inelastically" would give such a high-energy recoil | Fast theory response | 0.03 | 7–8 | Fold into LZ |
| Strong constraints on Higgsino dark matter from solar capture (PRL) | The Sun would capture such particles; existing data already squeeze the idea above | Counter-argument | 0.7 | 3 | Fold into LZ |
| Inelastic signatures of electroweak dark matter (PRL) | A wider family of models giving the same signature | Theory | 0.03 | 7 | Fold into LZ |
| LZ: light dark matter search and solar-neutrino evidence (PRL) | Neutrinos from the Sun's core seen at 4.5 sigma in a dark-matter detector: the "neutrino fog" | Earlier hints were under 3 sigma | 0.9 | 3–4 | **Look** |
| Nuclear-geometry-driven flow in O+O and Ne+Ne collisions (PRL) | First light-nucleus collisions at the LHC; fluid-like flow from tiny droplets, shaped by the nucleus | First data of its kind | 0.9 | 3–4 | **Look** |
| CMS: long-range collective flow in O+O and Ne+Ne (PRL) | Independent measurement of the same | Confirms the above | 0.9 | 3–4 | **Look** (same entry) |
| IceCube: break in the cosmic neutrino spectrum (PRL) | The spectrum bends near 30 TeV, constraining what the sources are | Refinement after a decade of data | 0.8 | 3 | Maybe, with the next |
| IceCube: neutrinos from X-ray-bright active galaxies (ApJL) | A class of sources emerges: gas-shrouded galactic nuclei | From single sources to a population | 0.75 | 4 | **Look** |
| Imprint of the black-hole singularity on thermal correlators (PRD) | In holographic models the singularity inside a black hole marks ordinary quantum correlations outside | Theory advance, far from experiment | 0.8 (as mathematics) | 3 | Skip unless there is a quantum-gravity theory slot |
| Bouncing off a stringy singularity (JHEP) | How string effects soften that mark | Follow-up to the above | 0.8 | 2–3 | Skip |
| Global fit of new-physics effective interactions (JHEP) | No sign of new physics across LHC and precision data | Null result, updated | 0.9 | 2–3 | Skip |
| Foundation model for jet physics (PRD) | One pretrained AI model for many LHC analysis tasks | Method; several groups have these | 0.8 | 3 | Skip, or a line under AI |
| ATLAS voltage translators (J. Instrum.) | Radiation test of an electronics part; citation count looks anomalous | Routine | n/a | 1–2 | Skip |

### Condensed matter physics

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| Nickelate thin-film superstructures (Nature) | Structure and superconductivity of the new nickel-oxide superconductors | Part of a fast-moving field | 0.85 | 4 | *Have* (candidate 4) |
| Superconductivity onset above 60 K in ambient-pressure nickelate films (Natl Sci. Rev.) | The temperature record for this family without pressure | Record | 0.8 | 4–5 | *Have* (candidate 4) |
| Superconductivity-induced gap in a bilayer nickelate (Nature Physics) | Direct spectroscopic sign of the superconducting state | Confirmation | 0.85 | 3–4 | *Have* (candidate 4) |
| A digitally controlled silicon quantum processing unit (Nature) | HRL's 18-qubit silicon chip with cold control electronics | Integration first | 0.8–0.85 | 5 | *Have* (row 123) |
| Single-shot parity readout of a minimal Kitaev chain (Nature) | Two quantum dots imitating Majorana states, read in one shot | A needed step to a qubit of this kind | 0.8 | 4 | **Look** |
| Solving the Hubbard model with neural quantum states (Nat. Commun.) | AI wavefunctions reach state of the art on the central model of high-temperature superconductivity | Notable reach for the method | 0.7 | 4 | **Look** |
| Altermagnetic proximity effect (PRL) | Prediction that the new "third kind of magnetism" can be induced in a neighbouring material | Theory | 0.5 | 3 | Skip; watch for experiments |
| Floquet odd-parity collinear magnets; light-induced odd-parity magnetism; light-induced odd-parity altermagnets; Floquet spin splitting (PRL ×3, PRB) | Predictions that light can switch on related magnetic states | Theory cluster | 0.4–0.5 | 3 | Skip; watch |
| Simultaneous high-fidelity single-qubit gates in a spin-qubit array (Nature Physics) | Many silicon qubits operated well at once | Incremental | 0.85 | 3 | Skip |
| Quantum Mpemba effect on a superconducting processor (PRL) | "Further from equilibrium, relaxes faster", seen and tuned on a quantum chip | Second platform after trapped ions | 0.85 | 3 | *Have* (thermalisation notes) |
| Mpemba effects in quantum complexity (PRB) | The same effect for measures of computational complexity | Theory | 0.7 | 2–3 | Skip |
| Mixed-state phases from local reversibility (PRX) | Defining phases of matter for noisy quantum states | Theory, specialist | 0.8 | 3 | Skip |

### Atomic, molecular and optical physics (mostly quantum computing)

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| Entanglement-assisted non-local optical interferometry (Nature) | Linking separated telescopes by shared entanglement | First demonstration of a 2012 idea | 0.8 | 4–5 | **Look** |
| A 98-qubit trapped-ion quantum computer (Nature) | Quantinuum's Helios: best gate quality at near-100-qubit size | Largest high-fidelity machine | 0.9 | 4–5 | *Have* (candidate 8); colleague says skip |
| Probing quantum mechanics with nanoparticle matter-wave interferometry (Nature) | Interference of clusters of thousands of atoms | Record by about tenfold | 0.9 | 4 | *Have* (delightful) |
| Magic state cultivation on a superconducting processor (Science) | Google's experiment | First of its kind | 0.9–0.95 | 5 | *Have* (row 121) |
| Fold-transversal surface code cultivation (PRX Quantum) | A cheaper way to do the above | Theory improvement | 0.7 | 3–4 | Context for row 121 |
| Securing elliptic-curve cryptocurrencies against quantum attack (PRX Quantum) | Estimates of the quantum computer needed to break common signatures | Lower estimates than before | 0.7 | 5 | *Have* (row 199, presumably) |
| Above 99.9% fidelity for all operations in one superconducting device (PRX Quantum) | One-qubit gates, two-qubit gates and readout all good at once | Incremental, but the combination is hard | 0.85 | 3 | Skip unless a quantum row needs support |
| Topological robustness of optical skyrmions in turbulence (Nat. Commun.) | Knotted light patterns survive a turbulent path | Demonstration | 0.75 | 3 | Skip, or delightful |
| Simple end-to-end thermal and ground-state preparation (Nature Physics) | Quantum algorithm for preparing equilibrium states | Algorithm | 0.7 | 3 | Skip |
| "Vast world of quantum advantage" (PRX); "Grand challenge of quantum applications" (PRX Quantum) | Perspectives on what quantum computers will be good for | Opinion pieces | n/a | n/a | Skip |
| Predicting ultrafast soliton evolution with a neural network (Laser Photon. Rev.) | Machine-learning surrogate for fibre-laser simulation | Routine | 0.7 | 2 | Skip |
| Halogenated deoxyuridines; two absorber papers | Off-topic or low-quality | — | n/a | 1–2 | Skip |

### Statistical and nonlinear physics

Thirteen of the fifteen are engineering machine-learning or network papers (heat conduction, tunnel fires, social networks, one PhilPapers essay). P and Big for those: n/a, Skip.

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| Resource-theoretical unification of Mpemba effects (PRX) | One framework for classical and quantum versions of the effect | Theory synthesis | 0.75 | 3 | A line with the Mpemba experiment |
| Quantum charging advantage in superconducting batteries (PRL) | Collective quantum charging beats separate charging, in hardware | Early demonstration | 0.7 | 3 | **Look** (delightful) |
| Learning turbulent flows with generative models (Nat. Commun.) | AI reconstruction of fine turbulence from sparse data | Method | 0.7 | 3 | Skip |

### Astronomy and astrophysics

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| GWTC-4.0 catalogue (ApJL) | 128 new gravitational-wave candidates from the first part of the fourth run | Catalogue more than doubles | 0.95 | 4 | **Look** |
| GWTC-4.0: population properties (ApJL) | First detailed shape of the black-hole mass distribution | New features resolved | 0.85 | 4 | **Look** (same entry) |
| GWTC-4.0: methods; expansion rate and modified gravity (ApJL ×2) | How the catalogue is made; an independent, still loose, Hubble-constant measurement | Supporting | 0.9 | 3 | Same entry |
| Evidence of the pair-instability gap (Nature) | The forbidden range of black-hole masses, seen | First claimed evidence | 0.7 | 4 | **Look** |
| Black-hole spectroscopy with GW250114 (PRL) | The loudest signal yet; tests that the remnant is the black hole general relativity predicts | Best test of its kind | 0.95 | 4–5 | *Have* (row 117) |
| Little red dots host "black hole stars" (MNRAS) | 146 of JWST's compact red objects explained as black holes inside dense gas | Unifying picture | 0.6 | 4–5 | *Have* (row 195) |
| A direct black-hole mass measurement in a little red dot (Nature) | Weighs one directly | First direct mass | 0.8 | 4 | Update row 195 |
| Little red dots in the local universe (ApJ) | Three nearby examples, which can be studied in detail | First local analogues | 0.75 | 4 | Update row 195 |
| Warm outer layer of a little red dot (A&A) | Spectral detail supporting the gas-cocoon picture | Supporting | 0.7 | 3 | Context for row 195 |
| BAO–CMB tension and implications for inflation (PRD) | Galaxy-clustering data shift a number used to test inflation models | Consequence of DESI | 0.6 | 3–4 | A line in row 193 |
| Second CHIME catalogue of fast radio bursts (ApJS) | 4,539 bursts, eight times the first catalogue | Data release | 0.95 | 3–4 | Skip (row 151 covers the topic) |
| COLIBRE simulations (MNRAS); NE2025 electron-density model (ApJ); Euclid quick release (A&A) | Simulation suite, Galactic model, early data | Tools and data | n/a | 3 | Skip |

### Electronic, optical and magnetic materials

| Paper | What it is and why it matters | How new | P | Big | Verdict |
|---|---|---|---|---|---|
| Refrigeration down to 0.16 K using a frustrated magnet (Nat. Commun.) | A solid refrigerant for cooling below 1 K without helium-3 | Better material in a known technique | 0.8 | 3–4 | **Look** |
| Fourteen papers on terahertz, microwave and solar "absorbers", supercapacitors and shielding films | Design and materials papers with suspiciously uniform citation counts | Routine | n/a | 1–2 | Skip |

## What the filter removed, in case it matters

Reviews and compilations, self-citing repository documents, paper-mill journals, and anything with an arXiv preprint from before July 2025. That last rule dropped the CMS W-mass and muon g-2 papers (row 115), the DESI first data release, and several quantum-computing papers from 2024–25.
