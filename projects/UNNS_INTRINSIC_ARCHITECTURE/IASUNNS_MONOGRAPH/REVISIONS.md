# Revisions of version 0.4

UNNS Research Collective.

## Revision 1 (5 December 2026)

The LaTeX source of version 0.2 became available. The Introduction and Parts I-II of version 0.3 and 0.4 had been set again from the version 0.2 PDF. They are now based on the original source.

- Comparison of the two texts: the statements and proofs agree, apart from the changes introduced on purpose in version 0.3. The other differences were typesetting, label names and the drawing code of figures.
- Restored from version 0.2: text, figures and labels of the Introduction and Parts I-II.
- Retained from versions 0.3 and 0.4: the principal results of the Introduction; the decidability argument in the proof of Theorem 3.3; the statement of the analytic hypotheses in the conclusion of Part I; the proof of Corollary 6.4 through reconstruction from one known coordinate, with Theorems 6.5 and 6.6; the conclusion of Part II.
- No statement, number of a statement or review state changed.

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `manuscript/introduction.tex` | 5d5498f66eb58c96a1472a254d3fbde028af645f4c9f1e8a3097c0b530de30c5 | 310f4a960409f21b188ad3ca32be7a67ef81c9157ad30c0b263974d25441d405 |
| `manuscript/part1.tex` | a91edac03b06b9adaa8aeea35eb88f04a02ac229e456b338bdfad7a7bcb0f189 | 4e5f5e10fbc88ad092480bd0c13f15d8313ff218f1bb138faa341942c524cc65 |
| `manuscript/part2.tex` | f047c4fcfd607e0fdb91b17e48836e9481b23efd51ef3f3c1654d28e556bf2a7 | 0dee7d44e006fe7171d128df577b8aa5e94313ad89fff5962f0c71d8037b428b |
| `manuscript/iasunns.pdf` | 6a061f7ef3451a7f9e6e0d21ef0ddd0a197e7b2477e3287605633468d7c8e477 | 2616a7d0a1d73b2c96e6ed9d3d0696de9eeec9b34ad0aa621ecf4c4a8cc283cc |
| `review/R04_PART_IV_NOTES.md` | efe879b92afc0c7532782b15affc376ed22b4d6c347e88ccaea9152a89dc79b7 | d52d6e5b8f82d346826ac866544aa2f300a2f2517b275858eb646d40061fd6d9 |
| `README.md` | 9d033b5f5ad169c056b6bb257367df044313684ddda4d039bfc29cfe4b2af76a | c9b61b5ade277af2cde7ffb8dd8de34fc3e49b2d7dc9ec011d635971e2ca009a |

## Revision 2 (5 December 2026)

A new finite-check script for Part II, `src/check_part2.py`, was written because the earlier one is not available. The manuscript is unchanged.

It checks: upper and lower covers and the cover-count formula (k = 2 to 5); the valuation facts used for image labels; admissibility and common endpoint of the two routes with large moves, and the coefficient argument; the recursion of the controlled enlargement for small cases; the q-adic move, the counting equation and Hermite's identity; the data of the valuation figure; the edges of the ball figure; the table of estimates a_R, recomputed; reconstruction from one known coordinate on balls with hidden names; and the exchange of primes under divisibility. All checks pass (222194 assertions). An altered table entry and an altered figure point are each detected.

The enlargement is carried out for the arithmetic claims only: for an unknown automorphism the proof also needs the move to be sufficiently large. The checks do not test rigidity or any other statement about the infinite structures.

| File | SHA-256 before | SHA-256 after |
|---|---|---|
| `README.md` | c9b61b5ade277af2cde7ffb8dd8de34fc3e49b2d7dc9ec011d635971e2ca009a | acc2c609485710b4f206b2a6e5cf82f624686cc76753fc0b0080743f9906ebab |
| `review/R04_PART_IV_NOTES.md` | d52d6e5b8f82d346826ac866544aa2f300a2f2517b275858eb646d40061fd6d9 | baca8f621e56bab9f79f53b87f8a89c464417f2340ac2af2f5ae05f7e5026fc0 |
| `src/check_part2.py` | (new) | 72381a306ba10c438d47bc737b93a69fd762c88752006eacea317672f2ac40d1 |

## Version 0.5 (5 December 2026)

Part V added. Refinements to version 0.4 material, following the review of version 0.4: Theorem 15.3 in both directions; Corollary 15.5 added; three passages of Chapters 12 and 15 corrected; principal results of the Introduction extended. No release statement changed and no review state changed. The numbers of earlier statements are unchanged.

| File | SHA-256 in version 0.4 | SHA-256 in version 0.5 |
|---|---|---|
| `manuscript/iasunns.tex` | 21e1428b1aa2502ae753d941762648ecf2cad95b2726224eb8a4814c2472706b | 2b3ff10ec473732f9a91e05fa108bb930e9186ef9351c1c6942426ca3d92da15 |
| `manuscript/introduction.tex` | 310f4a960409f21b188ad3ca32be7a67ef81c9157ad30c0b263974d25441d405 | dc90207457f7b6defbb9de876ec7deeada2b3cd13ee34d2dd92c2d69185c03be |
| `manuscript/part4.tex` | 9756e2cf637a75de9dc2ff7d0e0713cb6b4fc368d194dd306818ef7069453c0d | 158f105e209460adfb990bdeadb79aa68c323f709a0f1277a423fb7e122f42b2 |
| `manuscript/part5.tex` | (new) | d4b5d338037404eeb6c9e0da9dccad5108ad23ebf18f8673d5df80e29a5144fc |
| `manuscript/iasunns.pdf` | 2616a7d0a1d73b2c96e6ed9d3d0696de9eeec9b34ad0aa621ecf4c4a8cc283cc | d1c813bf0e1dfe29fc2698078b0937637b9ff6e06d942b6eb45418afede2d931 |
| `registers/MANUSCRIPT_CROSSWALK.csv` | 4da16807b0e327c53cd1624e2191c716a2f820193dcb99f6d8a50e4635342ab0 | 647a5f2e617fe195ba8e1e381684eade1f566662fb3cdd12d4617190ae9be6e9 |
| `registers/NEW_RESULTS.md` | 03d1127cd4fbc46ddeb2df9d474fd8456d1dcd7811cdd3b71f522c6e9d57480c | 5a746e149cbe0e6e34a9e980a888070d71d82c572da9129b59948dfdbfaf9562 |
| `editorial/ARCHITECTURE.md` | 205ad89486afd95ca3fb55208f59dbbfa4bc3802b81ac85ed46a931813c2aaa7 | ad8e4b0423ffeceb84c5084582441b3733c23b1deb11eef2b8882a587512edbd |
| `editorial/NOTATION.md` | b3aad1dcc4758fe0792992e586a79493cd226a3068125aee5b74f3a1b06c7835 | 307890ad61ddf499e553a8ca967f528e3639108c4030a40488ce3a1753b5a7f3 |
| `review/R05_PART_V_NOTES.md` | (new) | e5af1cbf1fb105eabd54b430173a7ec6754b4c1cf653880934dd808b90fa3e75 |
| `src/build_bib.py` | 6070740ea9ce48f865f131d18a916bf48e5c3f49e3bd078141b0e44dfa8de91a | 1c144083c5a0ed171f58b9cfd8347c9360cd241db8b7dd4b70ead642d2beff36 |
| `src/build_crosswalk.py` | 9d0e2bba0ed1d681462825a7b548e2ec643989ddc7faacaffdc7f7160d0f37de | 314db23d7df7c88a9703dfb48fca08ed2eb0c233466ee134bfce35e5820b576f |
| `src/obs.py` | (new) | b4534f1024aae71dff5d2e0cf5f61dcf0c97059472d702c0caf92b216e052b47 |
| `src/check_part5.py` | (new) | 37ca4aa20b64324ed8593f9566db340dfa27164034ec813311bf9f655229ad63 |
| `README.md` | acc2c609485710b4f206b2a6e5cf82f624686cc76753fc0b0080743f9906ebab | 1bb276a53fe8cb984b2fb812944cec328b9d904beb682e9f54a0581a5d88cb0c |
| `manuscript/references.tex` | 920efea5434828035276c3794e43dcdab6235437f6a5088c3125436cd6d0978c | 4622893f73a9b7e8d1a7e69bb594c2dd1d0fb9ab33648b10a9600427689827f4 |
| `manuscript/references.bib` | 896633d35ac4b34f64732ab4fd354060cb817125aa65d72bd63a65e66d0409d3 | 289beae1f632da85af35000ea8e92e542558a76463d233de04711ac79d36a1c2 |

