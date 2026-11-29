# Take 86 replay

From the extracted study directory: Linux x86-64, Python 3.10.12, packages pinned in `requirements84.txt`, GNU taskset and a C++17 compiler (recorded GCC 11.4). No checkout, network, GUI or simulator required. Each process is pinned to one allowed CPU; independent output generators may run in parallel. The CSG, BLAS and compiler versions matter for exact bytes.

    sha256sum -c SHA256SUMS
    ./replay86.sh
    sha256sum -c SHA256SUMS

For a clean replay, copy only the Python sources, C++ source, executable replay script, dependency list and frozen inputs (see manifest) to an empty directory. Run the script there. Byte-compare the 16 generated JSONs to the originals. The regression script checks both positive results and counterexamples; a successful replay **reproduces a rejected exploratory installation**. Do not use these study checks as a Gate.

| Output | Role |
|---|---|
| phase-pairs86, local86 | Sampled all-stock pair ledger (no contact whitelist); aligned head residuals and crosshead bound |
| interval86, relief86 | Continuous designated non-contact rows; separate rocking poses comparing plain and relieved heads |
| yaw86, sphere86 | Continuous own tail/eject-drive pair enclosures; common-sphere upper and simultaneous lower |
| frontier86, neighbor86, register86 | Full registered broad/interval sweep, exterior SAT, working/contact audit |
| handoff86, drives86 | Dog sequence, q/depth and torque hypotheses; expanded reducer losses and eject-drive regression |
| bench86, service86 | Continuous straight swept service volumes, driver/screw and other assembly probes |
| material86 | Independent positive-radius bridge / gearbox case collision witness |
| package86 | Installed geometry/weight ledger; static support-polygon sensitivity |
| eject-search86 | Replayed historical cross-section layout search; not a signed distance or the selected-axis proof |

All lengths mm, angles degrees, force N, torque N·mm and overlap mm³. Geometry is explicit in head86/body86 and routes86; x points toward coupling, motor azimuth from +Y toward +Z, own yaw about Z at (−30,3.05,0). One Kin has 307 stock entries. Mating tail parts are duplicates only in the registered audit. `export86.py` is an optional OpenSCAD polyhedron exporter; historical trial/search helpers are included for provenance and are **not** design evidence. The final unit is not rebuilt by running a clock optimization. Frozen Take 85 data remains upstream evidence. The top-level Graft report is a base-plus-86 snapshot, not a replacement for later takes; append only the supplied entry when combining studies.
