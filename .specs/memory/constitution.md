# Project Constitution

## 1. The Whole Picture
> **Psychology Frameworks App** is a desktop application designed for mood tracking and visualization, aiming to provide users with insights into their emotional well-being.
> 
> **Vision**: To build a robust, scalable, and secure Minimum Viable Product (MVP) that serves as the foundation for future AI integrations (specifically Graphiti). The application allows users to register their mood, visualize trends via dashboards, and securely store data in the cloud.
> 
> **Scope (MVP)**:
> - Cross-platform Desktop App (Windows, macOS, Linux) built with Flutter.
> - Secure Authentication and Database via Supabase (PostgreSQL).
> - Data Visualization using `Cristalyse`.
> - "AI-Ready" architecture: Prepared for future RAG/Vector integrations.

## 2. Core Rules (Governance)
- **Review Before Commit**: All code changes must be reviewed against this constitution before merging.
- **Clean Architecture**: The project MUST follow a layered architecture (Presentation, Domain, Data) to ensure separation of concerns and testability.
- **Scalability First**: Code structure should be modular. Avoid tight coupling to allow easy replacement of components or addition of new features (like AI modules).
- **MVP Pragmatism**: Focus on core value. Automated testing is required only for critical paths (End-to-End tests for login, data entry) to avoid over-engineering at this stage.
- **Environment Consistency**: Ensure consistent environments using standard tools (Flutter stable channel, strict dependencies versioning).

## 3. Tech Stack & Coding Standards
### Technology
- **Frontend/Desktop**: Flutter (Dart) - targeting Windows, macOS, Linux.
- **Backend/Database**: Supabase (PostgreSQL + pgvector).
- **Visualization**: Cristalyse library (for Flutter).
- **Scripting/AI (Future)**: Python (for data processing and Graphiti integration).
- **CI/CD**: GitHub Actions (for build and testing).

### Style Guidelines
- **Naming Conventions**:
  - Dart: `camelCase` for variables/functions, `PascalCase` for classes/types.
  - Database: `snake_case` for tables and columns (PostgreSQL standard).
  - Python: `snake_case` for variables/functions.
- **Type Safety**:
  - **Dart**: Strong typing is MANDATORY. Avoid `dynamic` unless absolutely necessary. Use `const` constructors where possible.
  - **SQL**: Strict schema definitions with Row Level Security (RLS) enabled.
- **Project Structure**:
  - Follow a **Feature-First** or **Clean Architecture** directory structure:
    - `lib/src/features/`: Contains feature-specific code (UI, logic, data).
    - `lib/src/core/`: Shared components, utilities, and constants.
  - Logic must be separated from UI (use State Management appropriately, likely Riverpod or Bloc given the scale).
- **Documentation**:
  - Public methods and classes should have brief documentation comments (`///`).
  - Complex logic must be explained with comments.
