# Conditional Closure Principle for Reviews A–F

**Date:** 2026-12-01
**Status:** Adopted

## Context
To transition to the experimental phase, Reviews A–F must close and Protocol v0.2 must be published. However, some decisions within Review D (specifically D-1.6.7, the operational measure of Execution Resource) depend on A3 (Simulation Engine) in Review E, which is not yet resolved. This creates a potential deadlock: Review D cannot close without A3, and Review E cannot proceed without certain design inputs.

## Decision: Conditional Closure
We adopt the principle of **Conditional Closure**. This distinguishes between:
1.  **Review Closed:** The evaluation is complete, and a decision has been made for all items. This includes explicitly deferring certain items with specific, documented conditions.
2.  **Implementation Ready:** The specifications are sufficient to begin implementation and testing.

A Review can be Closed even if some operational details are deferred, **provided that**:
*   The deferred item is explicitly documented as a condition.
*   The deferral does not invalidate the structural or methodological decisions already made.
*   The condition for resuming the item is clearly specified.

## Application to Review D
*   **Items to Close Now:** D-1.6 (Execution Resource Constraint), D-1.6.6 (Work vs. Execution Resource distinction), the structural analysis of commitment structures (B1-B3), and the objective analysis (H1-H5).
*   **Items Deferred with Condition:** D-1.6.7 (Operational Meaning: CPU Share vs. Time). It is deferred until A3 is resolved in Review E.
*   **Status of Review D:** **Closed (Conditional)**. It is not "Pending" anymore. The deferral of D-1.6.7 is a documented condition, not an open gap.

## Application to Review E
*   Review E will resolve A1–A3, including the simulation engine selection.
*   Once A3 is resolved, D-1.6.7 will be revisited to finalize the operational measure (CPU Share or Time) based on the engine's capabilities.

## Protocol v0.2
Protocol v0.2 will explicitly state:
*   What is **decided** (structural constraints, objectives).
*   What is **deferred** (D-1.6.7 measure) and what condition must be met (A3 resolution).
*   What remains **unauthorized** until conditions are met (implementation and simulation).
