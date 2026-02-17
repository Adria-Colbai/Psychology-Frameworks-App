# Implementation Plan: Project Initialization & Architecture

- [x] **Scaffold**: Initial file setup.
    -   Use `flutter create` with desktop flags (`--platforms=windows,linux,macos`).
    -   Create directory structure: `lib/src/features`, `lib/src/core`.
    -   Configure `pubspec.yaml` (verify package name `psychology_frameworks_app`).

- [x] **Core Logic**: Main implementation tasks.
    -   Create `lib/src/app.dart` (Main `MaterialApp` widget).
    -   Create `lib/src/core/theme/app_theme.dart` (Basic Light/Dark theme).
    -   Refactor `lib/main.dart` to bootstrap `App` from `src/app.dart`.

- [x] **Validation**: Environment and Linter checks.
    -   Ensure `flutter analyze` passes with strict rules.
    -   Verify `linux/`, `windows/`, `macos/` folders exist.

- [x] **Interfaces**: Documentation.
    -   Update `README.md` with project setup instructions.

- [x] **Testing**: Unit and Widget tests.
    -   Update `test/widget_test.dart` to test the new `App` widget structure.
    -   Verify `flutter test` passes.