## Version 0.6 (5 December 2026)

Part VI added (Chapters 20-24). Refinements to version 0.5 material, following the review of version 0.5: Lemma 19.1 restored to the strength of the original; wording in Chapters 17, 18 and 19 corrected; two supporting remarks of the originals restored in Chapter 19; a paragraph added to the conclusion of Part V; a sentence of the Introduction on nesting as a central theme and one on the classification. A register of the foundational collection added. No release statement changed and no review state changed. The numbers of earlier statements are unchanged.

| File | SHA-256 in version 0.5 | SHA-256 in version 0.6 |
|---|---|---|
| `README.md` | 1bb276a53fe8cb984b2fb812944cec328b9d904beb682e9f54a0581a5d88cb0c | 768002df865e03d1e7b45206ea394f69be516d993184341ff6780951b08e9e82 |
| `editorial/ARCHITECTURE.md` | ad8e4b0423ffeceb84c5084582441b3733c23b1deb11eef2b8882a587512edbd | 492b27feed511be4f9672d1eadc8f167290885392b55589d7105ec948601fcdc |
| `editorial/NOTATION.md` | 307890ad61ddf499e553a8ca967f528e3639108c4030a40488ce3a1753b5a7f3 | 8a861793c2ae841ad468b31dfffee5a24abb5c86b9e69c059b9630e64421e855 |
| `manuscript/iasunns.pdf` | d1c813bf0e1dfe29fc2698078b0937637b9ff6e06d942b6eb45418afede2d931 | 743b5c382d2a06fcebccaae125afcd47e313a756c47f9f0ad14814e701ee86ad |
| `manuscript/iasunns.tex` | 2b3ff10ec473732f9a91e05fa108bb930e9186ef9351c1c6942426ca3d92da15 | e4ef0aebbd5cf2394ee0c615324fd6f1b99b5274208c6c29b1a65c4650760d32 |
| `manuscript/introduction.tex` | dc90207457f7b6defbb9de876ec7deeada2b3cd13ee34d2dd92c2d69185c03be | 652599b9b6bb659eb0ab316ff9c593faab87f73d9212a304c42c8564516c0dd1 |
| `manuscript/part5.tex` | d4b5d338037404eeb6c9e0da9dccad5108ad23ebf18f8673d5df80e29a5144fc | 1adca4ca45783ee463e65f4ce563df11ddc973f909bd95b355d7cabe6f18921c |
| `manuscript/part6.tex` | (new) | 490c7c095d4a61dd5cf5b1b33449ae0e78992431ac0bc38edbdec5df2ef3c58a |
| `registers/FOUNDATIONS_COVERAGE.csv` | (new) | fff7ed1659f64210364f4f76499d02a5bb0efc6bdd8fb9fad5505dd9c599c736 |
| `registers/FOUNDATIONS_COVERAGE.md` | (new) | 012b2ee025374c0d727fddb2376a858a23e3c4201d5d5886f612cb80e3b4859a |
| `registers/MANUSCRIPT_CROSSWALK.csv` | 647a5f2e617fe195ba8e1e381684eade1f566662fb3cdd12d4617190ae9be6e9 | 0fb13d2b772dc1b6bbc15f40f6dd9592851f6168acd2e7d8f0efe1578e312184 |
| `registers/NEW_RESULTS.md` | 5a746e149cbe0e6e34a9e980a888070d71d82c572da9129b59948dfdbfaf9562 | 7ff3c165e70d52b89a9f508efd62c5efdbab69285babdf884dad9462d5ef0c7f |
| `review/R06_PART_VI_NOTES.md` | (new) | f5699239ef7e256fd9bea0b80f745b4f8efac1cc254c3fe6c3655177f04e05d6 |
| `src/build_crosswalk.py` | 314db23d7df7c88a9703dfb48fca08ed2eb0c233466ee134bfce35e5820b576f | 9fe4b5677fc3c157ec32ded5f21df76186237fa9ed20c778109267f8607f2571 |
| `src/build_foundations.py` | (new) | 4dafd49ac3d4041e738ebefe333718dd61e8eda5b453817e6a87322aac227313 |
| `src/check_part6.py` | (new) | 012e9dcf3196ef704f3a2c99766c22acfaec73a4a72eb5d337560b444c1368d3 |

## Version 0.7 (5 December 2026)

Part VII added (Chapters 25-30). New sections at the end of Chapter 17 (finitely many primes) and of Chapter 21 (doubling). Following the review of version 0.6, and after comparing Parts I-IV again with their sources (`review/R07_AUDIT_PARTS_I_IV.md`): trimmed material of the releases restored in Parts I, III and IV, including a stronger form of the transport theorem and of the remark on abstract copies; wording corrected in Chapters 21, 23 and 24. The Introduction extended. The foundational register resolves all 90 records. No review state changed. The numbers of earlier statements are unchanged.

