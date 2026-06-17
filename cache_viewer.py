#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import time
import tempfile
import webbrowser
from datetime import datetime
from report_template import HTML_TEMPLATE

# Colors for terminal styling
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def format_bytes(bytes_num):
    """Formats bytes into human readable format."""
    if bytes_num == 0:
        return '0 B'
    k = 1024
    sizes = ['B', 'KB', 'MB', 'GB', 'TB']
    import math
    i = int(math.floor(math.log(bytes_num) / math.log(k)))
    return f"{round(bytes_num / math.pow(k, i), 2)} {sizes[i]}"

def get_dir_size(path):
    """Recursively calculates directory size, file count, and directory count."""
    total_size = 0
    file_count = 0
    dir_count = 0
    try:
        # Use os.scandir for better performance
        for entry in os.scandir(path):
            try:
                if entry.is_file(follow_symlinks=False):
                    total_size += entry.stat(follow_symlinks=False).st_size
                    file_count += 1
                elif entry.is_dir(follow_symlinks=False):
                    dir_count += 1
                    s, f, d = get_dir_size(entry.path)
                    total_size += s
                    file_count += f
                    dir_count += d
            except OSError:
                # Safe to skip files we don't have permission to read, or that trigger OS errors
                pass
    except OSError:
        pass
    return total_size, file_count, dir_count

