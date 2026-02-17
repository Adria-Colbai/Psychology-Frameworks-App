# Psychology Frameworks App (MVP)

A cross-platform desktop application (Windows, macOS, Linux) for mood tracking and visualization, designed with a future-proof architecture ready for AI integration.

## 🚀 Vision
To build a robust and scalable MVP that enables users to:
1.  **Register Mood**: Log emotional states securely.
2.  **Visualize Trends**: View personal insights via dashboards.
3.  **Future AI Integration**: The architecture is "AI-Ready" (Graphiti/Vector Store compatible).

## 🛠 Tech Stack
-   **Frontend**: Flutter (Dart) - Desktop First.
-   **Backend**: Supabase (PostgreSQL + pgvector).
-   **Architecture**: Clean Architecture (Feature-first).
-   **Theme**: Material 3 (Light/Dark support).

## ⚡ Prerequisites
1.  **Flutter SDK**: Stable channel (latest version recommended).
    ```bash
    flutter --version
    ```
2.  **Desktop Build Tools**:
    -   **Linux**: `clang`, `cmake`, `ninja-build`, `pkg-config`, `libgtk-3-dev`.
    -   **Windows**: Visual Studio 2022 (C++ Desktop).
    -   **macOS**: Xcode.

## 🏃 Getting Started

### 1. clone the repository
```bash
git clone https://github.com/Adria-Colbai/Psychology-Frameworks-App.git
cd Psychology-Frameworks-App
```

### 2. Install Dependencies
```bash
flutter pub get
```

### 3. Run the App
Select your target platform:
```bash
# Linux
flutter run -d linux

# Windows
flutter run -d windows

# macOS
flutter run -d macos
```

## ✅ Quality Assurance
To run tests and linter before committing:

```bash
# Analyze code
flutter analyze

# Run tests
flutter test
```

## 📂 Project Structure
```
lib/
├── main.dart                  # Entry point
├── src/
│   ├── app.dart               # Root App Widget
│   ├── core/                  # Shared components (Theme, Utils)
│   └── features/              # Feature modules (Clean Architecture)
```