| File | SHA-256 in version 0.6 | SHA-256 in version 0.7 |
|---|---|---|
| `README.md` | 768002df865e03d1e7b45206ea394f69be516d993184341ff6780951b08e9e82 | ab91a2a0016cc4aae4e61fe432f034c2ce52e9577fc91f52b1eb6187031ad5a0 |
| `editorial/ARCHITECTURE.md` | 492b27feed511be4f9672d1eadc8f167290885392b55589d7105ec948601fcdc | 09ecbb602ba523e6d8677f1a580b626ba2e25220b09143c12cc6307d765fea39 |
| `editorial/NOTATION.md` | 8a861793c2ae841ad468b31dfffee5a24abb5c86b9e69c059b9630e64421e855 | 6f1f698a2cd018e6df4cb4c03e60f18e1f87d155115703bc0c082e7a72b2eac3 |
| `manuscript/iasunns.pdf` | 743b5c382d2a06fcebccaae125afcd47e313a756c47f9f0ad14814e701ee86ad | 6c9b233ce3036a7008a0ba3e9242b94fe423dc65b0735eb2d8462e24289df5fc |
| `manuscript/iasunns.tex` | e4ef0aebbd5cf2394ee0c615324fd6f1b99b5274208c6c29b1a65c4650760d32 | d2b16b379c69d6a1c01739feda6dc774429f1be1f40fee9ae8afa7ba78e086bf |
| `manuscript/introduction.tex` | 652599b9b6bb659eb0ab316ff9c593faab87f73d9212a304c42c8564516c0dd1 | ec48cfc023a21e19da1cbe8c6adf960f1829f4ca68d8db3a9785d9e7167e3a20 |
| `manuscript/part1.tex` | 4e5f5e10fbc88ad092480bd0c13f15d8313ff218f1bb138faa341942c524cc65 | 0cbd963ed8a7bb4e81ef0e66517c244cf585cff7ea6dd94ef3d67e3abfd93fab |
| `manuscript/part3.tex` | 5eab362257c849a9d3d319cff1e25fad535b8618828480ebc32102364d5e9f1a | ffadedfd5b067c15398304ef1f236605ea86e9555ccb239f0cb7f1ba96d66aaa |
| `manuscript/part4.tex` | 158f105e209460adfb990bdeadb79aa68c323f709a0f1277a423fb7e122f42b2 | 8a97cc7d8029eec99f545630afacaead21ae1253883a11ce006d035dd4474bc5 |
| `manuscript/part5.tex` | 1adca4ca45783ee463e65f4ce563df11ddc973f909bd95b355d7cabe6f18921c | 1b0905db5556ff87c620fb5295a53799ec0ca1904a5d7024d507fc60cdaa2181 |
| `manuscript/part6.tex` | 490c7c095d4a61dd5cf5b1b33449ae0e78992431ac0bc38edbdec5df2ef3c58a | 327b9577dfd836bc4ac58647df7ae624759299bfc7ce070de79372386f05231a |
| `manuscript/part7.tex` | (new) | 048024de3cca0b1730773cbbac068b73f22f1336676f8e7dd6f2169d546e14dd |
| `manuscript/references.bib` | 289beae1f632da85af35000ea8e92e542558a76463d233de04711ac79d36a1c2 | 2282ec745900cdbef36cbe6da2d654d9d04e697052929e1b6d79d9039a0fec59 |
| `manuscript/references.tex` | 4622893f73a9b7e8d1a7e69bb594c2dd1d0fb9ab33648b10a9600427689827f4 | b199019b66e96f1445e194a714cf15debc9a23c2b7c4cfd1eed6e22d270cd812 |
| `registers/FOUNDATIONS_COVERAGE.csv` | fff7ed1659f64210364f4f76499d02a5bb0efc6bdd8fb9fad5505dd9c599c736 | 53d50bd2021236ca7966f9f3cccd1fc306c38dc610bafe644259a697f61bf03f |
| `registers/FOUNDATIONS_COVERAGE.md` | 012b2ee025374c0d727fddb2376a858a23e3c4201d5d5886f612cb80e3b4859a | 90d9fbfb51191021787f4b4e283cb14746c8d371db5b37f22c88049673c98b66 |
| `registers/MANUSCRIPT_CROSSWALK.csv` | 0fb13d2b772dc1b6bbc15f40f6dd9592851f6168acd2e7d8f0efe1578e312184 | 7a196302c266d7702fcd226aea941104f89248efbb9c46f272e8356a1993e4e5 |
| `registers/NEW_RESULTS.md` | 7ff3c165e70d52b89a9f508efd62c5efdbab69285babdf884dad9462d5ef0c7f | afef43745ce6db5f2ccfde10dd6aaff9543fcee1c31716785d603fb45200ed1e |
| `review/R07_AUDIT_PARTS_I_IV.md` | (new) | b97145b3068569fd928196bf289d7a45e5a598d45171c51c439cc5638cc68e11 |
| `review/R08_PART_VII_NOTES.md` | (new) | a85a493385fede45e24ac565462101099558fd31c3ebcc9df9f72c4457ca6007 |
| `src/build_bib.py` | 1c144083c5a0ed171f58b9cfd8347c9360cd241db8b7dd4b70ead642d2beff36 | 13d9d557ecb027152ac8b8ab72f116badbfe9631260ec014b5eeb80fbd8da960 |
| `src/build_crosswalk.py` | 9fe4b5677fc3c157ec32ded5f21df76186237fa9ed20c778109267f8607f2571 | 8b714c40786c0337a71c8b26fe9b3959cbda898723f3fc5d9a1dc1f916531c5b |
| `src/build_foundations.py` | 4dafd49ac3d4041e738ebefe333718dd61e8eda5b453817e6a87322aac227313 | 6e766c8c497b94e606cd70dcc56c0df551de15beaee86af3086e156b314fca47 |
| `src/check_part7.py` | (new) | 6003c916325ceea0e4344f56c448dbf90f6db2fe34072533690842c41957eae9 |

## Version 0.8 (5 December 2026)

Integration of the four research branches. Theorem 28.4: the minus sign supplied in the identity for n_2 - n theta. New sections at the ends of Chapters 26 and 28 and in Chapter 30; paragraphs after Theorem 26.1; Introduction extended; wording of internal development terms replaced in Parts I, V, VI and VII. No review state changed. The numbers of earlier statements are unchanged.

