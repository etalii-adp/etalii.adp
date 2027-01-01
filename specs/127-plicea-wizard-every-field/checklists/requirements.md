# Specification Quality Checklist: A New Project Wizard for Every Field of Work in Plicea

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-25
**Feature**: [plicea-wizard-every-field.spec.md](../plicea-wizard-every-field.spec.md)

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

- The table under Context describes the wizard of etalii.adp.ide.plicea's `develop` on 2026-12-25 and is the baseline of SC-001 and SC-002. "About one in three" counts the tools the wizard leads to (those that bring recipes or are offered to think with) against the tools with a row in Settings > Tools that are not libraries; the plan counts it exactly.
- SC-007 needs a person with a clock; the others can be checked by a test. The twenty descriptions of SC-003 are written before the matching is, so they measure it and are not fitted to it.
- No [NEEDS CLARIFICATION] markers: the one choice that would change the scope, whether the agent is asked for proposals too, is stated under Assumptions and put to Peter on a card.
- React, Postgres, "Wardley map" and "OpenMath" are named as what a person types or reads in the wizard, not as how it is built.
