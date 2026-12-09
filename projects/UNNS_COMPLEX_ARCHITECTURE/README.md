# UNNS Complex Architecture

Intrinsic Complex Architecture of the UNNS Substrate (ICA-I) — UNNS Research Collective.

ICA-I studies the elementary nesting grammar on the nonzero Gaussian integers: an edge x to y exists when y = x(N+1)^2/N for a label N dividing x. The programme asks what the unlabelled nesting graph determines: identity, symmetry, orientation, arithmetic, and where logical accessibility stops.

## Releases

| Release | Theme | Theorems | Status |
|---|---|---|---|
| `ICA-I_v001` | complex nesting foundations: accessibility, degrees, rigidity | T01–T22 | Frozen |
| `ICA-I_v002` | directed 3-cycles and reconstruction | T23–T28 | Frozen |
| `ICA-I_v003` | uniform intrinsic arithmetic, locality obstructions | T29–T44 | Frozen |
| `ICA-I_v004` | symmetry, complex orientation, logical accessibility | T45–T56 | Frozen |
| `ICA-I_v005` | arithmetic synchronization and odd-core architecture | T57–T67 | Current |

All releases are in `02_THEORY/ICA-I/`; the release table is `02_THEORY/ICA-I/RELEASES.md`. Each release folder contains its theorem register (`THEOREMS.md`), proofs (`proofs/`), source code (`src/`), tests, outputs, a verification report and a SHA-256 manifest (`CHECKSUMS.sha256`).

## Folders

| Folder | Content |
|---|---|
| `00_SCOPE/` | research objective and architectures |
| `01_REFERENCES/` | read-only reference collections |
| `02_THEORY/ICA-I/` | releases v001–v005 |
| `03_SYNTHESIS/`, `04_MANUSCRIPTS/` | reserved |
| `05_ORIGINS/` | provenance of the programme and of each release |

See also `SOURCES.md` and `CHANGELOG.md`.

## Reproducing the verification

Requires Python 3 (standard library only). From a release folder:

```
python src/verify.py          # full verification
python src/verify.py --quick  # reduced ranges
python tests/test_v005.py     # unit tests (test file named for the release)
```

`RUN_VERIFY.bat` runs the tests and the verifier on Windows. The v005 verifier also checks the SHA-256 manifests of v001–v004. Corrections to frozen releases are recorded in the later release (`CORRECTIONS.md`).