| File | SHA-256 in version 0.7 | SHA-256 in version 0.8 |
|---|---|---|
| `README.md` | ab91a2a0016cc4aae4e61fe432f034c2ce52e9577fc91f52b1eb6187031ad5a0 | 01147a717f5ebf4753a9ae547ce8f8b09716245e87118503049b475dd619a29d |
| `editorial/ARCHITECTURE.md` | 09ecbb602ba523e6d8677f1a580b626ba2e25220b09143c12cc6307d765fea39 | dd1fcc0ae87447282630714406de2488ce12ae46dd7f1e2951fce756243d0fff |
| `editorial/NOTATION.md` | 6f1f698a2cd018e6df4cb4c03e60f18e1f87d155115703bc0c082e7a72b2eac3 | 7d49f8fe126f621498834bbf6ac641583df94c69c0cde288d2a8e59cd8143aa8 |
| `manuscript/iasunns.pdf` | 6c9b233ce3036a7008a0ba3e9242b94fe423dc65b0735eb2d8462e24289df5fc | 330d360fbfbd1ffc66db859ed319d4e8a63658a019559173ff7e0294ce2edb83 |
| `manuscript/iasunns.tex` | d2b16b379c69d6a1c01739feda6dc774429f1be1f40fee9ae8afa7ba78e086bf | 48af86494e8b8a5fb8ea9b4ae0d35964b88058f8e63acdca7b9580dea908dc17 |
| `manuscript/introduction.tex` | ec48cfc023a21e19da1cbe8c6adf960f1829f4ca68d8db3a9785d9e7167e3a20 | fc15b4766c407ed2c67c2fa0cd48d2b7ecf36c6174ad80d2da8656a1484fff85 |
| `manuscript/part1.tex` | 0cbd963ed8a7bb4e81ef0e66517c244cf585cff7ea6dd94ef3d67e3abfd93fab | a0541d0149a123c1178d34b3569126bc9ffc8bf4398e7ab245716421c5a3bc3b |
| `manuscript/part5.tex` | 1b0905db5556ff87c620fb5295a53799ec0ca1904a5d7024d507fc60cdaa2181 | 444310c1b7132dfef467477bfbdf646a575a623f0eddf5b7b7ea7912637501db |
| `manuscript/part6.tex` | 327b9577dfd836bc4ac58647df7ae624759299bfc7ce070de79372386f05231a | a6e1356f664ce52d97a984f83b2c87bd4aa2fe8b0f6069640c3c2ab4d832ba11 |
| `manuscript/part7.tex` | 048024de3cca0b1730773cbbac068b73f22f1336676f8e7dd6f2169d546e14dd | 6d555a748de1a681e0ba77058d5987aa8e47b037f1b378ae9f1bfadfa395fce0 |
| `manuscript/references.bib` | 2282ec745900cdbef36cbe6da2d654d9d04e697052929e1b6d79d9039a0fec59 | b0a7340247f7804e3de5a013b9f95cbd1fb9fe6610473db465f7fe0160ea9b0b |
| `manuscript/references.tex` | b199019b66e96f1445e194a714cf15debc9a23c2b7c4cfd1eed6e22d270cd812 | c92ed2553beb60cd5a557ea69b9f3e0efba08b47da1684ef9eedfd2f163cba30 |
| `registers/ATLAS_ACCESS_MAP.csv` | (new) | e4c8e055d98a6d546c10fafaf9d7ad322ff2bfa50d70713122552d9e3eb546fe |
| `registers/BRANCH_INTEGRATION.csv` | (new) | a7c55f23f86b1a99d5d854d652a5e68ec8f3e729fac7c8adbfa9361d5dca7a29 |
| `registers/NEW_RESULTS.md` | afef43745ce6db5f2ccfde10dd6aaff9543fcee1c31716785d603fb45200ed1e | 680b3a8ab059291a4b0dd21a829b756dd31fc5f4153d2e0caffe694830eefb62 |
| `review/R09_BRANCH_INTEGRATION_NOTES.md` | (new) | b7447765c7a091ce1ce4d77a5606f09eb0f678afe6679548b624d606482e7002 |
| `src/build_bib.py` | 13d9d557ecb027152ac8b8ab72f116badbfe9631260ec014b5eeb80fbd8da960 | 7726ac1df0d25f607daaf22d8e119c0e939cef6120408752a98535e30c052b7b |
| `src/build_branches.py` | (new) | 666f16a323292b6febcc798183e7940795a03aab31fb54a1809f5d1e1e2862fb |
| `src/check_part8.py` | (new) | 53032211429add626cfc09ef59ee944aeca2b5488ff296afff5039536ef656e4 |

## Version 0.9 (December 2026)

Mathematical review and consolidation (review/R10_COORDINATED_REVIEW.md). Corrections of wording, single proof sentences and one citation; Theorem 26.7 stated without the symmetry requirement; four candidate characteristics restored to conditional wording; table of principal notation and index added. Review states assigned. No statement number changed.

| File | SHA-256 in version 0.8 | SHA-256 in version 0.9 |
|---|---|---|
| `manuscript/iasunns.pdf` | 330d360fbfbd1ffc66db859ed319d4e8a63658a019559173ff7e0294ce2edb83 | c2c44a71150d75ec1f3891602238c988399b77c804cb79070eb7047bd7c6c086 |
| `manuscript/iasunns.tex` | 48af86494e8b8a5fb8ea9b4ae0d35964b88058f8e63acdca7b9580dea908dc17 | d255d793500b5a5c39ca1253f17d7b491365426fe98cdb479366d08e7983d7c4 |
| `manuscript/introduction.tex` | fc15b4766c407ed2c67c2fa0cd48d2b7ecf36c6174ad80d2da8656a1484fff85 | 8d41f5a5b3cb64c34d9b1180eb4d60f65c19794beb0a11173874002fc4a28e23 |
| `manuscript/part1.tex` | a0541d0149a123c1178d34b3569126bc9ffc8bf4398e7ab245716421c5a3bc3b | 39e7211a65460d7810e5247f2663c22c95a6b0d33bd5ca4028aa54ef328e34ed |
| `manuscript/part2.tex` | 0dee7d44e006fe7171d128df577b8aa5e94313ad89fff5962f0c71d8037b428b | f30c6470cf3fe9d53a141baaff9cdbe9918cc41779df656cfe3db223e75ca811 |
| `manuscript/part2_reconstruction.tex` | 96cac7fd97936c01b10379c9df047ef07faffe787b7cc74f34b7e2c3dd735c02 | 753292cc9f87a40181d05f46ac0aae8c1f883f3f29381c752331fb4465ed0519 |
| `manuscript/part3.tex` | ffadedfd5b067c15398304ef1f236605ea86e9555ccb239f0cb7f1ba96d66aaa | c0c7a5ae84836d47982fe5ff1a3ded91d063238e5614928accd1f50c589dff48 |
| `manuscript/part4.tex` | 8a97cc7d8029eec99f545630afacaead21ae1253883a11ce006d035dd4474bc5 | fdac15a0bb8a662ee9b7a131f982b64d9adf3884bd5e17a3fa5dfb8651ddec96 |
| `manuscript/part5.tex` | 444310c1b7132dfef467477bfbdf646a575a623f0eddf5b7b7ea7912637501db | 7832f95cfa2550efb8a3250060d46382575f1cfd1fe95ef1c56704cdec8ba081 |
| `manuscript/part6.tex` | a6e1356f664ce52d97a984f83b2c87bd4aa2fe8b0f6069640c3c2ab4d832ba11 | aafcfd64e9a226b693dacd12917867ad4c5a7c8d40fefdf53f4d157dc3cc135a |
| `manuscript/part7.tex` | 6d555a748de1a681e0ba77058d5987aa8e47b037f1b378ae9f1bfadfa395fce0 | 5e42c3b13e6e05578ca4b809da6d0f63f3dcb92bd5e387f33852c12cfcee1b42 |
| `manuscript/preamble.tex` | 85dc4f36a8f055f7db7fb94f177a236c5f8a986614fc78d7eb71bae0e443a0dc | c82892f505f8d661eab70a176e5c3eaff0311f985fecc3f134c8c721b632874c |
| `manuscript/references.bib` | b0a7340247f7804e3de5a013b9f95cbd1fb9fe6610473db465f7fe0160ea9b0b | c457d448589c7e62b58140b73ae57f0b8d4c290e80b5347b644cd340a2a68d3a |
| `manuscript/references.tex` | c92ed2553beb60cd5a557ea69b9f3e0efba08b47da1684ef9eedfd2f163cba30 | fdbd4d91658b32d32da2b7d3fb9f663c50ec9020e3669c860423dc264aa18725 |
| `registers/BRANCH_INTEGRATION.csv` | a7c55f23f86b1a99d5d854d652a5e68ec8f3e729fac7c8adbfa9361d5dca7a29 | fa4a133bd2d88bad634bb319c54e3902b194fc611cd5ddabe275ed6cccb5e13b |
| `registers/MANUSCRIPT_CROSSWALK.csv` | 7a196302c266d7702fcd226aea941104f89248efbb9c46f272e8356a1993e4e5 | 0a9f88aa34e962772376c5bdddc7b3631c4e3b2b64708abfeaacc19657c9c6ad |
| `registers/NEW_RESULTS.md` | 680b3a8ab059291a4b0dd21a829b756dd31fc5f4153d2e0caffe694830eefb62 | ad52039dd43a3fbec0bd4493a6a54bea2d3237d4352ce44bef8608e06c2b6859 |
| `review/R10_COORDINATED_REVIEW.md` | (new) | dc39a3929fc0b58aedc9b9f473db65471d428bfa450fdbb999126653ff9b305f |
| `src/build_bib.py` | 7726ac1df0d25f607daaf22d8e119c0e939cef6120408752a98535e30c052b7b | 95bbf6ec24cf422eb8fe0bf0043b696291e324eff3f1196eea121ef279be2f9c |
| `src/build_branches.py` | 666f16a323292b6febcc798183e7940795a03aab31fb54a1809f5d1e1e2862fb | 556b7e7bde7dbc68a69d849e1964145e79efd312dfeff35bbfd7c4e456d293be |
| `src/build_crosswalk.py` | 8b714c40786c0337a71c8b26fe9b3959cbda898723f3fc5d9a1dc1f916531c5b | f0253fb7796e85ebc2954861c2e5defa8b6035c36342ba706fb56a7f21ecfcc0 |

