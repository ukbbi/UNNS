# Editorial changes

Process remarks and literature remarks were reworded for the repository in releases v001, v004, v007, v008, v010, v012, v013 and v014, and the mathematical notation of all fourteen theorem registers was converted to a form that renders on GitHub (inline formulas in LaTeX inside backticks delimited by dollar signs, no vertical bars inside formulas, no unicode or plain-text approximations of formulas). Statements, proofs, constants and results are unchanged; each register keeps the same rows, identifiers and status entries. Verification scripts are changed only in comments, in variable names and in the names of two recorded checks (in v007 the comparison with reference values is now `D1_matches_reference_values`; in v014 the check on the L = 32 example is now `A2_example_L32`); the recorded verification outputs of v007 and v014 carry the same renamed keys, and no check was altered. Where a record was recompiled, its page count is unchanged. Every other file of the folder is byte-identical to the earlier state.

## What changed

- All fourteen `THEOREM_REGISTER.md` files: notation conversion as described above.
- `CURV_I_v013`: the first literature remark now says only that preprint claims of the sharp extension estimate, among them arXiv:2611.11060, are not examined and that nothing in the record depends on them; the remark on the weak-type target is phrased impersonally; the closing section is titled Status and uses items A to E; the register caveat is shortened accordingly.
- `CURV_I_v014`: the closing status paragraph says that arXiv:2611.11060 has not been audited and that nothing in the record depends on it; two references to a source example and to a proposed statement are removed; the register caveat is shortened.
- `CURV_I_v007`: the comparison with reference values for B = 50, 150, 300 is stated directly with its tolerance; the check is renamed.
- `CURV_I_v008`: the abstract records two negative points directly; the remark on constrained generation no longer refers to a source of the expectation.
- `CURV_I_v012`: the remark on the direct route is retitled and no longer refers to a proposed route; the abstract no longer says an inequality was proposed.
- `CURV_I_v004`, `CURV_I_v010`: one register note each is reworded.
- `CURV_I_v001`, `CURV_I_v010`: two comments and one variable name in the scripts.

## SHA-256 before and after

