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

## Nuclear and high-energy physics

| Paper | Note | Verdict |
|---|---|---|
| JUNO, first reactor-neutrino data (Nature) | Row 116 | *Have* |
| LZ, extended energy window (PRL, 1 Dec) | The single 248 keV event. 141 citations in under two weeks, which shows how seriously it is being taken | *Have* (candidate 5) |
| Higgsino interpretation of the LZ event; solar-capture constraints on Higgsinos; inelastic electroweak dark matter (all PRL) | Theorists' responses: a heavy supersymmetric particle scattering "inelastically" would naturally give a high-energy recoil; a second paper says the Sun already constrains that. Context for the LZ entry, not entries | Fold into LZ |
| LZ, solar-neutrino evidence | See picks | **Look** |
| O+O and Ne+Ne collisions (two LHC experiments) | See picks | **Look** |
| IceCube: break in the astrophysical neutrino spectrum (PRL) | The cosmic neutrino spectrum is not a single power law; it bends near 30 TeV. Constrains what the sources are. P 0.8, big 3 | Maybe, with the next |
| IceCube: neutrinos from X-ray-bright active galaxies | See picks | **Look** |
| Imprint of the black-hole singularity on thermal correlators; Bouncing off a stringy singularity (PRD, JHEP) | Theory: in holographic models, the singularity inside a black hole leaves a detectable mark in ordinary quantum correlations outside. Elegant, far from experiment. Big 3 | Skip unless a quantum-gravity theory slot exists |
| Global fit of new-physics effective interactions (JHEP) | No sign of new physics across LHC data. A null result | Skip |
| Foundation model for jet physics (PRD) | One pretrained AI model for many LHC analysis tasks. Method paper | Skip, or one line under AI |
| ATLAS voltage translators (J. Instrum.) | Detector electronics; its citation count looks anomalous | Skip |

## Condensed matter physics

| Paper | Note | Verdict |
|---|---|---|
| Nickelates: thin-film superstructures (Nature); onset above 60 K (Natl Sci. Rev.); leading-edge gap (Nature Physics) | Three of the fifteen most-cited papers. Confirms nickelates as the year's busiest topic in superconductivity | *Have* (candidate 4) |
| HRL silicon processor (Nature) | Row 123 | *Have* |
| Kitaev chain parity readout | See picks | **Look** |
| Hubbard model with neural quantum states | See picks | **Look** |
| Altermagnetic proximity effect; Floquet odd-parity magnets; light-induced odd-parity magnetism (three papers); Floquet spin splitting (all theory, PRL/PRB) | Altermagnets, a third kind of magnetism confirmed in 2024, are a boom area. These are predictions that light can switch related states on. Six theory papers in the top fifteen show the fashion; none is a result yet. P 0.5, big 3 | Skip; watch for experiments |
| Simultaneous high-fidelity single-qubit gates in a spin-qubit array (Nature Physics) | Incremental step for silicon qubits | Skip |
| Quantum Mpemba effect on a superconducting processor (PRL); Mpemba effects in quantum complexity (PRB) | Already noted under thermalisation | *Have* |
| Mixed-state phases from local reversibility (PRX) | Theory of phases of matter for noisy quantum states. Specialist | Skip |

## Atomic, molecular and optical physics (mostly quantum computing)

| Paper | Note | Verdict |
|---|---|---|
| Entanglement-assisted non-local interferometry (Nature) | See picks | **Look** |
| A 98-qubit trapped-ion quantum computer (Nature) | Quantinuum's Helios, the machine behind candidate 8. Algon's colleague is sceptical of such entries | *Have*; colleague says skip |
| Nanoparticle matter-wave interferometry (Nature) | The "largest Schrödinger's cat" | *Have* (delightful) |
| Magic state cultivation (Science); fold-transversal cultivation (PRX Quantum, theory) | Row 121 and a theory improvement to it | *Have* |
| Securing elliptic-curve cryptocurrencies against quantum attack (PRX Quantum) | Resource estimates; presumably behind row 199 | *Have* |
| Above 99.9% fidelity for single-qubit gates, two-qubit gates and readout in one superconducting device (PRX Quantum) | All three at once is the hard part. Incremental but real. P 0.85, big 3 | Skip unless a quantum row needs support |
| Optical skyrmions robust in atmospheric turbulence (Nat. Commun.) | Knotted light patterns survive a turbulent path; possible use in free-space links. Big 3 | Skip, or delightful |
| Thermal and ground-state preparation algorithm; "Vast world of quantum advantage"; "Grand challenge of quantum applications" | Algorithms and perspectives | Skip |
| Halogenated deoxyuridines; graphene and TiN absorbers; soliton neural network | Off-topic or low-quality | Skip |

## Statistical and nonlinear physics

Mostly engineering machine-learning papers in this OpenAlex category. Two physics items:

| Paper | Note | Verdict |
|---|---|---|
| Resource-theoretical unification of Mpemba effects (PRX) | One framework for classical and quantum "further from equilibrium, relaxes faster" effects. Theory | Maybe one line with the Mpemba experiment |
| Quantum charging advantage in superconducting batteries | See picks | **Look** (delightful) |

## Astronomy and astrophysics

| Paper | Note | Verdict |
|---|---|---|
| GWTC-4.0 catalogue, populations, methods, cosmology (ApJL, four papers) | The gravitational-wave catalogue from the first part of the fourth run: 128 new candidates, and with them the first detailed shape of the black-hole mass distribution. New data with results. P 0.95, big 4 | **Look**, as one entry with the next |
| Pair-instability gap (Nature) | See picks | **Look** |
| GW250114 black-hole spectroscopy (PRL) | Row 117 | *Have* |
| Little red dots: "black hole stars" as a unified family (MNRAS); direct black-hole mass in one (Nature); local examples found (ApJ); warm outer layer (A&A) | Four papers on the compact red objects JWST found in the early universe. Row 195 covers the "black hole star" idea; the direct mass measurement and the discovery of nearby examples make it more solid, which could raise that row's P | *Have*; update row 195 |
| BAO–CMB tension and implications for inflation (PRD) | Combining galaxy-clustering data with the microwave background shifts a key number used to test inflation models. Related to row 193 | Maybe a line in row 193 |
| Second CHIME catalogue of fast radio bursts (4,539 bursts) | Data release; row 151 is the fast-radio-burst entry | Skip |
| COLIBRE simulations; NE2025 electron-density model; Euclid quick release | Tools and data | Skip |

## Electronic, optical and magnetic materials

This OpenAlex category is dominated by terahertz and microwave "absorber" papers with suspiciously uniform citation counts. Only the 0.16 K refrigerant (see picks) looked like a candidate.

## What the filter removed, in case it matters

Reviews and compilations, self-citing repository documents, paper-mill journals, and anything with an arXiv preprint from before July 2025. That last rule dropped the CMS W-mass and muon g-2 papers (rows 115), the DESI first data release, and several quantum-computing papers from 2024–25.