## Version 0.10 (December 2026)

Editorial and scientific exposition (review/R11_EDITORIAL_EXPOSITION.md): abstract and keywords, lists of figures and tables, narrative in all chapters, 33 added figures, cross-references. No substantive mathematical change; no statement number changed; figure numbers changed.

| File | SHA-256 in version 0.9 | SHA-256 in version 0.10 |
|---|---|---|
| `README.md` | 01147a717f5ebf4753a9ae547ce8f8b09716245e87118503049b475dd619a29d | bbc448742bd9887129d2ef99346b79e91ef95c01322f308227b684e4a3f7de4d |
| `editorial/narrative/introduction.txt` | (new) | 265a4c0aebf7745ecaafa7ffbe94b1860614f19689d02c40389d38f386f713b7 |
| `editorial/narrative/part1.txt` | (new) | 3bc6a90652b703cbfa6f3092346baff0f0949c1ed7d55f214fe0f1aacf4fb0ad |
| `editorial/narrative/part2.txt` | (new) | 8fa30d80a3597b800d63d0922124b2934a22de0ebbcf8d8bbc32f7f159802a92 |
| `editorial/narrative/part3.txt` | (new) | e28a3c97514529a6fdb9e31bec1fd474b0d0db3ef665cf0d0d5be2b5a64df4a0 |
| `editorial/narrative/part4.txt` | (new) | 6bd57ffa2f1b2f370091817c51d2a09484ee79d7ed7407348ae80eaa2b4edcc8 |
| `editorial/narrative/part5.txt` | (new) | ce6a0765c2c70332e174bffb7b88fe61887e6cf04d7a82f6a92e643d4674b42a |
| `editorial/narrative/part6.txt` | (new) | a117e0f0e848abee38d4c2a16f014c970f3f7273a4c0548acea8bd3cf83e9812 |
| `editorial/narrative/part7.txt` | (new) | 29b4f4807a5bf52f0cb27356d343a9b43d5793b780c5b7df9108fc2737069b1d |
| `editorial/narrative/z_examples.txt` | (new) | fb61e5b9ab14cc237571b4562b86148b03e33cfb4240fcd33a500b194e89f206 |
| `manuscript/abstract.tex` | (new) | c9b91cfdbd679117b6ba9ef339f05539be6cb257727402e7f4a6ac3c3ff1aa1d |
| `manuscript/figs/absc.tex` | (new) | 666047fa2668e060abbf442cac7f2acfe79276db5ceaa524861beeaa897f6092 |
| `manuscript/figs/anchored.tex` | (new) | 487f2d75bc032e89d05edc7137cdb2333a9beeab5a3f480ed18e40eb0c3d39e0 |
| `manuscript/figs/classes.tex` | (new) | 7d912d4565dec63ea0e057ea067007fb2b3ed85c29bf4595a0cee8402434697e |
| `manuscript/figs/collective.tex` | (new) | 4cd1129013fab9f3119d9586aa356c377bc05d0569173c4025755db227fac16a |
| `manuscript/figs/connections.tex` | (new) | 3fb8d6c6116bd21a88eceef358d75e6d4a37a48304b88601c51d9e51f4b9bf04 |
| `manuscript/figs/conntree.tex` | (new) | 0388f4e3b8edccda2ebafc0f0201551d39fa5996c8cb2d67c201666752fe78a5 |
| `manuscript/figs/corespread.tex` | (new) | 505ef71e17d41f2c2e6448728e4c8658aad76ea256dbe8c3bfb5f812b95978a1 |
| `manuscript/figs/cycles.tex` | (new) | 78b2789d4c2ed597acbf864f6730c61fb15dea049399d5a8a7b07c1b70e1e3dd |
| `manuscript/figs/degrees.tex` | (new) | 3d1a8decc165530c96e850950a706460fd8f6ac63d7501fc343743e2ad292e04 |
| `manuscript/figs/descending.tex` | (new) | a60f1fb2e035879447b4b61416854802cab9d7cff47bb0c86b3556f8abc86283 |
| `manuscript/figs/dmap.tex` | (new) | 047fe25745939b8f744ae55746716b40e0a6401d2c39d5f9e66404d001963eb0 |
| `manuscript/figs/doubling.tex` | (new) | f604c6063440d75c0a4f1c7740c17e35c3afd40b2e8852cc8af27c755d86d423 |
| `manuscript/figs/dyadic.tex` | (new) | c63da7d1632d3d12c245efca8f89c65a9345ad3d583ee224fe8eee152c8dc6f1 |
| `manuscript/figs/embedorder.tex` | (new) | 1b9514ff8141da81dbb65d7c683ac0886fba87374e65f476b5c735dfd51ad4c0 |
| `manuscript/figs/equiv.tex` | (new) | 5d1224a70c434a0b3eedb5a31e0d0a02a57274bf471e188e26e82650b0691385 |
| `manuscript/figs/h72.tex` | (new) | bdd5347f26081d28daa26d12a62f9df7549d86392fe5da886ee416c92bbe10c5 |
| `manuscript/figs/heat.tex` | (new) | cde15c5c515a89433579eabb89e4634dd4578db794bc65e516573a00a373f8d2 |
| `manuscript/figs/leafmove.tex` | (new) | c10c70a72a3f672775cf6cad820010c586f5931a3db0a02f2fc0aedfb15e384b |
| `manuscript/figs/meets.tex` | (new) | 274b8d9320cba233810c6ef82e5c12fbb3caf181557bd28ee0b1b619d7453467 |
| `manuscript/figs/monoid23.tex` | (new) | c64b3888da250ace736fb6d6f78c00829e31c58360ccf2ff3064cc84f92f30a2 |
| `manuscript/figs/near.tex` | (new) | ecae3c8911d25a9ca99d257c00a14d89802d88f0a51af21e87e887eb1f34209c |
| `manuscript/figs/occ.tex` | (new) | 9e743a88025fa843eed1aabc441986985b2083b60696bf150e4a38bfc3116853 |
| `manuscript/figs/orbitmaps.tex` | (new) | 9321d755cf07793e2288c1b0df25b7e496401c13d07fac16fc44f9ff1ad0a150 |
| `manuscript/figs/pal.tex` | (new) | c3016ad1e3a24d293a5bba0b9e969993771cd303e713132fe257ac27b323ccfd |
| `manuscript/figs/pres.tex` | (new) | 578ee72ac8f2dc707eaffe66b5bcd28d865ddcd446ff24ba3bf92917710d00ad |
| `manuscript/figs/primesteps.tex` | (new) | 0b13b6e888aed81232843830b7c67fb67278f30259224ea6bd74904bfaf97870 |
| `manuscript/figs/procedures.tex` | (new) | 70de722a1cf04c12c41e6466d8e387bfd807ae1f155c9b70d18153732025d585 |
| `manuscript/figs/progression.tex` | (new) | 9b899e185ee9d4d978d9010fb674ef36580f63dfefa5d571a3b023639718ec8e |
| `manuscript/figs/refinement.tex` | (new) | 6b3a0c5be28a97593d5b52f5b01ce2ea338c78a31e0c531f2af7d30c2156344e |
| `manuscript/figs/scalecopy.tex` | (new) | 82a290ed65da8fceca2fc610b748e329c18900f42841693121ad492a842bb720 |
| `manuscript/figs/spectrum.tex` | (new) | 6f63ea40d29bc9824a736164b129a77ca02f691fe75228da4ec5a54a4bdd2336 |
| `manuscript/figs/swap.tex` | (new) | 49bcdbe0870e73c7cec153a9e76e4c3d979cfefec7ce2aadffa31d8ba8f34933 |
| `manuscript/figs/upcount.tex` | (new) | 86107d6554470fee07e70609526b4b7c59d596efb125b18db2a2131ff7277ba5 |
| `manuscript/figs/walk.tex` | (new) | 5f70461289bc53092223ebd14e2718a81808eeaffdc6bbeb1335506801ae252c |
| `manuscript/iasunns.pdf` | c2c44a71150d75ec1f3891602238c988399b77c804cb79070eb7047bd7c6c086 | fa6488b5d49d677a7f3c7c7de001abdb1c45319f6a5177969e3e211d895e6368 |
| `manuscript/iasunns.tex` | d255d793500b5a5c39ca1253f17d7b491365426fe98cdb479366d08e7983d7c4 | 036a72564bf0193ac79dbeeaba0bdd2d28bbd9c9164179e58a50eec45ba0cbd4 |
| `manuscript/introduction.tex` | 8d41f5a5b3cb64c34d9b1180eb4d60f65c19794beb0a11173874002fc4a28e23 | 30afe953665757b24e0ec16ff63d3558cbbcf70267a621b8f272e22b1c9bd036 |
| `manuscript/part1.tex` | 39e7211a65460d7810e5247f2663c22c95a6b0d33bd5ca4028aa54ef328e34ed | 5dc5343c1310bd24dcfed0f34e7978f41249d735f69f9b6803182713ba6df142 |
| `manuscript/part2.tex` | f30c6470cf3fe9d53a141baaff9cdbe9918cc41779df656cfe3db223e75ca811 | 7a617775ae040f286ec4952c33a1ac1a17648470d4055178977392bbb83da170 |
| `manuscript/part2_reconstruction.tex` | 753292cc9f87a40181d05f46ac0aae8c1f883f3f29381c752331fb4465ed0519 | 8606665e0a22139fe6ce52add0ab5c4cbd7bf5daac19b64620e01730a4d7e838 |
| `manuscript/part3.tex` | c0c7a5ae84836d47982fe5ff1a3ded91d063238e5614928accd1f50c589dff48 | 621e80f2f585ab1b583ddc7a905900e390596e103c57257ff8d265818bd868a2 |
| `manuscript/part4.tex` | fdac15a0bb8a662ee9b7a131f982b64d9adf3884bd5e17a3fa5dfb8651ddec96 | e7498ccb6c220cdd6c238ecf5bea2de548ca1e9869b467d687dc9873dbdac22f |
| `manuscript/part5.tex` | 7832f95cfa2550efb8a3250060d46382575f1cfd1fe95ef1c56704cdec8ba081 | 597f215b092eaa7c45dd963b9bae21116dc2a1cc6c462bfc72f9cb83fa559ede |
| `manuscript/part6.tex` | aafcfd64e9a226b693dacd12917867ad4c5a7c8d40fefdf53f4d157dc3cc135a | 576879a9caba3aef44e7d3cef7f87150a1722a27bcfe0b6ae14639e59bd2fee7 |
| `manuscript/part7.tex` | 5e42c3b13e6e05578ca4b809da6d0f63f3dcb92bd5e387f33852c12cfcee1b42 | 3362831fd7f0cc6275cdc488a361485efb5f9c60a32f6a98afbdbcba14dde8c2 |
| `manuscript/preamble.tex` | c82892f505f8d661eab70a176e5c3eaff0311f985fecc3f134c8c721b632874c | 013196edec2cd874268ce09650c2d8601d3625ca9fae18f346b41f52ab7ca9ce |
| `registers/FIGURES.csv` | (new) | c5baad04d7154b35d2f53a05afacbdcfe94ee9b10e59bc739d4831f1a910f8a0 |
| `review/R11_EDITORIAL_EXPOSITION.md` | (new) | 8262e55b62518800be17636de23de8ca9f5fcca655cc393e53d8c6ae0b9f390b |
| `src/apply_edition.py` | (new) | 38c6fa7a4f968b947fa27c511cc27169c63db514e434fdb955ec43a3c4169715 |
| `src/captions.py` | (new) | 8b4cdc8d7dd8abd5f178eedd2d0c8bd18e4f2cb4aceefd403b640e64a983b99b |
| `src/check_examples.py` | (new) | ecd0248576910209ab7662c26d8217a456c5cf1d832471e1d60211751da37764 |
| `src/check_part5.py` | 37ca4aa20b64324ed8593f9566db340dfa27164034ec813311bf9f655229ad63 | a167e8e6d99bf07c937382ca31b76c0509541c58e482c9e71d1e61f07586f986 |
| `src/figures.py` | (new) | 098992c0a1977c953c1273eaeb545c62eddbf7ff457880c5cdf2f49ec6188c67 |
| `src/verify_baseline.py` | (new) | 403c97d9cdbf60acb1c67675a4743211246760ac519f2d1e08b3350d3fdd7b61 |