```
CURV_I_v001/THEOREM_REGISTER.md
  before c51ebe19e070967c63fb015a5d364c2dd6d5711b947fdd8447742a0f2adfce32
  after  1f7fa02bf72bef63d7daf7ab087f8530f457093678eca14d054d3b53785d642b
CURV_I_v001/curv_i_v001_verify.py
  before 71c6f96db5a3411fd034ed5b94aff224eef4d5d67d164ef373f33e4966e04693
  after  2e256a7e1bd8e194b282ba3ff05fb6148108f78295e0d5bec19d295fc0e637e9
CURV_I_v002/THEOREM_REGISTER.md
  before 6f520130191f2dc0bb9c1553900eccd4075b49514b3b8dfc63dc2c1800ff2499
  after  5860626cb9f2ecd22828a21473b5b10e93bb882eb74a28d5cc8f1619e94db96f
CURV_I_v003/THEOREM_REGISTER.md
  before ccc25ea457d73e36ce4f6326dd8058ec8768153a0fe248ec593056d173960e14
  after  2a7cf48e77cea14f3214a7e5592c413a07271bff40e3d0b9dfacb1f36a8ddc6a
CURV_I_v004/THEOREM_REGISTER.md
  before c8ea0f2063f7d737e5f2b00eb289311ebbf94dc75ad712d0d60494d5f133ddea
  after  2f05a93d9e646beafc139e356999da8d9b9c5696477b54a2d6294219c8674564
CURV_I_v005/THEOREM_REGISTER.md
  before d79362984bbb5b494658642dd55b270fc6491d93b6a9711f92970ea3709b40c2
  after  4f0d65cc7fb2f0ba548697dcb21d528819edbd5176c9a1153c04ea4691a11451
CURV_I_v006/THEOREM_REGISTER.md
  before b6ca39eac8f62bc20c1f13c30c14ac465cbcaa317e2c0047f5819f0dace6b6a0
  after  d821f68324bbbbc637cb344a39d81be95f1bf70fab4a6791d7302ef9fb0177e9
CURV_I_v007/THEOREM_REGISTER.md
  before 4be647cf14ba35334019814533dedcb4adad59653b97ba329c798c4c7728b74d
  after  54e7a0de56d8931c4c2634d25d07b6545c858c691ebedc0990cf1cddfc852c2a
CURV_I_v007/curv_i_v007.pdf
  before deb34e99e9249ee1e621f596a99ce81eab3960d76dcbdcba81bb682094db1f0c
  after  a9f1c731e4c85f2224cd772046b7520fe88255ec5c16cee4e8ab5f2ff4a79636
CURV_I_v007/curv_i_v007.tex
  before df9f422e5b8ccf129922333f192d3a233e5568e0c9cfe05cb5dc36c5b63b1d90
  after  01f6e234711ae0e78f2fa07bcfe443bc9409df391b24c7b68f2ba2fc69ce02ae
CURV_I_v007/curv_i_v007_verification.json
  before 2c0d4d72dd98acb08994c3bcd6e6d70672130d8add2ec416446e5a24c2bf8c11
  after  486101bd8e850ffba465858f364ded8038cfdf740a19d78d2ae0a9e6c358445a
CURV_I_v007/curv_i_v007_verify.py
  before 27dda52ca683d4115414f26fc2771e32a22af2c61e2ac02f5e55d8f9fd83da30
  after  347ae359754ff553dca9c35bc22a201dd7856fb00affbd7107829233054172da
CURV_I_v008/THEOREM_REGISTER.md
  before d5e27168e810a8b10f2cc327c7068752672cb05a1dccd2723e76f7b81745e0c5
  after  40284586ffe94b085651ff4edc4a1ebd9ef339c94dafa81292ac8a8f229ab0ed
CURV_I_v008/curv_i_v008.pdf
  before a5242c81f1b14bf7b9bbc109c40ae002709e5c408d9598498f6f82f241c03525
  after  511e7a8f3217dca50db79850232989819b3acdcce398c90f8f4e4895895cbaa3
CURV_I_v008/curv_i_v008.tex
  before 3da58bd9f6da8fcb0bd5de12e5f53ce2aaa09ed3f7ed7c01141ba0dc0d9dd86b
  after  3c4ae2e343d170e0da5338e70732fef153716331a069869a6fa791dabb7b71c8
CURV_I_v009/THEOREM_REGISTER.md
  before a83dcf864f35a8a074dbc67f4313643b11bbdfb9a33ea370565d35122a91032a
  after  1aebf9bb5b4e7b3f5932f237293ce9af67bc2f4833a2639b2b120a0d5cdb2224
CURV_I_v010/THEOREM_REGISTER.md
  before ff5afb6cfe889467b53665c5730a6a7ec4db735413bfbbcd882a54d7ceb467b6
  after  47b00ceab887754c6fcb07e93a705560fb8e2437c057a501bd8b71ab54ec8663
CURV_I_v010/curv_i_v010_verify.py
  before 5513cfaf28c5a952c1566cb412261149d16954338b3233b4f5eb6adeb379c1f3
  after  50b88a22a21a7c2d0fed89bb0de1b6b107bc29c74e11c9b41f394f0cbd54bb04
CURV_I_v011/THEOREM_REGISTER.md
  before 57a1bc4910c9d548c4763fb8a9b4538223138b9b059bfc9fc7b88866b7a70dd2
  after  91a7d84bed275070efe3bb2d429c30750c64ad0216e0588d218c489b7f0f810e
CURV_I_v012/THEOREM_REGISTER.md
  before 666af3665fc3057a2c1d58167e85e8ace1b408f9cc6642bf7ea79fcaebe0a913
  after  6dd52234e597b5cd15a7efcb99ba2aa52c1ee8c3cbfb31a99e1c91fcadd79bdc
CURV_I_v012/curv_i_v012.pdf
  before 17b7f288b91b5ae3f2377d803e8ee4bce2756eac7300b492e7b509c0798d976b
  after  c6b394ae506bcae024bca6e20a75bd9a615aea76b0d677222dc39ee8b3c0c1c5
CURV_I_v012/curv_i_v012.tex
  before 5a5461cca54a5a20e1b953fac5c6f84bc4dee16814209ee7860e2590f0fc35db
  after  c0b129e5964c9f95c5ee83a0aa6198f95a09999198f0a226379b824a15ab1ec2
CURV_I_v013/THEOREM_REGISTER.md
  before 259855f54c1c65455f5c4e602b79a00e7f3c61a0ebd35d1f58ef79aa8253488a
  after  d2f575af68c5dfed2ba52d5cdd478a35e39eb2c0270ade302137264be645dacf
CURV_I_v013/curv_i_v013.pdf
  before 404adaefa89aa541b8ae63b2eb9a3fb02a93603680333f15fda2f0725767602a
  after  75fc99a7941483b3509116da8960d78fecb5f64a2bf99d900038e3ce4069014b
CURV_I_v013/curv_i_v013.tex
  before ef1265c5501a8049710b1e6949330d7655da788e3310da438f8dbb8e89765557
  after  083f9b77d9f1fe67adf1e0c6150f61075b25c5c3aaa594c231ba6714128226e4
CURV_I_v014/THEOREM_REGISTER.md
  before 9f295431ccb93160ae9c7887306392c5f360b1f1b6f394f1573c410cfe7e5f7a
  after  7548f5cd9b2cc81102f37c94037c27afcf0274f64252ec757d46f9367979599b
CURV_I_v014/curv_i_v014.pdf
  before 1bfd797c3e33cd3c2a5c345844eed314cf61514f883ab4b984be65481388b658
  after  2b5403c267c4b8c0ca9f1a556391f30d4499cd7051a7cbf0a4b87cd7c6909306
CURV_I_v014/curv_i_v014.tex
  before edc88232b8b14221c4d0458d6ac9136824bb782ba79204ca570d44b70b038405
  after  013a9d1006aeaf00bf09871efd2e0bc449e370002e8e48b53af5025ec77f2b67
CURV_I_v014/curv_i_v014_verification.json
  before 7c72295c81b2ddde5c01a497d6861553af3630f4c55ba0a74c1e90306cc5ad5b
  after  dc5137d500e1a57d11cec7528a94c2be1bbe3d04c8e353639c30e2f11b28507e
CURV_I_v014/curv_i_v014_verify.py
  before 490b8c47a96e82cf6460c1a537931d22b347b9344c3cb1cf77fd92f810ab3460
  after  7b2e52b8effa3bf6f17dc7ab372ba03d4dd3ecd691df0d6e24e84c4d11b44dd5
```
