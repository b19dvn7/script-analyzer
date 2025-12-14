# Changelog

All notable changes to the Script Analyzer project will be documented in this file.

## [2.1.0] - 2025-12-15_18:15
### Added
- Dark mode toggle functionality with theme switching
- Recursive theming system for all UI components
- Dark color palette with appropriate contrast ratios

### Changed
- Added dark mode checkbox to Info section in UI

## [2.0.0] - 2025-12-14_16:50
### Added
- Enhanced file analysis with purpose identification from docstrings and comments
- Advanced readiness assessment with syntax and import testing
- Dependency analysis to distinguish standard library vs third-party modules
- Code quality assessment with function/comment ratios
- Quick test run functionality with timeout protection
- Intuitive three-column UI with Analysis/Debug/Info sections
- Specific error identification with color-coded status indicators

### Changed
- Complete UI redesign with organized option buttons
- Enhanced status reporting with detailed issue identification
- Improved error handling for missing dependencies
- Better function and class detection in analysis
- Process file method to use new readiness assessment

## [1.1.0] - 2025-12-14_15:25
### Added
- Drag and drop functionality using tkinterdnd2
- Enhanced analysis features (imports, functions, TODOs)
- Error handling for missing tkinterdnd2 library
- Test scripts for functionality verification

### Changed
- Modified CodeCheckerGUI to conditionally inherit from tkinterdnd2
- Updated setup_ui to include drag and drop enablement
- Enhanced analyze_script method with enhanced_analysis functionality

## [1.0.0] - 2025-12-14_14:40
### Added
- Basic script analyzer with file browser
- Script analysis (lines count, docstrings)
- Syntax checking functionality
- Simple debugger window with editor
- Status display for file loading and syntax checks