## Version 0.11 (December 2026)

Removal of defensive and anticipatory exposition; Section 30.9 deleted (review/R12_DEFENSIVE_LANGUAGE.md, review/R12_CHANGES.md). Theorem, lemma, proposition, corollary, definition and proof environments unchanged; three remarks reworded; no label renumbered.

| File | SHA-256 in version 0.10 | SHA-256 in version 0.11 |
|---|---|---|
| `README.md` | bbc448742bd9887129d2ef99346b79e91ef95c01322f308227b684e4a3f7de4d | a1f6cd692841928d700dbcdee1450869ae04a144d2e7e97dc92dba99789a3cfa |
| `manuscript/abstract.tex` | c9b91cfdbd679117b6ba9ef339f05539be6cb257727402e7f4a6ac3c3ff1aa1d | 5a895c9fccd6629b771895ce3e70ba946c513f73afe07b5624bf3cb558613d1c |
| `manuscript/iasunns.pdf` | fa6488b5d49d677a7f3c7c7de001abdb1c45319f6a5177969e3e211d895e6368 | fc603726bfafaa7b72ce963f08a2df2ea74209df976558ba73f19e9de632db3a |
| `manuscript/iasunns.tex` | 036a72564bf0193ac79dbeeaba0bdd2d28bbd9c9164179e58a50eec45ba0cbd4 | 18ac20a13a6b4e3e9fccd5b97061b35612aba869fa0d91917b9c292ad66138c1 |
| `manuscript/introduction.tex` | 30afe953665757b24e0ec16ff63d3558cbbcf70267a621b8f272e22b1c9bd036 | e5d945c65579a1f5c4ede2ba3d706783e594f96f69bff3f2f31ba4331b9454ab |
| `manuscript/part1.tex` | 5dc5343c1310bd24dcfed0f34e7978f41249d735f69f9b6803182713ba6df142 | 9efc6c8e8afa816c4a304a96426f4e0f48c9d5a9a9e7d6de511a6b1f0e433ea0 |
| `manuscript/part2.tex` | 7a617775ae040f286ec4952c33a1ac1a17648470d4055178977392bbb83da170 | 8f949e34e59097c3398581bae73ae4410a59f4a6bb49fa63c0ef7e7385cca415 |
| `manuscript/part3.tex` | 621e80f2f585ab1b583ddc7a905900e390596e103c57257ff8d265818bd868a2 | 6d41bcf127326adb856041264415120201788039b0c9ad8faa59d4f99cf2b2f7 |
| `manuscript/part4.tex` | e7498ccb6c220cdd6c238ecf5bea2de548ca1e9869b467d687dc9873dbdac22f | ab434b791da9ae1ffc2d346eaccd99d9638c33c0473abbe784fc8f0735c41fbb |
| `manuscript/part5.tex` | 597f215b092eaa7c45dd963b9bae21116dc2a1cc6c462bfc72f9cb83fa559ede | cdc9795a7f1a92fd19586fa78ce26c3d35cd132038b0edf8b639613aa191a6eb |
| `manuscript/part6.tex` | 576879a9caba3aef44e7d3cef7f87150a1722a27bcfe0b6ae14639e59bd2fee7 | 002410e3864698270cbedb6689e791bb9f913ef14f4a5eb286fc69423cc0001c |
| `manuscript/part7.tex` | 3362831fd7f0cc6275cdc488a361485efb5f9c60a32f6a98afbdbcba14dde8c2 | 3b3c42ec0a93bb37b9511211ef0b70fc3a830fe4f7e5d9f23ad7d69d7816b98c |
| `manuscript/references.bib` | c457d448589c7e62b58140b73ae57f0b8d4c290e80b5347b644cd340a2a68d3a | d3153889b64efb027b91a6abf262c04c2d16bb51b48b3877f18950165ee17f05 |
| `manuscript/references.tex` | fdbd4d91658b32d32da2b7d3fb9f663c50ec9020e3669c860423dc264aa18725 | 94142dd8e083999cfe906a6832b1effa5363b772c405ae5a0017d2a0322db3f4 |
| `registers/FOUNDATIONS_COVERAGE.csv` | 53d50bd2021236ca7966f9f3cccd1fc306c38dc610bafe644259a697f61bf03f | 9bdeb9ba850ea265b45bf03e716955d24b1fcf5598ba5dd680eedc415f6b568a |
| `registers/FOUNDATIONS_COVERAGE.md` | 90d9fbfb51191021787f4b4e283cb14746c8d371db5b37f22c88049673c98b66 | 08e4b8c037185c4e61a9e8b2cf17bf1bc0673291aac50cd8576343e1eab8126a |
| `review/R12_CHANGES.md` | (new) | d26eb544e47b4e904e339ae9959576b5ba70be2d616cdcc1268f13ec599c42d1 |
| `review/R12_DEFENSIVE_LANGUAGE.md` | (new) | bf1b9f149bce7e17f35a19439bd7af193fa8192d7b16aaef9cf71aa26b3b1c19 |
| `src/build_bib.py` | 95bbf6ec24cf422eb8fe0bf0043b696291e324eff3f1196eea121ef279be2f9c | 1b2fb28d60e938f013a724debcd002f6e638c5ece7a423797ebf9bfe1b26304c |
| `src/build_foundations.py` | 6e766c8c497b94e606cd70dcc56c0df551de15beaee86af3086e156b314fca47 | 0ceb3d08c9eb96256db7b1eb2ba42758cf10b49162383e2b08b97fe7128c89cc |
| `src/revise_011.py` | (new) | 9d493393bd7ed54dea6537fdf182db30bc8cd17f028c2e052b82e2227d395462 |
| `src/verify_011.py` | (new) | 4794d0f37141edf4f1dd36a94481a038845382aba908f28eb50e041dad88c46f |

