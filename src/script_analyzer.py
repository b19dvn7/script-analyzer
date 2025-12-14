import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import os
try:
    import tkinterdnd2
    HAS_DND = True
except ImportError:
    HAS_DND = False
    print("Warning: tkinterdnd2 not installed. Drag and drop functionality will be disabled.")

class CodeCheckerGUI:
    def __init__(self):
        if HAS_DND:
            self.window = tkinterdnd2.Tk()
        else:
            self.window = tk.Tk()
        self.window.title("Script Analyzer")
        self.window.geometry("800x600")
        self.current_file = None

        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.window, text="Script Analyzer", font=("Arial", 16, "bold"))
        title_label.pack(pady=(10, 5))

        # File selection area
        top_frame = tk.Frame(self.window)
        top_frame.pack(pady=5)

        tk.Button(top_frame, text="Browse Script", command=self.load_file).pack(side=tk.LEFT, padx=5)
        tk.Label(top_frame, text="or drag file here").pack(side=tk.LEFT, padx=5)

        # Drop target for drag & drop
        self.drop_label = tk.Label(top_frame, text="[Drop Area]", relief="sunken", width=20)
        self.drop_label.pack(side=tk.LEFT, padx=5)
        self.drop_label.bind("<Button-1>", lambda e: self.load_file())

        # Enable drag and drop if available
        if HAS_DND:
            self.enable_drag_drop()

        # File info display
        self.info_text = scrolledtext.ScrolledText(self.window, height=12)
        self.info_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        # Status display
        self.status_label = tk.Label(self.window, text="No file loaded", bg="lightgray", font=("Arial", 10))
        self.status_label.pack(fill=tk.X, padx=10)

        # Main action buttons - organized as per your vision
        button_frame = tk.Frame(self.window)
        button_frame.pack(pady=5)

        # Column 1: Analysis Options
        analysis_frame = tk.LabelFrame(button_frame, text="Analysis", padx=5, pady=5)
        analysis_frame.pack(side=tk.LEFT, padx=5)

        tk.Button(analysis_frame, text="Analyze Script",
                 command=lambda: self.update_analysis()).pack(pady=2)
        tk.Button(analysis_frame, text="Check Readiness",
                 command=self.check_syntax).pack(pady=2)

        # Column 2: Debug Options
        debug_frame = tk.LabelFrame(button_frame, text="Debug", padx=5, pady=5)
        debug_frame.pack(side=tk.LEFT, padx=5)

        tk.Button(debug_frame, text="Open Debugger",
                 command=self.open_debugger).pack(pady=2)
        tk.Button(debug_frame, text="Quick Test Run",
                 command=self.quick_run).pack(pady=2)

        # Column 3: Information Options
        info_frame = tk.LabelFrame(button_frame, text="Info", padx=5, pady=5)
        info_frame.pack(side=tk.LEFT, padx=5)

        tk.Button(info_frame, text="Show Dependencies",
                 command=self.show_dependencies).pack(pady=2)
        tk.Button(info_frame, text="Code Quality",
                 command=self.code_quality_check).pack(pady=2)

        # Dark mode toggle
        self.dark_mode_var = tk.BooleanVar()
        self.dark_mode_checkbox = tk.Checkbutton(info_frame, text="Dark Mode",
                                                variable=self.dark_mode_var,
                                                command=self.toggle_dark_mode)
        self.dark_mode_checkbox.pack(pady=2)

        # Store original colors for dark mode toggle
        self.default_bg = self.window.cget('bg')
        self.default_fg = 'black'  # Default text color
        self.info_text_original_bg = self.info_text.cget('bg')
        self.info_text_original_fg = self.info_text.cget('fg')
        self.status_label_original_bg = self.status_label.cget('bg')
        self.status_label_original_fg = self.status_label.cget('fg')
        # Store button frame defaults
        self.button_frame_original_bg = button_frame.cget('bg')
        self.top_frame_original_bg = top_frame.cget('bg')

    def toggle_dark_mode(self):
        """Toggle dark mode on/off"""
        dark_colors = {
            'bg': '#2e2e2e',
            'fg': '#ffffff',
            'text_bg': '#1e1e1e',
            'text_fg': '#dcdcdc',
            'button_bg': '#3e3e3e',
            'button_fg': '#ffffff',
            'label_bg': '#3e3e3e',
            'label_fg': '#ffffff',
            'status_bg': '#3e3e3e',
            'status_fg': '#ffffff',
            'frame_bg': '#2e2e2e'
        }

        light_colors = {
            'bg': 'SystemButtonFace',
            'fg': 'black',
            'text_bg': 'white',
            'text_fg': 'black',
            'button_bg': 'SystemButtonFace',
            'button_fg': 'black',
            'label_bg': 'SystemButtonFace',
            'label_fg': 'black',
            'status_bg': 'lightgray',
            'status_fg': 'black',
            'frame_bg': 'SystemButtonFace'
        }

        # Choose colors based on dark mode setting
        colors = dark_colors if self.dark_mode_var.get() else light_colors

        # Apply colors to main window
        self.window.config(bg=colors['bg'])

        # Apply colors to all child widgets
        self.apply_theme(self.window, colors)

    def apply_theme(self, widget, colors):
        """Apply theme to widget and all its children"""
        try:
            # Configure the widget based on its type
            if isinstance(widget, (tk.Text, tk.scrolledtext.ScrolledText)):
                widget.config(bg=colors['text_bg'], fg=colors['text_fg'])
            elif isinstance(widget, tk.Button):
                widget.config(bg=colors['button_bg'], fg=colors['button_fg'])
            elif isinstance(widget, tk.Label):
                # Don't change the drop label since it has special styling
                if widget != self.drop_label:
                    widget.config(bg=colors['label_bg'], fg=colors['label_fg'])
            elif isinstance(widget, tk.LabelFrame):
                widget.config(bg=colors['frame_bg'], fg=colors['fg'])
            elif isinstance(widget, tk.Frame):
                widget.config(bg=colors['frame_bg'])
            elif isinstance(widget, tk.Entry):
                widget.config(bg=colors['text_bg'], fg=colors['text_fg'], insertbackground=colors['fg'])
        except tk.TclError:
            # Some widgets might not support all options, just continue
            pass

        # Recursively apply to children
        for child in widget.winfo_children():
            self.apply_theme(child, colors)

    def update_analysis(self):
        """Update the analysis display"""
        if self.current_file:
            self.process_file(self.current_file)

    def quick_run(self):
        """Quickly run the script to see if it executes without errors"""
        if not self.current_file:
            messagebox.showwarning("No file", "Load a script first")
            return

        import subprocess
        import tempfile
        import os

        try:
            # Read the current file content
            with open(self.current_file, 'r') as f:
                content = f.read()

            # Create a temporary file to run
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
                temp_file.write(content)
                temp_path = temp_file.name

            # Run the script with a timeout
            result = subprocess.run(['python', temp_path],
                                   capture_output=True, text=True, timeout=10)

            # Clean up temp file
            os.unlink(temp_path)

            # Show results
            output = ""
            if result.stdout:
                output += f"Output:\n{result.stdout}\n\n"
            if result.stderr:
                output += f"Errors:\n{result.stderr}"

            if result.returncode == 0:
                messagebox.showinfo("Quick Run Result", f"Script executed successfully!\n\n{output}")
            else:
                messagebox.showerror("Quick Run Result", f"Script had errors:\n\n{output}")

        except subprocess.TimeoutExpired:
            messagebox.showerror("Quick Run Result", "Script timed out after 10 seconds")
        except Exception as e:
            messagebox.showerror("Quick Run Result", f"Could not run script: {str(e)}")

    def show_dependencies(self):
        """Show detected dependencies of the script"""
        if not self.current_file:
            messagebox.showwarning("No file", "Load a script first")
            return

        try:
            with open(self.current_file, 'r') as f:
                content = f.read()

            import re
            # Find all import statements
            imports = re.findall(r'^import (\w+)|^from (\w+)', content, re.MULTILINE)
            stdlib_imports = []
            third_party_imports = []

            # Determine which are stdlib vs third-party
            import sys
            import os
            stdlib_paths = [p for p in sys.path if p.startswith(sys.prefix) and "site-packages" not in p]

            for imp in [i[0] or i[1] for i in imports]:
                if imp not in stdlib_imports and imp not in third_party_imports:
                    try:
                        # Try to find modules in stdlib
                        __import__(imp)
                        mod = sys.modules[imp]
                        mod_path = getattr(mod, '__file__', '')

                        if mod_path and any(std_path in mod_path for std_path in stdlib_paths):
                            stdlib_imports.append(imp)
                        else:
                            # Assume third-party if not in known stdlib paths
                            third_party_imports.append(imp)
                    except ImportError:
                        third_party_imports.append(imp)

            # Format results
            result = "Dependencies:\n\n"
            if stdlib_imports:
                result += f"Standard Library ({len(stdlib_imports)}):\n- " + "\n- ".join(stdlib_imports) + "\n\n"
            else:
                result += f"Standard Library: None\n\n"

            if third_party_imports:
                result += f"Third-Party ({len(third_party_imports)}):\n- " + "\n- ".join(third_party_imports) + "\n\n"
            else:
                result += f"Third-Party: None\n\n"

            messagebox.showinfo("Dependencies", result)

        except Exception as e:
            messagebox.showerror("Error", f"Could not analyze dependencies: {str(e)}")

    def code_quality_check(self):
        """Basic code quality assessment"""
        if not self.current_file:
            messagebox.showwarning("No file", "Load a script first")
            return

        try:
            with open(self.current_file, 'r') as f:
                content = f.read()

            lines = content.split('\n')
            functions = []
            classes = []
            comments = []
            import re

            for i, line in enumerate(lines):
                stripped = line.strip()
                if stripped.startswith('def '):
                    func_name = re.search(r'def (\w+)', stripped)
                    if func_name:
                        functions.append((func_name.group(1), i+1))  # function name and line number
                elif stripped.startswith('class '):
                    class_name = re.search(r'class (\w+)', stripped)
                    if class_name:
                        classes.append((class_name.group(1), i+1))
                elif stripped.startswith('#'):
                    comments.append(i+1)

            # Check for docstrings
            docstring_count = len(re.findall(r'""".*?"""|""".*?"""', content, re.DOTALL))

            # Assessment
            issues = []
            if len(comments) < len(functions):
                issues.append(f"Low comment-to-function ratio ({len(comments)} comments, {len(functions)} functions)")
            if docstring_count < len(functions):
                issues.append(f"Lack of docstrings ({docstring_count} docstrings, {len(functions)} functions)")
            if len([line for line in lines if len(line) > 80]) > 0:
                long_lines = len([line for line in lines if len(line) > 80])
                issues.append(f"Long lines detected ({long_lines} lines >80 chars)")

            # Format results
            result = f"Code Quality Report:\n\n"
            result += f"Functions: {len(functions)}\n"
            result += f"Classes: {len(classes)}\n"
            result += f"Comments: {len(comments)}\n"
            result += f"Docstrings: {docstring_count}\n\n"

            if issues:
                result += "Issues Found:\n" + "\n".join([f"- {issue}" for issue in issues])
            else:
                result += "No major issues detected!"

            messagebox.showinfo("Code Quality", result)

        except Exception as e:
            messagebox.showerror("Error", f"Could not analyze code quality: {str(e)}")

    def enable_drag_drop(self):
        """Enable drag and drop functionality"""
        if HAS_DND:
            self.drop_label.drop_target_register('DND_Files')
            self.drop_label.dnd_bind('<<Drop>>', self.on_drop)

    def on_drop(self, event):
        """Handle dropped files"""
        filepath = event.data.strip('{}')  # Remove curly braces on Windows
        if os.path.isfile(filepath):
            self.process_file(filepath)
    
    def load_file(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Python files", "*.py"), ("All files", "*.*")]
        )
        if filepath:
            self.process_file(filepath)
    
    def process_file(self, filepath):
        self.current_file = filepath
        filename = os.path.basename(filepath)

        # Read file
        try:
            with open(filepath, 'r') as f:
                content = f.read()

            # Basic analysis
            info = self.analyze_script(content)

            # Update display
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, info)

            # Assess readiness
            status_text, status_color = self.assess_readiness(filepath)
            self.status_label.config(text=f"{filename}: {status_text}", bg=status_color)

        except Exception as e:
            error_msg = str(e)
            if "No module named" in error_msg:
                status_text = f"Missing dependency: {error_msg.split('No module named')[-1].strip().strip('\"')}"
                status_color = "orange"
            else:
                status_text = f"Error: {error_msg}"
                status_color = "red"
            self.status_label.config(text=f"{filename}: {status_text}", bg=status_color)
            messagebox.showerror("Error", f"Cannot read file: {e}")
    
    def analyze_script(self, content):
        """Basic script analysis"""
        lines = content.split('\n')
        info = []

        # Extract docstring/comments
        info.append("=== SCRIPT ANALYSIS ===")

        # Check for shebang
        if lines and lines[0].startswith('#!'):
            info.append(f"Type: {lines[0]}")

        # Get docstring (basic extraction)
        docstring_lines = []
        in_docstring = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith('"""') or stripped.startswith("'''"):
                if not in_docstring:
                    in_docstring = True
                else:
                    in_docstring = False
                continue
            if in_docstring:
                docstring_lines.append(line)

        if docstring_lines:
            info.append("\nDocstring/Purpose:")
            info.extend(docstring_lines[:5])  # First 5 lines only

        info.append(f"\nTotal lines: {len(lines)}")

        # Add enhanced analysis
        info.append(self.enhanced_analysis(content))

        return '\n'.join(info)

    def enhanced_analysis(self, content):
        """More detailed script analysis"""
        import re
        info = []

        # Import detection
        imports = re.findall(r'^import (\w+)|^from (\w+)', content, re.MULTILINE)
        if imports:
            info.append("Imports: " + ", ".join([i[0] or i[1] for i in imports]))

        # Function detection
        functions = re.findall(r'def (\w+)', content)
        if functions:
            info.append(f"Functions: {len(functions)} found - {', '.join(functions)}")

        # Class detection
        classes = re.findall(r'class (\w+)', content)
        if classes:
            info.append(f"Classes: {len(classes)} found - {', '.join(classes)}")

        # Purpose identification from docstrings and comments
        purposes = []

        # Check for main module purpose
        docstring_match = re.search(r'""".*?"""|""".*?"""', content, re.DOTALL)
        if docstring_match:
            doc_content = docstring_match.group(0).strip('\'"')
            first_line = doc_content.split('\n')[0].strip() if doc_content.split('\n') else ""
            if first_line:
                purposes.append(f"Purpose: {first_line}")

        # Look for comments near the top of the file
        top_content = '\n'.join(content.split('\n')[:20])  # First 20 lines
        comments = re.findall(r'#\s*(.+)', top_content)
        for comment in comments[:3]:  # First 3 comments
            if len(comment.strip()) > 5 and not comment.strip().lower().startswith('todo'):
                purposes.append(f"Note: {comment.strip()}")
                break

        info.extend(purposes)

        # TODO detection
        todos = re.findall(r'# TODO:?(.+)', content, re.IGNORECASE)
        if todos:
            info.append(f"TODO items: {len(todos)}")

        return '\n'.join(info)
    
    def check_syntax(self):
        if not self.current_file:
            messagebox.showwarning("No file", "Load a script first")
            return

        import subprocess
        result = subprocess.run(['python', '-m', 'py_compile', self.current_file],
                               capture_output=True, text=True)

        if result.returncode == 0:
            self.status_label.config(text="✓ Ready - Syntax OK", bg="green")
            messagebox.showinfo("Syntax Check", "Script syntax is valid\nReady to run")
        else:
            # Extract more specific error information
            error_msg_lines = result.stderr.split('\n')
            specific_error = "Syntax Error"
            for line in error_msg_lines:
                if 'SyntaxError:' in line:
                    specific_error = line.split('SyntaxError:')[-1].strip()
                    break
                elif 'IndentationError:' in line:
                    specific_error = line.split('IndentationError:')[-1].strip()
                    break
                elif 'TabError:' in line:
                    specific_error = line.split('TabError:')[-1].strip()
                    break

            self.status_label.config(text=f"✗ Broken - {specific_error}", bg="red")
            messagebox.showerror("Syntax Error", '\n'.join(error_msg_lines))

    def assess_readiness(self, filepath=None):
        """Check if the file is ready to run (syntax + basic functionality check)"""
        if not filepath:
            filepath = self.current_file

        if not filepath:
            return "No file loaded", "yellow"

        import subprocess
        import tempfile
        import os

        # First run syntax check
        syntax_result = subprocess.run(['python', '-m', 'py_compile', filepath],
                                      capture_output=True, text=True)

        if syntax_result.returncode != 0:
            # Extract specific syntax error
            error_msg_lines = syntax_result.stderr.split('\n')
            specific_error = "Syntax Error"
            for line in error_msg_lines:
                if 'SyntaxError:' in line:
                    specific_error = line.split('SyntaxError:')[-1].strip()
                    break
                elif 'IndentationError:' in line:
                    specific_error = line.split('IndentationError:')[-1].strip()
                    break
                elif 'TabError:' in line:
                    specific_error = line.split('TabError:')[-1].strip()
                    break
            return f"Broken - {specific_error}", "red"

        # For a more advanced readiness check, we can attempt to import the module
        try:
            # Get the directory of the file and the filename
            file_dir = os.path.dirname(os.path.abspath(filepath))
            file_name = os.path.basename(filepath)
            module_name = os.path.splitext(file_name)[0]

            # Create a temporary script to test importing
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(f"import sys\nsys.path.insert(0, '{file_dir}')\n")
                f.write(f"try:\n    import {module_name}\n    print('SUCCESS')\n")
                f.write("except ImportError as e:\n    print(f'IMPORT_ERROR: {{e}}')\n")
                f.write("except Exception as e:\n    print(f'RUNTIME_ERROR: {{e}}')\n")
                temp_import_script = f.name

            import_result = subprocess.run(['python', temp_import_script],
                                          capture_output=True, text=True)

            os.unlink(temp_import_script)

            if "SUCCESS" in import_result.stdout:
                return "Ready - Good to run", "green"
            elif "IMPORT_ERROR:" in import_result.stdout:
                error_msg = import_result.stdout.split("IMPORT_ERROR:")[-1].strip()
                return f"Broken - Import Error: {error_msg}", "red"
            elif "RUNTIME_ERROR:" in import_result.stdout:
                error_msg = import_result.stdout.split("RUNTIME_ERROR:")[-1].strip()
                return f"Broken - Runtime Error: {error_msg}", "red"
            else:
                return "Ready - Syntax OK", "lightgreen"

        except Exception as e:
            return f"Error assessing: {str(e)}", "orange"
    
    def open_debugger(self):
        if not self.current_file:
            messagebox.showwarning("No file", "Load a script first")
            return
        
        # Open debug window
        debug_window = tk.Toplevel(self.window)
        debug_window.title(f"Debug: {os.path.basename(self.current_file)}")
        debug_window.geometry("900x700")
        
        # Read file content
        with open(self.current_file, 'r') as f:
            content = f.read()
        
        # Text editor
        editor = scrolledtext.ScrolledText(debug_window, wrap=tk.WORD)
        editor.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        editor.insert(1.0, content)
        
        # Debug controls
        control_frame = tk.Frame(debug_window)
        control_frame.pack(pady=5)
        
        tk.Button(control_frame, text="Run Script", 
                 command=lambda: self.run_script(editor.get(1.0, tk.END))).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Save Changes",
                 command=lambda: self.save_changes(self.current_file, editor.get(1.0, tk.END))).pack(side=tk.LEFT, padx=5)
        
        # Output area
        self.output_text = scrolledtext.ScrolledText(debug_window, height=10)
        self.output_text.pack(pady=10, padx=10, fill=tk.BOTH)
    
    def run_script(self, code):
        import subprocess
        import tempfile
        
        # Create temp file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_path = f.name
        
        try:
            result = subprocess.run(['python', temp_path], 
                                   capture_output=True, text=True, timeout=10)
            
            self.output_text.delete(1.0, tk.END)
            if result.stdout:
                self.output_text.insert(1.0, "STDOUT:\n" + result.stdout)
            if result.stderr:
                self.output_text.insert(tk.END, "\nSTDERR:\n" + result.stderr)
            
        except subprocess.TimeoutExpired:
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, "ERROR: Script timed out (10s)")
        
        os.unlink(temp_path)
    
    def save_changes(self, filepath, content):
        with open(filepath, 'w') as f:
            f.write(content)
        messagebox.showinfo("Saved", "File updated successfully")
    
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    app = CodeCheckerGUI()
    app.run()