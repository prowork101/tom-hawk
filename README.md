# BGM-109-Tomahawk | Synthetic document completeness report

Independent desktop sample for reviewing fictional document records, not a representation of the Tomahawk or any onboard software.

All data are fictional. This is generic native Linux software, not firmware, a reproduction of a proprietary product, or an operational system. No affiliation with product manufacturers is implied.

## Project architecture

Synthetic records -> C++ report -> console output

GitHub Actions -> Conan -> CMake -> GCC/G++ -> GoogleTest/CTest -> static analysis -> CPack desktop ZIP -> size budget and SHA256 -> Actions artifacts for review.

The repository root contains only workflow infrastructure and a README; this subdirectory contains the project. Both workflows use this folder as their working directory. Linux x86-64 and ARM64 CI jobs are native desktop builds, not physical hardware validation.

## Build locally from this folder

Linux, GCC, CMake 3.23+, Python 3.11+, Conan 2:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install conan==2.12.2
conan profile detect
conan install . --build=missing -s build_type=Release
cmake --preset host-release
cmake --build --preset host-release
ctest --preset host-release
./build/Release/app/tomahawk_docs
```

For a simple native build without Conan or GoogleTest:

```bash
cmake --preset host-no-gtest
cmake --build --preset host-no-gtest
python3 tests/integration/test_output.py build/no-gtest/app/tomahawk_docs
```

Expected output:

```text
Reviewed documents: 2/3
```

CI runs on pushes to main, pull requests and manual dispatch. The packaging workflow is manual and rebuilds/tests before retaining the desktop ZIP and checksum. It does not publish releases or deploy to real devices. The 10 MiB budget is solely a sample desktop ZIP constraint, not a firmware limit.

See docs/validation.md for verified and unverified checks.
