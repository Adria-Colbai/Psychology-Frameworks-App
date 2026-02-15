# Specs Driven Development: Workflow Explanation

This project utilizes a **Specs Driven Development (SDD)** workflow, orchestrated by a team of specialized AI agents. The core philosophy is simple: **Documentation is the Single Source of Truth**. Code is merely a byproduct of well-defined specifications.

Instead of jumping straight into coding, we follow a strict hierarchy of artifacts managed by specific agents.

## 1. The Agent Team

The workflow is driven by three distinct personas living in `.github/agents/`:

### 🏛️ `colbSpec.Architect` (The Lawmaker)
*   **Role**: Guardian of the project's structure and quality.
*   **Responsibility**: Creates and enforces the **Project Constitution**.
*   **Goal**: Ensures that the "Why" (Vision), "Rules" (Governance), and "How" (Style) are codified before any code is written.
*   **Key File**: `.specs/memory/constitution.md`

### 🏗️ `colbSpec.Developer` (The Builder & Planner)
*   **Role**: Lead Developer and Project Manager.
*   **Responsibility**:
    1.  **Roadmap Mode**: Translates user requests into a feature list (`features.md`).
    2.  **Implementation Mode**: Scaffolds folders and generates detailed task lists (`tasks.md`) for specific features.
*   **Key Files**: `.specs/memory/features.md`, `.specs/memory/active_context.json`, `src/features/*/tasks.md`.

### ⚖️ `colbSpec.Reviewer` (The Auditor)
*   **Role**: QA Lead.
*   **Responsibility**: Prevents "drift". Checks if the *Reality* (`src/`) matches the *Promise* (`features.md`) and the *Law* (`constitution.md`).
*   **Actions**: Performs "Traffic Light" audits (Pass/Warn/Fail) before allowing moving forward.

---

## 2. The Artifacts (The "Brains")

All project state is stored in `.specs/memory/`. If it's not here, it doesn't exist.

| Artifact | Purpose | Managed By |
| :--- | :--- | :--- |
| **`constitution.md`** | The absolute rules. Tech stack, coding standards, and vision. | Architect |
| **`features.md`** | The product roadmap. List of requirements and technical constraints. | Developer |
| **`active_context.json`** | Tracks *what* is currently being built to keep the agents focused. | Developer |
| **`tasks.md`** | (Per spec) A granular checklist for implementing a single feature. | Developer |

---

## 3. The Development Loop

To build a feature in this framework, follow this cycle:

### Phase 1: Genesis (Architect)
1.  **Sync & Listen**: The Architect uses the `read-issues` skill to see what users want and `sync-specs` to fetch architectural plans.
2.  **Legislate**: It drafts `.specs/memory/constitution.md`. This defines *how* we code (e.g., "Must use Python 3.11", "TDD is mandatory").

### Phase 2: Roadmap (Developer)
1.  **Plan**: The Developer reads the Constitution and user requests.
2.  **Commit**: It updates `.specs/memory/features.md`, defining the boundaries of what will be built.

### Phase 3: Scaffolding (Developer)
1.  **Focus**: The Developer selects a feature and updates `active_context.json` (e.g., `status: planning`).
2.  **Prepare**: It creates the directory structure `src/features/<feature_name>/`.
3.  **Tasking**: It generates a `tasks.md` file inside that folder, breaking the work into "Scaffold", "Logic", and "Test" steps.

### Phase 4: Implementation (The User / Agent)
*   Execute the steps in `tasks.md`.
*   Write code that strictly follows the **Constitution**.

### Phase 5: Audit (Reviewer)
1.  **Verify**: The Reviewer scans the code.
2.  **Check**:
    *   Does the folder structure match the plan?
    *   Are there tests? (If Constitution demands TDD).
    *   Are there forbidden patterns?
3.  **Result**: If Green, move to the next feature. If Red, fix violations immediately.

---

## 4. Helper Skills

The agents are equipped with Python scripts in `.github/skills/` to interact with the environment:
*   **`sync-specs`**: Keeps local specs in sync with the remote `Architecture` branch.
*   **`read-issues`**: Fetches GitHub issues to drive development priorities.
*   **`repo-lister`**: Lists available repositories.
