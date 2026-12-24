# Specification Quality Checklist: A Quicker New Project Wizard in Plicea

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-24
**Feature**: [plicea-new-project-wizard.spec.md](../plicea-new-project-wizard.spec.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous
- [x] Success criteria are measurable
- [x] Success criteria are technology-agnostic (no implementation details)
- [x] All acceptance scenarios are defined
- [x] Edge cases are identified
- [x] Scope is clearly bounded
- [x] Dependencies and assumptions identified

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria
- [x] User scenarios cover primary flows
- [x] Feature meets measurable outcomes defined in Success Criteria
- [x] No implementation details leak into specification

## Notes

- The numbers under Context were counted in the wizard as built from etalii.adp.ide.plicea's `develop` on 2026-12-24, on a window of 1280 by 800; they describe today's behaviour and are the baseline of SC-001 and SC-003.
- SC-002 and SC-004 need a person with a clock; the others can be checked by a test.
- No [NEEDS CLARIFICATION] markers: what "optimize" aims at was not said, so the aims chosen are stated under Context and Assumptions, and the one choice that would change the direction (keep the steps, one page, or a project described to the agent) was asked of Peter on a card. He chose keeping the steps (2026-12-24, 12:50 UTC), which the specification was written for.
- The branch `main`, the hosting services and "Not now" are named because they are what a person sees and chooses in the wizard, not how it is built.