def scan_category(category_name, root_paths):
    """Scans a list of root paths up to depth 2 and aggregates sizes."""
    items = []
    total_size = 0
    item_count = 0
    
    if isinstance(root_paths, str):
        root_paths = [root_paths]
        
    for root_path in root_paths:
        if not root_path or not os.path.exists(root_path):
            continue

        print(f"\n{Colors.OKCYAN}Scanning {category_name}:{Colors.ENDC} {root_path}")
        
        try:
            entries = sorted(list(os.scandir(root_path)), key=lambda e: e.name.lower())
        except OSError as e:
            print(f"  {Colors.WARNING}Error reading directory: {root_path} ({e}){Colors.ENDC}")
            continue

        total_entries = len(entries)
        if total_entries == 0:
            print(f"  {Colors.OKGREEN}✓ Directory is empty.{Colors.ENDC}")
            continue

        for index, entry in enumerate(entries):
            # Console progress indicator
            percent = int((index + 1) / total_entries * 100)
            bar = '█' * (percent // 5) + '░' * (20 - (percent // 5))
            sys.stdout.write(f"\r  [{bar}] {percent}% | Analyzing: {entry.name[:30]:<30}")
            sys.stdout.flush()

            entry_size = 0
            children = []

            if entry.is_file(follow_symlinks=False):
                try:
                    entry_size = entry.stat(follow_symlinks=False).st_size
                except OSError:
                    pass
                total_size += entry_size
                
                # Context prefix if scanning multiple paths
                display_name = entry.name
                if len(root_paths) > 1:
                    parent_folder = os.path.basename(root_path)
                    display_name = f"[{parent_folder}] {entry.name}"

                items.append({
                    "name": display_name,
                    "category": category_name,
                    "path": entry.path,
                    "size_bytes": entry_size,
                    "children": []
                })
                item_count += 1
            elif entry.is_dir(follow_symlinks=False):
                # Level 2 scan
                try:
                    sub_entries = list(os.scandir(entry.path))
                except OSError:
                    sub_entries = []

                level2_size = 0
                for sub_entry in sub_entries:
                    if sub_entry.is_dir(follow_symlinks=False):
                        sub_size, _, _ = get_dir_size(sub_entry.path)
                        if sub_size > 0:
                            children.append({
                                "name": sub_entry.name,
                                "path": sub_entry.path,
                                "size_bytes": sub_size
                            })
                            level2_size += sub_size
                    elif sub_entry.is_file(follow_symlinks=False):
                        try:
                            f_size = sub_entry.stat(follow_symlinks=False).st_size
                            level2_size += f_size
                        except OSError:
                            pass

                # Calculate total recursive size of Level 1 entry
                total_entry_size, _, _ = get_dir_size(entry.path)
                total_size += total_entry_size

                # If there's size not accounted for by level 2 subfolders, label it
                other_size = total_entry_size - level2_size
                if other_size > 1024 * 1024 and len(children) > 0: # Only if > 1MB
                    children.append({
                        "name": "[Other files/folders]",
                        "path": entry.path,
                        "size_bytes": other_size
                    })

                # Context prefix if scanning multiple paths
                display_name = entry.name
                if len(root_paths) > 1:
                    parent_folder = os.path.basename(root_path)
                    display_name = f"[{parent_folder}] {entry.name}"

                items.append({
                    "name": display_name,
                    "category": category_name,
                    "path": entry.path,
                    "size_bytes": total_entry_size,
                    "children": children
                })
                item_count += 1

        # Clear line and print final stats for this root
        sys.stdout.write(f"\r  {Colors.OKGREEN}✓ Scanned {os.path.basename(root_path)}. Found {total_entries} items. Accum: {format_bytes(total_size)}{Colors.ENDC}\n")
        sys.stdout.flush()

    return items, total_size, item_count

def main():
    print(f"{Colors.BOLD}{Colors.HEADER}================================================={Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.HEADER}        macOS Cache & Temp Size Analyzer         {Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.HEADER}                  (Read-Only)                    {Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.HEADER}================================================={Colors.ENDC}")

    start_time = time.time()

    # Paths setup
    user_home = os.path.expanduser('~')
    
    # User Caches
    user_cache_path = os.path.join(user_home, 'Library/Caches')
    
    # System Caches
    system_cache_path = '/Library/Caches'
    
    # User Temp
    user_temp_path = os.environ.get('TMPDIR')
    if not user_temp_path:
        user_temp_path = tempfile.gettempdir()
    
    # System Temp
    system_temp_paths = ['/private/tmp', '/tmp', '/private/var/tmp']
    system_temp_path = None
    for p in system_temp_paths:
        if os.path.exists(p):
            system_temp_path = p
            break

    # Scanning configuration
    categories_config = [
        ("User Caches", [user_cache_path]),
        ("System Caches", [system_cache_path]),
        ("User Temp", [user_temp_path]),
        ("System Temp", [system_temp_path] if system_temp_path else []),
        ("Developer Caches", [
            os.path.join(user_home, 'Library/Developer/Xcode/DerivedData'),
            os.path.join(user_home, 'Library/Developer/Xcode/Archives'),
            os.path.join(user_home, 'Library/Developer/Xcode/iOS DeviceSupport')
        ]),
        ("Package Caches", [
            os.path.join(user_home, 'Library/Caches/Homebrew'),
            os.path.join(user_home, 'Library/Caches/pip'),
            os.path.join(user_home, '.cache/pip'),
            os.path.join(user_home, '.npm'),
            os.path.join(user_home, 'Library/Caches/CocoaPods')
        ]),
        ("Logs & Diagnostics", [
            os.path.join(user_home, 'Library/Logs'),
            '/Library/Logs'
        ]),
        ("Downloads & Mail", [
            os.path.join(user_home, 'Downloads'),
            os.path.join(user_home, 'Library/Containers/com.apple.mail/Data/Library/Mail Downloads')
        ])
    ]

    all_items = []
    categories_summary = {}
    grand_total = 0

    for name, paths in categories_config:
        items, size, count = scan_category(name, paths)
        all_items.extend(items)
        categories_summary[name] = {
            "size_bytes": size,
            "item_count": count
        }
        grand_total += size

    scan_duration = round(time.time() - start_time, 2)
    print(f"\n{Colors.BOLD}{Colors.OKGREEN}All scans completed in {scan_duration}s!{Colors.ENDC}")
    print(f"{Colors.BOLD}Grand Total Scanned Space: {Colors.WARNING}{format_bytes(grand_total)}{Colors.ENDC}")

    # Build report data
    report_data = {
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_size_bytes": grand_total,
        "categories": categories_summary,
        "items": all_items
    }

    # Generate HTML from template
    data_json_str = json.dumps(report_data)
    html_content = HTML_TEMPLATE.replace("{{DATA_JSON}}", data_json_str)

    # Output file path
    report_filename = "cache_report.html"
    report_path = os.path.abspath(report_filename)

    try:
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"\n{Colors.OKGREEN}Report successfully generated:{Colors.ENDC}")
        print(f"{Colors.UNDERLINE}{report_path}{Colors.ENDC}")
        
        # Open in web browser
        print(f"\nOpening report in your default browser...")
        webbrowser.open(f"file://{report_path}")
    except Exception as e:
        print(f"\n{Colors.FAIL}Error writing report file: {e}{Colors.ENDC}")

    print(f"\n{Colors.BOLD}{Colors.OKBLUE}Thank you for using Space Analyzer!{Colors.ENDC}\n")

if __name__ == "__main__":
    main()
