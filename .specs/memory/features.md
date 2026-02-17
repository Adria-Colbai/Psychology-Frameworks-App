# Project Features Roadmap

## 1. Project Initialization & Architecture
**Description**
Establish the base Flutter project structure for a desktop application (Windows, macOS, Linux), configure the development environment, and set up the CI/CD pipeline for building executables. This forms the foundation for all subsequent development.

**Functional Requirements**
- **Desktop Support**: Initialize a Flutter project with explicit support for Windows, Linux, and macOS (Issue #5).
- **Architecture Setup**: Implement the folder structure defined in the Constitution (Clean Architecture: `lib/src/features`, `lib/src/core`).
- **Build Pipeline**: Configure scripts or CI/CD workflows to generate platform-specific executables (Issue #12).

**Technical Constraints**
- **Framework**: Flutter (Stable Channel).
- **Environment**: Must use `fvm` or standard Flutter version management to ensure consistency.
- **Dependencies**: None.

## 2. Backend & Authentication
**Description**
Set up the backend infrastructure using Supabase, including database schema, security policies, and user authentication flows.

**Functional Requirements**
- **Supabase Project**: Initialize and configure the Supabase project (Issue #2).
- **Database Schema**: Design and deploy PostgreSQL tables for users, mood entries, and logs (Issue #3).
- **Security**: Implement Row Level Security (RLS) policies to protect user data (Issue #4).
- **Authentication UI**: Develop screens for User Registration and Login (Issue #6).

**Technical Constraints**
- **Database**: PostgreSQL with `pgvector` extension enabled.
- **Security**: strict RLS policies are mandatory; no public access to user data.
- **Dependencies**: Requires `Project Initialization`.

## 3. Mood Tracking (Core)
**Description**
The primary feature allowing users to record their emotional state, either through a standard form or a conversational interface.

**Functional Requirements**
- **Mood Form**: A structured input screen for logging current mood and notes (Issue #7).
- **Conversational Interface**: An alternative, chat-like flow for data entry to guide the user (Issue #14).
- **Edit/Postpone**: Ability to edit past entries (Issue #16) or postpone recording prompts (Issue #15).

**Technical Constraints**
- **State Management**: Use Riverpod or Bloc for managing form state.
- **Offline Support**: Local caching of entries before syncing to Supabase.
- **Dependencies**: Requires `Backend & Authentication` for data persistence.

## 4. Analytics Dashboard
**Description**
Visualizes user data to provide insights into mood trends over time using the `Cristalyse` library.

**Functional Requirements**
- **Cristalyse Integration**: Add and configure the visualization library (Issue #8).
- **Personal History**: A dashboard showing the user's own mood trends (Issue #9).
- **Aggregated View**: A view for anonymized/aggregated data (Issue #10).
- **Summary**: Auto-generated summaries after conversation flows (Issue #17).

**Technical Constraints**
- **Performance**: Charts must render smoothly on desktop; use GPU acceleration where possible.
- **Privacy**: Aggregated views must strictly enforce anonymity.
- **Dependencies**: Requires `Mood Tracking` to have data to visualize.
