# Script Analyzer

An intelligent code inspection and debugging system that allows users to drag and drop Python scripts, analyze their functionality, check readiness, and debug them.

## Features

### File Handling
- Drag & drop script loading
- Traditional file browser selection
- Visual drop target area
- Support for multiple file types

### Analysis Capabilities
- Script purpose identification from docstrings and comments
- Import detection with module names
- Function and class detection with counts and names
- TODO comment detection and counting
- Total line count
- Code quality assessment

### Readiness Assessment
- Syntax validation
- Import testing to verify dependencies
- Runtime error detection
- Color-coded status indicators
- Specific error identification

### User Interface
- Organized three-column layout:
  - **Analysis**: Analyze Script, Check Readiness
  - **Debug**: Open Debugger, Quick Test Run
  - **Info**: Show Dependencies, Code Quality
- Status display with detailed messages
- Scrollable text area for analysis results

### Additional Tools
- Quick test run with 10-second timeout
- Dependency analysis (stdlib vs third-party)
- Code quality assessment with potential issues
- Detailed error reporting

## Installation

```bash
pip install tkinterdnd2
```

Note: The application will work without tkinterdnd2, but drag & drop functionality will be disabled.

## Usage

1. Run the application:
   ```bash
   python script_analyzer.py
   ```

2. Load a Python script via:
   - Drag & drop onto the "[Drop Area]" label
   - Click "Browse Script" button

3. Use the organized buttons to perform actions:
   - **Analysis**: Analyze the script or check its readiness
   - **Debug**: Open debugger or run a quick test
   - **Info**: Check dependencies or code quality

4. View results in the text area and check status in the status bar

## Project Structure

```
SCRIPT_ANALYZER/
├── src/
│   └── script_analyzer.py          # Main application code
├── docs/
│   ├── START_HERE.md               # Quick start guide for returning to the project
│   ├── DEVELOPMENT_LOG.md          # Detailed development history
│   ├── CHANGELOG.md                # Concise list of changes
│   └── LOG_TEMPLATE.md             # Template for future log entries
├── tests/
│   ├── test_script.py              # Basic test script
│   └── comprehensive_test_script.py # More complex test script
├── docs/WORKFLOW.md                # Development workflow and process
├── BLACKBOX_LOG.md                 # Critical events and changes log (WHAT changed)
├── PROJECT_OVERVIEW.md             # Core project functionality and architecture
├── COMPLETE_PROJECT_OVERVIEW.md    # Complete project overview (application + documentation system)
├── DOCUMENTATION_SYSTEM_OVERVIEW.md # This project's documentation system overview
├── DOCUMENTATION_SYSTEM_TEMPLATE.md # Generic template for reuse in other projects
├── IMPLEMENTATION_DETAILS.md       # Technical implementation details (HOW changed)
├── SYSTEM_INTEGRITY_CHECK.md       # Flow and system integrity verification procedures
├── docs/SAFETY_CHECKLIST.md        # End-of-session verification checklist
├── ideas_wishlist.md               # Feature ideas and wishlist
├── README.md                       # This file
```

## Development Log

For detailed information about the development process, see `DEVELOPMENT_LOG.md`.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

© 2025 BigDan7. All rights reserved.