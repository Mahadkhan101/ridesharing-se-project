# Dynamic Ridesharing & Vehicle Allocation System – SE Documentation

Software Engineering (SEN 220), Fall 2026, BSCS-4B, Bahria University Islamabad
Instructor: Aima Zahoor

This repository holds our reverse-engineering documentation of an Uber-style ridesharing system.
We do not build the application; we document its requirements, models, design, testing and planning.

## Group members

| Name | Enrolment |
|---|---|
| Huzaifa Noor | 01-134251-025 |
| Sadaan Mushtaq Hashmi | 01-134251-075 |
| Mehreen Ahmed Khan Vardag | 01-134251-042 |
| Muhammad Mahad | 01-134251-059 |

## Milestones

| Folder | Milestone | Contents | Deadline |
|---|---|---|---|
| `milestone-1-requirements/` | 1. Requirements | Problem statement, scope, FR-1 to FR-14, NFRs | 27-09-2026 |
| `milestone-2-modeling/` | 2. Modeling | Context, activity and use case diagrams, UC1 to UC21 | 18-10-2026 |
| `milestone-3-design/` | 3. Design & Architecture | DFD, sequence and state diagrams, architecture, test plan | 06-12-2026 |
| `planning/` | Project planning | Gantt chart, PERT chart | – |

Diagram source files (Graphviz `.dot`, Mermaid `.mmd`, Python) are in `milestone-3-design/diagrams/source/`
so every diagram can be re-created.

## Workflow

- `main` holds reviewed, final work only.
- Each milestone has its own branch (e.g. `milestone-3`); members work on feature branches
  such as `feature/dfd` or `feature/test-plan`.
- Commit messages start with the milestone, e.g. `M3: add level 1 DFD`.
- Work is merged into `main` through a pull request reviewed by another member.
- Each submission is tagged, e.g. `v3.0-milestone3`.
