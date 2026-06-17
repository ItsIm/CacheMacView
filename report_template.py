# -*- coding: utf-8 -*-

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>macOS Space Analyzer (Read-Only)</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #0b0f19 0%, #111827 100%);
            --card-bg: rgba(17, 24, 39, 0.7);
            --card-border: rgba(255, 255, 255, 0.06);
            --card-hover-border: rgba(139, 92, 246, 0.4);
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --text-muted: #6b7280;
            --primary: #8b5cf6;
            --primary-glow: rgba(139, 92, 246, 0.15);
            --accent-cyan: #06b6d4;
            --accent-cyan-glow: rgba(6, 182, 212, 0.15);
            --danger: #ef4444;
            --warning: #f59e0b;
            --success: #10b981;
            
            --size-huge: #ef4444;
            --size-large: #f97316;
            --size-medium: #eab308;
            --size-small: #10b981;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }

        body {
            background: #070a13;
            background-image: 
                radial-gradient(at 0% 0%, rgba(99, 102, 241, 0.12) 0px, transparent 50%),
                radial-gradient(at 100% 0%, rgba(139, 92, 246, 0.1) 0px, transparent 50%),
                radial-gradient(at 50% 100%, rgba(6, 182, 212, 0.07) 0px, transparent 50%);
            color: var(--text-primary);
            min-height: 100vh;
            padding: 2.5rem 1.5rem;
            line-height: 1.5;
        }

        .container {
            max-width: 1280px;
            margin: 0 auto;
        }

        header {
            margin-bottom: 2.5rem;
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            padding-bottom: 1.5rem;
        }

        .logo-section h1 {
            font-family: 'Outfit', sans-serif;
            font-size: 2.25rem;
            font-weight: 700;
            background: linear-gradient(135deg, #fff 30%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.025em;
        }

        .logo-section p {
            color: var(--text-secondary);
            font-size: 0.95rem;
            margin-top: 0.25rem;
        }

        .scan-meta {
            text-align: right;
            font-size: 0.85rem;
            color: var(--text-muted);
        }
        
        .scan-meta span {
            color: var(--text-secondary);
            font-weight: 500;
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.25rem;
            margin-bottom: 2.5rem;
        }

        .stat-card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            border-radius: 1rem;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            position: relative;
            overflow: hidden;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 3px;
            background: var(--card-glow, var(--primary));
            opacity: 0.7;
        }

        .stat-card:hover {
            transform: translateY(-2px);
            border-color: rgba(255, 255, 255, 0.12);
            box-shadow: 0 10px 20px -10px rgba(0,0,0,0.5);
        }

        .stat-card.purple-theme {
            --card-glow: var(--primary);
        }
        .stat-card.cyan-theme {
            --card-glow: var(--accent-cyan);
        }
        .stat-card.amber-theme {
            --card-glow: var(--warning);
        }
        .stat-card.rose-theme {
            --card-glow: var(--danger);
        }

        .stat-label {
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.5rem;
        }

        .stat-val {
            font-family: 'Outfit', sans-serif;
            font-size: 2rem;
            font-weight: 700;
            color: #ffffff;
            line-height: 1.2;
            margin-bottom: 0.25rem;
        }

        .stat-desc {
            font-size: 0.8rem;
            color: var(--text-muted);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        /* Distribution & Category Overview */
        .overview-section {
            display: grid;
            grid-template-columns: 1fr;
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }
        
        @media(min-width: 1024px) {
            .overview-section {
                grid-template-columns: 3fr 2fr;
            }
        }

        .panel {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            border-radius: 1rem;
            padding: 1.75rem;
        }

        .panel-title {
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1.25rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .panel-title svg {
            color: var(--primary);
        }

        /* Distribution Visualizer */
        .dist-bar-container {
            height: 24px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 9999px;
            display: flex;
            overflow: hidden;
            margin-bottom: 1.5rem;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        .dist-segment {
            height: 100%;
            transition: all 0.5s ease;
            position: relative;
            cursor: pointer;
        }

        .dist-segment:hover {
            opacity: 0.9;
            filter: brightness(1.1);
        }

        .dist-legend {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 1rem;
        }

        .legend-item {
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            font-size: 0.85rem;
        }

        .legend-color {
            width: 12px;
            height: 12px;
            border-radius: 3px;
            margin-top: 3px;
            flex-shrink: 0;
        }

        .legend-info {
            display: flex;
            flex-direction: column;
        }

        .legend-name {
            font-weight: 500;
            color: var(--text-primary);
        }

        .legend-size {
            color: var(--text-secondary);
            font-weight: 600;
        }

        .legend-percent {
            color: var(--text-muted);
            font-size: 0.75rem;
        }

        /* Quick Cleanup Tips Card */
        .cleanup-tip-list {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .cleanup-tip-item {
            display: flex;
            gap: 0.75rem;
            font-size: 0.85rem;
        }

        .cleanup-tip-icon {
            color: var(--accent-cyan);
            flex-shrink: 0;
            margin-top: 0.15rem;
        }

        .cleanup-tip-text strong {
            color: #ffffff;
            display: block;
            margin-bottom: 0.15rem;
        }
        
        .cleanup-tip-text span {
            color: var(--text-secondary);
        }

        /* Controls: Filters, Tabs, Search */
        .controls-card {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 1rem;
            padding: 1.25rem;
            margin-bottom: 1.5rem;
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            align-items: center;
            justify-content: space-between;
        }

        .tabs-container {
            display: flex;
            flex-wrap: wrap;
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.05);
            padding: 0.25rem;
            border-radius: 0.75rem;
            gap: 0.25rem;
        }

        .tab-btn {
            background: transparent;
            border: none;
            color: var(--text-secondary);
            padding: 0.5rem 0.85rem;
            font-size: 0.8rem;
            font-weight: 600;
            border-radius: 0.5rem;
            cursor: pointer;
            transition: all 0.2s;
        }

        .tab-btn:hover {
            color: #ffffff;
            background: rgba(255, 255, 255, 0.03);
        }

        .tab-btn.active {
            background: var(--primary);
            color: #ffffff;
            box-shadow: 0 4px 12px rgba(139, 92, 246, 0.25);
        }

        .search-and-sort {
            display: flex;
            flex-wrap: wrap;
            gap: 0.75rem;
            flex-grow: 1;
            justify-content: flex-end;
            max-width: 600px;
        }

        .search-wrapper {
            position: relative;
            flex-grow: 1;
            min-width: 200px;
        }

        .search-input {
            width: 100%;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 0.75rem;
            padding: 0.5rem 1rem 0.5rem 2.25rem;
            color: #ffffff;
            font-size: 0.85rem;
            outline: none;
            transition: all 0.2s;
        }

        .search-input:focus {
            border-color: var(--primary);
            background: rgba(255, 255, 255, 0.08);
            box-shadow: 0 0 0 3px var(--primary-glow);
        }

        .search-icon {
            position: absolute;
            left: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            pointer-events: none;
        }

        .sort-select {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 0.75rem;
            padding: 0.5rem 1.75rem 0.5rem 1rem;
            color: #ffffff;
            font-size: 0.85rem;
            outline: none;
            cursor: pointer;
            appearance: none;
            -webkit-appearance: none;
            background-image: url("data:image/svg+xml;charset=UTF-8,%3csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%239ca3af' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3e%3cpolyline points='6 9 12 15 18 9'%3e%3c/polyline%3e%3c/svg%3e");
            background-repeat: no-repeat;
            background-position: right 0.75rem center;
            background-size: 1rem;
            min-width: 160px;
        }

        .sort-select:focus {
            border-color: var(--primary);
        }

        /* Results List / Tree View */
        .results-panel {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 1rem;
            overflow: hidden;
        }

        .results-header {
            display: grid;
            grid-template-columns: 2.5fr 1fr 1fr 1.5fr;
            padding: 1rem 1.5rem;
            background: rgba(255, 255, 255, 0.02);
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
            font-size: 0.8rem;
            font-weight: 700;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .results-list {
            max-height: 800px;
            overflow-y: auto;
        }

        .results-list::-webkit-scrollbar {
            width: 8px;
        }
        
        .results-list::-webkit-scrollbar-track {
            background: transparent;
        }
        
        .results-list::-webkit-scrollbar-thumb {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 999px;
        }

        .results-list::-webkit-scrollbar-thumb:hover {
            background: rgba(255, 255, 255, 0.2);
        }

        .tree-row {
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            transition: background 0.15s ease;
        }

        .tree-row:hover {
            background: rgba(255, 255, 255, 0.015);
        }

        .row-main {
            display: grid;
            grid-template-columns: 2.5fr 1fr 1fr 1.5fr;
            align-items: center;
            padding: 1rem 1.5rem;
            font-size: 0.9rem;
        }

        .col-name {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-weight: 500;
            color: #ffffff;
            cursor: pointer;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .folder-icon {
            color: #eab308;
            flex-shrink: 0;
            width: 18px;
            height: 18px;
        }

        .toggle-icon {
            color: var(--text-muted);
            cursor: pointer;
            width: 16px;
            height: 16px;
            transition: transform 0.2s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 4px;
        }

        .toggle-icon:hover {
            background: rgba(255, 255, 255, 0.08);
            color: #ffffff;
        }

        .toggle-icon.expanded {
            transform: rotate(90deg);
        }
        
        .toggle-placeholder {
            width: 16px;
            height: 16px;
            display: inline-block;
        }

        .col-category {
            color: var(--text-secondary);
            font-size: 0.8rem;
        }

        .category-badge {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.06);
            color: var(--text-secondary);
            padding: 0.2rem 0.5rem;
            border-radius: 0.5rem;
            font-size: 0.75rem;
            font-weight: 500;
            display: inline-block;
        }

        .category-badge.user-caches {
            background: rgba(139, 92, 246, 0.08);
            border-color: rgba(139, 92, 246, 0.2);
            color: #c084fc;
        }
        .category-badge.system-caches {
            background: rgba(59, 130, 246, 0.08);
            border-color: rgba(59, 130, 246, 0.2);
            color: #60a5fa;
        }
        .category-badge.user-temp {
            background: rgba(6, 182, 212, 0.08);
            border-color: rgba(6, 182, 212, 0.2);
            color: #22d3ee;
        }
        .category-badge.system-temp {
            background: rgba(245, 158, 11, 0.08);
            border-color: rgba(245, 158, 11, 0.2);
            color: #fbbf24;
        }
        .category-badge.dev-caches {
            background: rgba(99, 102, 241, 0.08);
            border-color: rgba(99, 102, 241, 0.2);
            color: #818cf8;
        }
        .category-badge.package-caches {
            background: rgba(16, 185, 129, 0.08);
            border-color: rgba(16, 185, 129, 0.2);
            color: #34d399;
        }
        .category-badge.logs-diagnostics {
            background: rgba(148, 163, 184, 0.08);
            border-color: rgba(148, 163, 184, 0.2);
            color: #cbd5e1;
        }
        .category-badge.downloads-mail {
            background: rgba(244, 63, 94, 0.08);
            border-color: rgba(244, 63, 94, 0.2);
            color: #fb7185;
        }

        .col-size {
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .size-indicator {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            display: inline-block;
        }

        .size-indicator.huge { background-color: var(--size-huge); box-shadow: 0 0 8px var(--size-huge); }
        .size-indicator.large { background-color: var(--size-large); }
        .size-indicator.medium { background-color: var(--size-medium); }
        .size-indicator.small { background-color: var(--size-small); }

        .col-actions {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            justify-content: flex-start;
        }

        .action-btn {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.05);
            color: var(--text-secondary);
            padding: 0.35rem 0.6rem;
            font-size: 0.75rem;
            border-radius: 0.5rem;
            cursor: pointer;
            transition: all 0.15s;
            display: flex;
            align-items: center;
            gap: 0.25rem;
        }

        .action-btn:hover {
            color: #ffffff;
            background: rgba(255, 255, 255, 0.08);
            border-color: rgba(255, 255, 255, 0.15);
        }

        .action-btn svg {
            width: 12px;
            height: 12px;
        }

        /* Subfolders container */
        .row-children {
            background: rgba(0, 0, 0, 0.15);
            border-top: 1px dashed rgba(255, 255, 255, 0.03);
            display: none;
            padding-left: 2.5rem;
        }

        .row-children.expanded {
            display: block;
        }

        .child-row {
            display: grid;
            grid-template-columns: 2.5fr 1fr 1fr 1.5fr;
            align-items: center;
            padding: 0.75rem 1.5rem 0.75rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.02);
            font-size: 0.85rem;
        }

        .child-row:last-child {
            border-bottom: none;
        }

        .child-row .col-name {
            color: var(--text-secondary);
            font-weight: 400;
        }

        /* Toast feedback */
        .toast {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            background: rgba(17, 24, 39, 0.9);
            border: 1px solid var(--primary);
            color: #ffffff;
            padding: 0.75rem 1.25rem;
            border-radius: 0.75rem;
            font-size: 0.85rem;
            font-weight: 500;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
            transform: translateY(100px);
            opacity: 0;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            z-index: 9999;
            backdrop-filter: blur(8px);
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .toast.show {
            transform: translateY(0);
            opacity: 1;
        }

        /* Empty State */
        .empty-state {
            display: none;
            text-align: center;
            padding: 4rem 2rem;
            color: var(--text-muted);
        }

        .empty-state svg {
            color: var(--text-muted);
            margin-bottom: 1rem;
            opacity: 0.5;
        }

        .empty-state h3 {
            color: var(--text-secondary);
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 0.25rem;
        }

        /* Modal Dialog */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.6);
            backdrop-filter: blur(4px);
            display: flex;
            align-items: center;
            justify-content: center;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.2s ease;
            z-index: 10000;
        }

        .modal-overlay.active {
            opacity: 1;
            pointer-events: auto;
        }

        .modal {
            background: #0f172a;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 1.25rem;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
            transform: scale(0.95);
            transition: transform 0.2s ease;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        }

        .modal-overlay.active .modal {
            transform: scale(1);
        }

        .modal-title {
            font-family: 'Outfit', sans-serif;
            font-size: 1.25rem;
            font-weight: 700;
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .modal-body {
            font-size: 0.9rem;
            color: var(--text-secondary);
            margin-bottom: 1.5rem;
        }

        .code-box {
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.08);
            font-family: 'Courier New', Courier, monospace;
            padding: 0.75rem;
            border-radius: 0.5rem;
            font-size: 0.8rem;
            color: #a78bfa;
            margin: 0.75rem 0;
            word-break: break-all;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .modal-actions {
            display: flex;
            justify-content: flex-end;
            gap: 0.75rem;
        }

        .btn {
            padding: 0.5rem 1.25rem;
            font-size: 0.85rem;
            font-weight: 600;
            border-radius: 0.5rem;
            cursor: pointer;
            transition: all 0.15s;
        }

        .btn-secondary {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.08);
            color: var(--text-primary);
        }
        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.1);
        }

        .btn-primary {
            background: var(--primary);
            border: 1px solid transparent;
            color: #ffffff;
        }
        .btn-primary:hover {
            opacity: 0.9;
        }
    </style>
