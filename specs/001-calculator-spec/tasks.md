# Tasks: Calculator Basic Operations

**Input**: Design documents from `/specs/001-calculator-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: The tests will be generated as per the TDD approach mentioned in `plan.md`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create `src/calculator` directory and `src/calculator/__init__.py`
- [ ] T002 Create `tests/unit` directory and `tests/unit/__init__.py`
- [ ] T003 Configure `pytest` in `pytest.ini`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

No foundational tasks identified beyond initial setup for this simple project.

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Implement core arithmetic functions for addition, subtraction, multiplication, division, exponentiation, and modulo.

**Independent Test**: Verify that each arithmetic function produces the correct result for various numerical inputs, including positive, negative, and floating-point numbers.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T004 [US1] Write unit tests for `add` function in `tests/unit/test_calculator.py`
- [ ] T005 [US1] Write unit tests for `subtract` function in `tests/unit/test_calculator.py`
- [ ] T006 [US1] Write unit tests for `multiply` function in `tests/unit/test_calculator.py`
- [ ] T007 [US1] Write unit tests for `divide` function (including division by zero) in `tests/unit/test_calculator.py`
- [ ] T008 [US1] Write unit tests for `power` function in `tests/unit/test_calculator.py`
- [ ] T009 [US1] Write unit tests for `modulo` function in `tests/unit/test_calculator.py`

### Implementation for User Story 1

- [ ] T010 [P] [US1] Implement `add` function in `src/calculator/__init__.py`
- [ ] T011 [P] [US1] Implement `subtract` function in `src/calculator/__init__.py`
- [ ] T012 [P] [US1] Implement `multiply` function in `src/calculator/__init__.py`
- [ ] T013 [P] [US1] Implement `divide` function (handling division by zero) in `src/calculator/__init__.py`
- [ ] T014 [P] [US1] Implement `power` function in `src/calculator/__init__.py`
- [ ] T015 [P] [US1] Implement `modulo` function in `src/calculator/__init__.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Invalid Inputs (Priority: P1)

**Goal**: Implement robust error handling for invalid inputs and unsupported operations.

**Independent Test**: Verify that the calculator raises appropriate errors (`InvalidInputError`, `UnsupportedOperationError`) for non-numeric inputs or unsupported operations.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [US2] Write unit tests for `InvalidInputError` for non-numeric inputs in `tests/unit/test_calculator.py`
- [ ] T017 [US2] Write unit tests for `UnsupportedOperationError` (if applicable) in `tests/unit/test_calculator.py`

### Implementation for User Story 2

- [ ] T018 [P] [US2] Define `InvalidInputError` and `UnsupportedOperationError` classes in `src/calculator/__init__.py`
- [ ] T019 [US2] Add input validation to all arithmetic functions to raise `InvalidInputError` for non-numeric inputs in `src/calculator/__init__.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T020 Add comprehensive docstrings and type hints to all functions and classes in `src/calculator/__init__.py`
- [ ] T021 Ensure 80% test coverage for `src/calculator/__init__.py`
- [ ] T022 Refine error messages for clarity and user-friendliness

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Integrates with US1 by adding error handling to its functions.

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write unit tests for `add` function in `tests/unit/test_calculator.py`"
Task: "Write unit tests for `subtract` function in `tests/unit/test_calculator.py`"
Task: "Write unit tests for `multiply` function in `tests/unit/test_calculator.py`"
Task: "Write unit tests for `divide` function (including division by zero) in `tests/unit/test_calculator.py`"
Task: "Write unit tests for `power` function in `tests/unit/test_calculator.py`"
Task: "Write unit tests for `modulo` function in `tests/unit/test_calculator.py`"

# Launch all implementations for User Story 1 together:
Task: "Implement `add` function in `src/calculator/__init__.py`"
Task: "Implement `subtract` function in `src/calculator/__init__.py`"
Task: "Implement `multiply` function in `src/calculator/__init__.py`"
Task: "Implement `divide` function (handling division by zero) in `src/calculator/__init__.py`"
Task: "Implement `power` function in `src/calculator/__init__.py`"
Task: "Implement `modulo` function in `src/calculator/__init__.py`"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
