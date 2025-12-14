# Script Analyzer Project Overview

## Project Vision
An intelligent code inspection and debugging system where users can drag and drop Python scripts, analyze their functionality, check readiness, and debug them with simple click-and-choose options.

## Current Status
- **Version**: 2.1.0
- **Status**: Active Development
- **Primary Language**: Python
- **UI Framework**: Tkinter with optional tkinterdnd2 for drag and drop

## Features

### File Handling
- [x] Drag & drop file loading
- [x] File browser selection
- [x] Support for multiple file types
- [x] Visual drop target area

### Analysis Capabilities
- [x] Script purpose identification from docstrings and comments
- [x] Import detection with module names
- [x] Function detection with count and names
- [x] Class detection with count and names
- [x] TODO comment detection and counting
- [x] Total line count
- [x] Code quality assessment

### Readiness Assessment
- [x] Syntax validation
- [x] Import testing
- [x] Runtime error detection
- [x] Color-coded status indicators (green=ready, red=broken)
- [x] Specific error identification

### User Interface
- [x] Organized three-column layout:
  - **Analysis**: Analyze Script, Check Readiness
  - **Debug**: Open Debugger, Quick Test Run
  - **Info**: Show Dependencies, Code Quality
- [x] Status display with detailed messages
- [x] Scrollable text area for analysis results

### Additional Tools
- [x] Quick test run with 10-second timeout
- [x] Dependency analysis (stdlib vs third-party)
- [x] Code quality assessment with potential issues
- [x] Detailed error reporting
- [x] Dark mode toggle

## Technical Overview
- **Main Class**: CodeCheckerGUI
- **Dependencies**: tkinter (native), tkinterdnd2 (optional), subprocess, tempfile, re
- **Architecture**: Single class application with modular methods
- **Error Handling**: Throughout with graceful degradation for missing libraries