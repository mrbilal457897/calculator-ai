<!--
Sync Impact Report:
Version change: 0.1.0 -> 0.2.0
List of modified principles:
  - Added VI. Code Quality Standards
Added sections:
  - None
Removed sections:
  - None
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .specify/commands/sp.adr.toml: ⚠ pending
  - .specify/commands/sp.analyze.toml: ⚠ pending
  - .specify/commands/sp.checklist.toml: ⚠ pending
  - .specify/commands/sp.clarify.toml: ⚠ pending
  - .specify/commands/sp.constitution.toml: ✅ updated (this file)
  - .specify/commands/sp.git.commit_pr.toml: ⚠ pending
  - .specify/commands/sp.implement.toml: ⚠ pending
  - .specify/commands/sp.phr.toml: ⚠ pending
  - .specify/commands/sp.plan.toml: ⚠ pending
  - .specify/commands/sp.specify.toml: ⚠ pending
  - .specify/commands/sp.tasks.toml: ⚠ pending
Follow-up TODOs:
  - TODO(PROJECT_NAME): Define the formal project name. Currently using "CAL Project".
-->
# CAL Project Constitution
<!-- TODO(PROJECT_NAME): Define the formal project name. Currently using "CAL Project". -->

## Core Principles

### I. Test-Driven Development
Tests MUST be written first following a TDD approach.

### II. Modern Python Usage
Python 3.12+ MUST be used, with type hints applied comprehensively throughout the codebase.

### III. Code Readability
Code MUST be clean, well-structured, and easy to read.

### IV. Architectural Decision Records (ADRs)
All important architectural decisions MUST be documented using ADRs.

### V. Object-Oriented Programming Principles
Essential OOP principles, including SOLID, DRY, and KISS, MUST be adhered to.

### VI. Code Quality Standards
Code MUST adhere to the following quality standards:
- All functions MUST include type hints on parameters and return types (e.g., `def add(a: float, b: float) -> float:`).
- All functions MUST include docstrings explaining their purpose (e.g., `"""Add two numbers and return the sum."""`).
- PEP 8 naming conventions (e.g., `lowercase_with_underscores` for functions) MUST be followed.
- Lines MUST be kept under 100 characters.
- Magic numbers MUST NOT be used; named constants MUST be used instead (e.g., `if x > MAX_POWER_EXPONENT:` instead of `if x > 10:`).

## Technical Stack
- Python 3.12+ MUST be used with the UV package manager.
- pytest MUST be used for all testing.
- All project files MUST be managed under Git version control.

## Quality Requirements
- All project tests MUST pass successfully.
- Codebase MUST maintain at least 80% test coverage.
- dataclasses MUST be used for all data structures where applicable.

## Governance
This Constitution outlines the foundational principles and standards for the project. Amendments to this document require review and approval. All development activities and code contributions MUST comply with the principles stated herein. The Constitution will be versioned using semantic versioning.

**Version**: 0.2.0 | **Ratified**: 2025-11-24 | **Last Amended**: 2025-11-24