</head>
<body>

    <div class="container">
        
        <!-- Header -->
        <header>
            <div class="logo-section">
                <h1>macOS Disk Space Analyzer</h1>
                <p>Interactive storage analysis report (Read-Only Scan)</p>
            </div>
            <div class="scan-meta">
                Scanned on: <span id="scan-time">-</span><br>
                Host OS: <span>macOS</span>
            </div>
        </header>

        <!-- Stats Overview Cards -->
        <div class="stats-grid">
            <div class="stat-card purple-theme">
                <div class="stat-label">Cache Space</div>
                <div class="stat-val" id="stat-total-cache">0 B</div>
                <div class="stat-desc" id="stat-desc-cache">Includes App, Dev & Pkg caches</div>
            </div>
            <div class="stat-card cyan-theme">
                <div class="stat-label">Temp & Logs Space</div>
                <div class="stat-val" id="stat-total-temp">0 B</div>
                <div class="stat-desc" id="stat-desc-temp">Includes Temp directories & logs</div>
            </div>
            <div class="stat-card amber-theme">
                <div class="stat-label">Largest Folder</div>
                <div class="stat-val" style="font-size: 1.4rem; padding: 0.45rem 0;" id="stat-largest-name">-</div>
                <div class="stat-desc" id="stat-largest-size">0 B</div>
            </div>
            <div class="stat-card rose-theme">
                <div class="stat-label">Total Cleanable</div>
                <div class="stat-val" id="stat-total-overall">0 B</div>
                <div class="stat-desc">Calculated across all scanned paths</div>
            </div>
        </div>

        <!-- Visual Distribution & Tips Panel -->
        <div class="overview-section">
            
            <!-- Space Distribution Card -->
            <div class="panel">
                <div class="panel-title">
                    <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M11 3.055A9.003 9.003 0 1020.945 13H11V3.055z"></path><path stroke-linecap="round" stroke-linejoin="round" d="M20.488 9H15V3.512A9.025 9.025 0 0120.488 9z"></path></svg>
                    Space Allocation by Category
                </div>
                
                <!-- Dynamic progress segment bar -->
                <div class="dist-bar-container" id="distribution-bar">
                    <!-- Loaded via JS -->
                </div>
                
                <!-- Legend containing detailed sizes -->
                <div class="dist-legend" id="distribution-legend">
                    <!-- Loaded via JS -->
                </div>
            </div>

            <!-- Quick Tips Panel -->
            <div class="panel">
                <div class="panel-title">
                    <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9.663 17h4.673M12 3v1m6.364 .364l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 113.536 0V21h2v-2.757"></path></svg>
                    Mac Cleanup Insights
                </div>
                <div class="cleanup-tip-list">
                    <div class="cleanup-tip-item">
                        <div class="cleanup-tip-icon">✓</div>
                        <div class="cleanup-tip-text">
                            <strong>Xcode DerivedData</strong>
                            <span>Safe to clean `DerivedData`. It is rebuild automatically by Xcode next time you build the project.</span>
                        </div>
                    </div>
                    <div class="cleanup-tip-item">
                        <div class="cleanup-tip-icon">✓</div>
                        <div class="cleanup-tip-text">
                            <strong>Package Caches (npm / Homebrew)</strong>
                            <span>Cleaning package manager caches releases space. Dependencies will be downloaded fresh next time they are requested.</span>
                        </div>
                    </div>
                    <div class="cleanup-tip-item">
                        <div class="cleanup-tip-icon">⚠</div>
                        <div class="cleanup-tip-text">
                            <strong>Zero Auto-Deletion</strong>
                            <span>This application runs in strict read-only mode and will never delete any files automatically. You have full manual control.</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Table Filters and Search Controls -->
        <div class="controls-card">
            <!-- Tabs -->
            <div class="tabs-container">
                <button class="tab-btn active" onclick="filterCategory('all', this)">All</button>
                <button class="tab-btn" onclick="filterCategory('User Caches', this)">User Caches</button>
                <button class="tab-btn" onclick="filterCategory('System Caches', this)">System Caches</button>
                <button class="tab-btn" onclick="filterCategory('Developer Caches', this)">Developer</button>
                <button class="tab-btn" onclick="filterCategory('Package Caches', this)">Packages</button>
                <button class="tab-btn" onclick="filterCategory('Logs & Diagnostics', this)">Logs</button>
                <button class="tab-btn" onclick="filterCategory('Downloads & Mail', this)">Downloads</button>
            </div>
            
            <!-- Search & Sort -->
            <div class="search-and-sort">
                <div class="search-wrapper">
                    <svg class="search-icon" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                    <input type="text" class="search-input" id="search-box" placeholder="Search by folder name..." oninput="handleSearch()">
                </div>
                <select class="sort-select" id="sort-box" onchange="handleSort()">
                    <option value="size-desc">Size: Largest First</option>
                    <option value="size-asc">Size: Smallest First</option>
                    <option value="name-asc">Name: A to Z</option>
                    <option value="name-desc">Name: Z to A</option>
                </select>
            </div>
        </div>

        <!-- Table Panel -->
        <div class="results-panel">
            <div class="results-header">
                <div>Folder Name / Path</div>
                <div>Category</div>
                <div>Size</div>
                <div>Actions</div>
            </div>
            
            <div class="results-list" id="folders-container">
                <!-- Rows loaded via JS -->
            </div>

            <!-- Empty State -->
            <div class="empty-state" id="empty-state">
                <svg width="48" height="48" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                <h3>No folders matched your filters</h3>
                <p>Try resetting the search or category filter</p>
            </div>
        </div>

    </div>

    <!-- Toast popup -->
    <div class="toast" id="toast">
        <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"></path></svg>
        <span id="toast-message">Path copied!</span>
    </div>

    <!-- Modal Dialog for Delete Info -->
    <div class="modal-overlay" id="modal-overlay" onclick="closeModal()">
        <div class="modal" onclick="event.stopPropagation()">
            <div class="modal-title">
                <svg width="24" height="24" fill="none" stroke="#ef4444" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                How to Clean This Folder
            </div>
            <div class="modal-body">
                <p>You can remove this directory by opening Terminal and running the command below. Note that apps will regenerate cache files when they are opened next time.</p>
                <div class="code-box">
                    <span id="cleanup-command">rm -rf /path/to/folder</span>
                    <button class="action-btn" onclick="copyModalCommand()">Copy</button>
                </div>
                <p style="margin-top: 1rem; font-size: 0.8rem; color: var(--text-muted);">
                    <strong>Warning:</strong> Always double check paths before running <code>rm -rf</code> commands in Terminal.
                </p>
            </div>
            <div class="modal-actions">
                <button class="btn btn-secondary" onclick="closeModal()">Close</button>
                <button class="btn btn-primary" id="open-finder-btn">Open in Finder</button>
            </div>
        </div>
    </div>

    <script>
        // Injected data placeholder from Python script
        const SCAN_DATA = {{DATA_JSON}};

        // Global filter states
        let currentCategory = 'all';
        let searchQuery = '';
        let currentSort = 'size-desc';

        // Helpers
        function formatBytes(bytes) {
            if (bytes === 0) return '0 B';
            const k = 1024;
            const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }

        function getSizeClass(bytes) {
            if (bytes > 1024 * 1024 * 1024) return 'huge'; // > 1GB
            if (bytes > 100 * 1024 * 1024) return 'large'; // > 100MB
            if (bytes > 10 * 1024 * 1024) return 'medium'; // > 10MB
            return 'small';
        }

        function getCategoryClass(cat) {
            switch(cat) {
                case 'User Caches': return 'user-caches';
                case 'System Caches': return 'system-caches';
                case 'User Temp': return 'user-temp';
                case 'System Temp': return 'system-temp';
                case 'Developer Caches': return 'dev-caches';
                case 'Package Caches': return 'package-caches';
                case 'Logs & Diagnostics': return 'logs-diagnostics';
                case 'Downloads & Mail': return 'downloads-mail';
                default: return '';
            }
        }

        function showToast(message) {
            const toast = document.getElementById('toast');
            document.getElementById('toast-message').textContent = message;
            toast.classList.add('show');
            setTimeout(() => {
                toast.classList.remove('show');
            }, 2000);
        }

        function copyToClipboard(text) {
            navigator.clipboard.writeText(text).then(() => {
                showToast("Path copied to clipboard!");
            }).catch(err => {
                showToast("Failed to copy path");
            });
        }

        // Initialize UI Elements
        document.addEventListener('DOMContentLoaded', () => {
            // Set scan metadata
            document.getElementById('scan-time').textContent = SCAN_DATA.scan_time;

            // Compute totals for UI
            let totalCache = 0;
            let totalTemp = 0;
            let totalDev = 0;
            let totalPkg = 0;
            let totalLogs = 0;
            let totalDownloads = 0;
            let overallBytes = 0;

            Object.keys(SCAN_DATA.categories).forEach(catKey => {
                const cat = SCAN_DATA.categories[catKey];
                overallBytes += cat.size_bytes;
                if (catKey === "User Caches" || catKey === "System Caches") {
                    totalCache += cat.size_bytes;
                } else if (catKey === "User Temp" || catKey === "System Temp") {
                    totalTemp += cat.size_bytes;
                } else if (catKey === "Developer Caches") {
                    totalDev += cat.size_bytes;
                } else if (catKey === "Package Caches") {
                    totalPkg += cat.size_bytes;
                } else if (catKey === "Logs & Diagnostics") {
                    totalLogs += cat.size_bytes;
                } else if (catKey === "Downloads & Mail") {
                    totalDownloads += cat.size_bytes;
                }
            });

            document.getElementById('stat-total-cache').textContent = formatBytes(totalCache + totalDev + totalPkg);
            document.getElementById('stat-desc-cache').textContent = "Caches, Dev & Packages";

            document.getElementById('stat-total-temp').textContent = formatBytes(totalTemp + totalLogs);
            document.getElementById('stat-desc-temp').textContent = "Temp folders & logs";

            document.getElementById('stat-total-overall').textContent = formatBytes(overallBytes);

            // Find largest folder
            let largestItem = { name: 'None', size_bytes: 0 };
            SCAN_DATA.items.forEach(item => {
                if (item.size_bytes > largestItem.size_bytes) {
                    largestItem = item;
                }
            });
            document.getElementById('stat-largest-name').textContent = largestItem.name;
            document.getElementById('stat-largest-size').textContent = formatBytes(largestItem.size_bytes);

            // Build Visual Charts & Legend
            renderDistribution(overallBytes);

            // Initial render of folder list
            renderFolderList();
        });

        const CATEGORY_COLORS = {
            "User Caches": "#8b5cf6",
            "System Caches": "#3b82f6",
            "User Temp": "#06b6d4",
            "System Temp": "#f59e0b",
            "Developer Caches": "#6366f1",
            "Package Caches": "#10b981",
            "Logs & Diagnostics": "#64748b",
            "Downloads & Mail": "#f43f5e"
        };

        function renderDistribution(overallBytes) {
            const bar = document.getElementById('distribution-bar');
            const legend = document.getElementById('distribution-legend');
            bar.innerHTML = '';
            legend.innerHTML = '';

            if (overallBytes === 0) {
                bar.innerHTML = '<div style="width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; font-size: 0.75rem; color: var(--text-muted);">No data found</div>';
                return;
            }

            const cats = Object.keys(SCAN_DATA.categories);
            cats.forEach(catKey => {
                const cat = SCAN_DATA.categories[catKey];
                const pct = (cat.size_bytes / overallBytes) * 100;
                
                if (pct > 0.1) {
                    const segment = document.createElement('div');
                    segment.className = 'dist-segment';
                    segment.style.width = `${pct}%`;
                    segment.style.backgroundColor = CATEGORY_COLORS[catKey];
                    segment.title = `${catKey}: ${formatBytes(cat.size_bytes)} (${pct.toFixed(1)}%)`;
                    segment.onclick = () => {
                        // Filter by this category on segment click
                        const btns = document.querySelectorAll('.tab-btn');
                        btns.forEach(btn => {
                            if (btn.textContent.trim() === catKey || (btn.textContent.trim() === 'Packages' && catKey === 'Package Caches') || (btn.textContent.trim() === 'Developer' && catKey === 'Developer Caches') || (btn.textContent.trim() === 'Logs' && catKey === 'Logs & Diagnostics') || (btn.textContent.trim() === 'Downloads' && catKey === 'Downloads & Mail')) {
                                btn.click();
                            }
                        });
                    };
                    bar.appendChild(segment);
                }

                // Add to legend
                const legendItem = document.createElement('div');
                legendItem.className = 'legend-item';
                legendItem.innerHTML = `
                    <div class="legend-color" style="background-color: ${CATEGORY_COLORS[catKey]}"></div>
                    <div class="legend-info">
                        <span class="legend-name">${catKey}</span>
                        <span class="legend-size">${formatBytes(cat.size_bytes)}</span>
                        <span class="legend-percent">${pct.toFixed(1)}% of total</span>
                    </div>
                `;
                legend.appendChild(legendItem);
            });
        }

        // Tree rendering logic
        function renderFolderList() {
            const container = document.getElementById('folders-container');
            container.innerHTML = '';

            // Filter items
            let filteredItems = SCAN_DATA.items.filter(item => {
                // Category match
                if (currentCategory !== 'all' && item.category !== currentCategory) {
                    return false;
                }
                // Search match (name or path)
                if (searchQuery) {
                    const matchName = item.name.toLowerCase().includes(searchQuery);
                    const matchPath = item.path.toLowerCase().includes(searchQuery);
                    let matchChild = false;
                    if (item.children && item.children.length) {
                        matchChild = item.children.some(child => 
                            child.name.toLowerCase().includes(searchQuery) || child.path.toLowerCase().includes(searchQuery)
                        );
                    }
                    return matchName || matchPath || matchChild;
                }
                return true;
            });

            // Sort items
            filteredItems.sort((a, b) => {
                if (currentSort === 'size-desc') return b.size_bytes - a.size_bytes;
                if (currentSort === 'size-asc') return a.size_bytes - b.size_bytes;
                if (currentSort === 'name-asc') return a.name.localeCompare(b.name);
                if (currentSort === 'name-desc') return b.name.localeCompare(a.name);
                return 0;
            });

            // Show empty state if no match
            const emptyState = document.getElementById('empty-state');
            if (filteredItems.length === 0) {
                emptyState.style.display = 'block';
                return;
            } else {
                emptyState.style.display = 'none';
            }

            filteredItems.forEach((item, index) => {
                const uniqueId = `row-${index}`;
                const hasChildren = item.children && item.children.length > 0;
                
                const row = document.createElement('div');
                row.className = 'tree-row';
                
                // Construct Main Row
                let toggleElement = '<span class="toggle-placeholder"></span>';
                if (hasChildren) {
                    toggleElement = `
                        <div class="toggle-icon" onclick="toggleExpand('${uniqueId}', event)">
                            <svg width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"></polyline></svg>
                        </div>
                    `;
                }

                row.innerHTML = `
                    <div class="row-main">
                        <div class="col-name" onclick="${hasChildren ? `toggleExpand('${uniqueId}', event)` : `copyToClipboard('${item.path.replace(/'/g, "\\'")}')`}" title="${item.path}">
                            ${toggleElement}
                            <svg class="folder-icon" fill="currentColor" viewBox="0 0 20 20"><path d="M2 6a2 2 0 012-2h5l2 2h5a2 2 0 012 2v6a2 2 0 01-2 2H4a2 2 0 01-2-2V6z"></path></svg>
                            <span>${item.name}</span>
                        </div>
                        <div class="col-category">
                            <span class="category-badge ${getCategoryClass(item.category)}">${item.category}</span>
                        </div>
                        <div class="col-size">
                            <span class="size-indicator ${getSizeClass(item.size_bytes)}"></span>
                            ${formatBytes(item.size_bytes)}
                        </div>
                        <div class="col-actions">
                            <button class="action-btn" onclick="copyToClipboard('${item.path.replace(/'/g, "\\'")}')" title="Copy absolute path">
                                <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3"></path></svg>
                                Copy Path
                            </button>
                            <button class="action-btn" onclick="showCleanupModal('${item.name.replace(/'/g, "\\'")}', '${item.path.replace(/'/g, "\\'")}')" title="Cleanup instructions">
                                <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                                Clean
                            </button>
                        </div>
                    </div>
                `;

                // Construct Children Row if children exist
                if (hasChildren) {
                    const childrenContainer = document.createElement('div');
                    childrenContainer.id = `children-${uniqueId}`;
                    childrenContainer.className = 'row-children';
                    
                    // Sort children by size descending
                    const sortedChildren = [...item.children].sort((a,b) => b.size_bytes - a.size_bytes);

                    sortedChildren.forEach(child => {
                        const childRow = document.createElement('div');
                        childRow.className = 'child-row';
                        childRow.innerHTML = `
                            <div class="col-name" style="padding-left: 1rem;" onclick="copyToClipboard('${child.path.replace(/'/g, "\\'")}')" title="${child.path}">
                                <svg class="folder-icon" style="color: rgba(234, 179, 8, 0.65)" fill="currentColor" viewBox="0 0 20 20"><path d="M2 6a2 2 0 012-2h5l2 2h5a2 2 0 012 2v6a2 2 0 01-2 2H4a2 2 0 01-2-2V6z"></path></svg>
                                <span>${child.name}</span>
                            </div>
                            <div class="col-category"></div>
                            <div class="col-size">
                                <span class="size-indicator ${getSizeClass(child.size_bytes)}"></span>
                                ${formatBytes(child.size_bytes)}
                            </div>
                            <div class="col-actions">
                                <button class="action-btn" onclick="copyToClipboard('${child.path.replace(/'/g, "\\'")}')" title="Copy path">
                                    <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8 5H6a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2v-1M8 5a2 2 0 002 2h2a2 2 0 002-2M8 5a2 2 0 012-2h2a2 2 0 012 2m0 0h2a2 2 0 012 2v3m2 4H10m0 0l3-3m-3 3l3 3"></path></svg>
                                </button>
                                <button class="action-btn" onclick="showCleanupModal('${child.name.replace(/'/g, "\\'")}', '${child.path.replace(/'/g, "\\'")}')" title="Cleanup instructions">
                                    <svg fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                                </button>
                            </div>
                        `;
                        childrenContainer.appendChild(childRow);
                    });
                    row.appendChild(childrenContainer);
                }

                container.appendChild(row);
            });
        }

        function toggleExpand(rowId, event) {
            event.stopPropagation();
            const childDiv = document.getElementById(`children-${rowId}`);
            const toggleIcon = event.currentTarget.closest('.row-main').querySelector('.toggle-icon');
            
            if (childDiv.classList.contains('expanded')) {
                childDiv.classList.remove('expanded');
                if (toggleIcon) toggleIcon.classList.remove('expanded');
            } else {
                childDiv.classList.add('expanded');
                if (toggleIcon) toggleIcon.classList.add('expanded');
            }
        }

        // Filtering & Searching Handlers
        function filterCategory(category, element) {
            currentCategory = category;
            
            // Toggle active tabs
            const tabs = document.querySelectorAll('.tab-btn');
            tabs.forEach(tab => tab.classList.remove('active'));
            element.classList.add('active');

            renderFolderList();
        }

        function handleSearch() {
            searchQuery = document.getElementById('search-box').value.trim().toLowerCase();
            renderFolderList();
        }

        function handleSort() {
            currentSort = document.getElementById('sort-box').value;
            renderFolderList();
        }

        // Cleanup Modal Actions
        let activePath = "";
        function showCleanupModal(name, path) {
            activePath = path;
            const command = `rm -rf "${path}"`;
            document.getElementById('cleanup-command').textContent = command;
            
            // Set up Open in Finder action
            const openFinderBtn = document.getElementById('open-finder-btn');
            openFinderBtn.onclick = () => {
                copyToClipboard(path);
                showToast("Copied path! Paste in Finder (Cmd+Shift+G) to open.");
            };
            
            document.getElementById('modal-overlay').classList.add('active');
        }

        function closeModal() {
            document.getElementById('modal-overlay').classList.remove('active');
        }

        function copyModalCommand() {
            const cmd = document.getElementById('cleanup-command').textContent;
            copyToClipboard(cmd);
            closeModal();
        }
    </script>
</body>
</html>
"""
