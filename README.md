# tom-hawk

## Overview

An independent BGM-109 Tomahawk-inspired C++ portfolio project demonstrating software documentation quality analysis, automated builds, testing and release engineering using fictional records.

## Technologies

- Application: C++, Linux, ARM64, x86-64
- Build System: CMake, GCC/G++, Conan
- Testing: GoogleTest, CTest
- Security: Cppcheck, Clang-Tidy
- Automation: Python, GitHub Actions
- Artifact Management: CPack, SHA256

## Architecture

Synthetic Records → C++ Application → Documentation Quality Report

## CI/CD Pipeline

- CI: Dependencies → CMake → Compilation → Testing → Static Analysis
- CD: Packaging → Size Validation → Integrity Verification → Artifact Repository

## Project Structure

```text
tom-hawk/
├── .github/workflows/
├── app/
├── cmake/
├── tests/
├── scripts/
├── security/
├── docs/
├── CMakeLists.txt
├── CMakePresets.json
├── conanfile.py
└── README.md
```