## Version 0.12 (December 2026)

New Sections 30.9 and 30.10; catalogue of open questions removed from Chapter 30, specific problems placed with their mathematics (review/R13_CONCLUSION.md, review/R13_CHANGES.md, registers/OPEN_QUESTIONS.md). No formal block changed and no label renumbered.

| File | SHA-256 in version 0.11 | SHA-256 in version 0.12 |
|---|---|---|
| `README.md` | a1f6cd692841928d700dbcdee1450869ae04a144d2e7e97dc92dba99789a3cfa | 2f971c2418c55bb6cc150493777d7540431e6572ee18df9b91e10f8d060dd876 |
| `manuscript/iasunns.pdf` | fc603726bfafaa7b72ce963f08a2df2ea74209df976558ba73f19e9de632db3a | eb499f5d598012f012f34b32383bd86953d40607340429ec8eceaa82a6ac5169 |
| `manuscript/iasunns.tex` | 18ac20a13a6b4e3e9fccd5b97061b35612aba869fa0d91917b9c292ad66138c1 | 8129474d7e940c86c0677712ae1f6d6dfda549e88df77bf333c137703e521054 |
| `manuscript/part6.tex` | 002410e3864698270cbedb6689e791bb9f913ef14f4a5eb286fc69423cc0001c | 5a617aca6d77386fbcb868eb93931b45d29f184440f99525285163eaf212f697 |
| `manuscript/part7.tex` | 3b3c42ec0a93bb37b9511211ef0b70fc3a830fe4f7e5d9f23ad7d69d7816b98c | de1a1e4fa71b8c566a85f5949ec30804a46febc8ff27a5bc79f634d60d9a5a16 |
| `registers/OPEN_QUESTIONS.md` | (new) | 29e82f7fd13bd865a9921a41c55b064002b4217b6adffbdd7882a85ebfc81dd0 |
| `review/R13_CHANGES.md` | (new) | daaad2e3543d4ab4b855a28a9954e7536390cba7d161f9a809bb50c170ec550d |
| `review/R13_CONCLUSION.md` | (new) | 59a3bedb0274e3861811f8b29aaf32539d60513497adc6d2e879e0a768ff5da7 |
| `src/revise_012.py` | (new) | 3d03e4e94d3bf099f0e700c9f84175f56edd1de6c7a738c23abc1322a36e630f |
| `src/verify_012.py` | (new) | f219e135dae8001f327d9f07ae161977569795042a6102c23811aa50791df137 |

## Version 0.13 (December 2026)

Architectural consequences and a new figure added to Section 30.6; nothing removed (review/R14_ARCHITECTURAL_SYNTHESIS.md, review/R14_CHANGES.md, research_directions/COMPLEMENTARY_ACCESSIBILITY.md). No formal block changed and no label renumbered.

| File | SHA-256 in version 0.12 | SHA-256 in version 0.13 |
|---|---|---|
| `README.md` | 2f971c2418c55bb6cc150493777d7540431e6572ee18df9b91e10f8d060dd876 | 2d3379627edd5d20969258d13b0e418e8df7780e69c1d3e6d82dc6c24226fa9c |
| `manuscript/figs/dimensions.tex` | (new) | 44b1a902fa569986f5c9d3f708f9d0cb4c05f74929b5387ea1e0aeda8f1c5cb5 |
| `manuscript/iasunns.pdf` | eb499f5d598012f012f34b32383bd86953d40607340429ec8eceaa82a6ac5169 | 12f50db9d1df5cfc6b5f000ae602c4ac864b5537cace35ca33af94b4a59d574b |
| `manuscript/iasunns.tex` | 8129474d7e940c86c0677712ae1f6d6dfda549e88df77bf333c137703e521054 | a8b655a02eae721013abc877bf17157b8a89c26d585003e4895d8e7c4caad690 |
| `manuscript/part7.tex` | de1a1e4fa71b8c566a85f5949ec30804a46febc8ff27a5bc79f634d60d9a5a16 | 847a1c0b3eb28d4e6dde0113286c4f07a170de47acac9ecbbfeca7b3e8f3942d |
| `research_directions/COMPLEMENTARY_ACCESSIBILITY.md` | (new) | 38aff4601ba4aa26d73bec1ef6dc63e8a8614b98f04877a8cb3dc76c7cd22b3e |
| `review/R14_ARCHITECTURAL_SYNTHESIS.md` | (new) | 9106557748d1f3edc9f6afb43d27329de86c047fbcb09a6d90aacf56ed0f61ee |
| `review/R14_CHANGES.md` | (new) | 0a9b4615591fb915f42270a53397f6db4503e7bca880227f99a522156ef295de |
| `src/revise_013.py` | (new) | b626d77ca5ee4fb5668c15d2dbf4ed92f18bab8cea6157894f2b7d57bc8f3742 |
| `src/verify_013.py` | (new) | a64b0e503b174db59a632e78da960c0b116f5cbbb272019532bc592849417a5d |

## Version 1.0, First Edition (December 2026)

Localized corrections in Chapter 30, Section 30.8 of version 0.13 moved to research_directions/GENERAL_CHARACTERIZATION.md, Figure 30.3 registered, verification scripts corrected (review/R15_FIRST_EDITION.md, review/R15_CHANGES.md). No formal block changed and no label renumbered.

| File | SHA-256 in version 0.13 | SHA-256 in version 1.0 |
|---|---|---|
| `README.md` | 2d3379627edd5d20969258d13b0e418e8df7780e69c1d3e6d82dc6c24226fa9c | b993b05de336f375f13387ee51cf63397604008f002389ca197427871e328b51 |
| `manuscript/iasunns.pdf` | 12f50db9d1df5cfc6b5f000ae602c4ac864b5537cace35ca33af94b4a59d574b | 53d1653153c7928c5cb89a345b038c263af0afa4b0cd4c1e09d17ab9ca53f571 |
| `manuscript/iasunns.tex` | a8b655a02eae721013abc877bf17157b8a89c26d585003e4895d8e7c4caad690 | 5dde938f64881b69f09969c8775ce8db9d90089b1959604734430179a1e01e21 |
| `manuscript/part7.tex` | 847a1c0b3eb28d4e6dde0113286c4f07a170de47acac9ecbbfeca7b3e8f3942d | 14aa9de28ac043a2cecefc9be895dcf86615c9a4a76d79ba04d5731b94ef4fb3 |
| `registers/FIGURES.csv` | c5baad04d7154b35d2f53a05afacbdcfe94ee9b10e59bc739d4831f1a910f8a0 | ff210c80ed42a70a84116c124bf7d508e61112ba310dda1fa3db7fa85104a270 |
| `registers/FOUNDATIONS_COVERAGE.csv` | 9bdeb9ba850ea265b45bf03e716955d24b1fcf5598ba5dd680eedc415f6b568a | 233a80068d640891391262b1af47c867bd1abb1d197d849674f07e24011324a7 |
| `registers/FOUNDATIONS_COVERAGE.md` | 08e4b8c037185c4e61a9e8b2cf17bf1bc0673291aac50cd8576343e1eab8126a | 121a6c6e5c0816568166ff565aa9a7e23805def909a041b2015940e7260db021 |
| `research_directions/GENERAL_CHARACTERIZATION.md` | (new) | da9c48096e3630f0cbe5f9673ab5bdaaada8949656a1ef70b3b385765cdccaf7 |
| `review/R15_CHANGES.md` | (new) | 2a018d14cde20d3ffe38625ff4f8b7d441d6d382d6efa98c5d2e9e7e855fc0c1 |
| `review/R15_FIRST_EDITION.md` | (new) | b2bd6dfeee9e71961ac2779c3e7c05b642dc9b0828f35ef88f9d674d38885378 |
| `src/build_foundations.py` | 0ceb3d08c9eb96256db7b1eb2ba42758cf10b49162383e2b08b97fe7128c89cc | a26e4db1e2c85fe9ac45215335269702f2628917b305335132b230d199de4373 |
| `src/revise_100.py` | (new) | 8e9aa1cfe3abaee70b906648b31410934837be16df299c5a839b4a397fb83de2 |
| `src/verify_012.py` | f219e135dae8001f327d9f07ae161977569795042a6102c23811aa50791df137 | 2fddcf7749d1f2997c0c7bb9af17421033d67c74492b053e4a22ae47d2d2df4a |
| `src/verify_013.py` | a64b0e503b174db59a632e78da960c0b116f5cbbb272019532bc592849417a5d | ee08d215b8dafd5d6d2b1cf7245d76b729e7985c70374d9a01823a464255d7de |
| `src/verify_100.py` | (new) | a906e4c3b2387f0ca966f179908eabeafdf12dae417f57b445cdd8f7fbdf2545 |
