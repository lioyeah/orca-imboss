#!/usr/bin/env python3
"""
Generate a high-fidelity SVG canvas representing the baseline imboss UI architecture
and convert it to a native .figcraft document for FigCraft inspection and editing.
"""

import os
import subprocess

def create_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2840 1860" width="2840" height="1860" style="background:#141416; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Gradients -->
    <linearGradient id="bgLight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7f7f9"/>
      <stop offset="100%" stop-color="#ededed"/>
    </linearGradient>
    <linearGradient id="titaniumGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2c3038"/>
      <stop offset="50%" stop-color="#1f232a"/>
      <stop offset="100%" stop-color="#13161c"/>
    </linearGradient>
    <linearGradient id="chipGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="100%" stop-color="#b45309"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#2563eb"/>
    </linearGradient>
    <filter id="shadowLight" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="8" stdDeviation="16" flood-color="#000000" flood-opacity="0.08"/>
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#000000" flood-opacity="0.04"/>
    </filter>
    <filter id="shadowDark" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="12" stdDeviation="24" flood-color="#000000" flood-opacity="0.45"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#000000" flood-opacity="0.25"/>
    </filter>
    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="4" stdDeviation="10" flood-color="#000000" flood-opacity="0.15"/>
    </filter>
  </defs>

  <!-- ====================================================================== -->
  <!-- CANVAS HEADER & TITLE -->
  <!-- ====================================================================== -->
  <g id="canvas-header" transform="translate(60, 40)">
    <text x="0" y="24" fill="#ffffff" font-size="24" font-weight="700" letter-spacing="-0.5px">imboss UI/UX Baseline Design Architecture</text>
    <text x="0" y="46" fill="#888890" font-size="14">Extracted directly from codebase v1.20.0 · Design System &amp; Component Canvas for FigCraft</text>
  </g>

  <!-- ====================================================================== -->
  <!-- FRAME 1: DESKTOP APP SHELL & CHAT VIEW (LIGHT THEME) -->
  <!-- ====================================================================== -->
  <g id="frame-chat-light" transform="translate(60, 100)">
    <!-- Window frame shadow & background -->
    <rect width="1280" height="800" rx="14" fill="#f4f4f6" filter="url(#shadowDark)" stroke="#2f3036" stroke-width="1"/>
    
    <!-- Titlebar macOS dots -->
    <g transform="translate(18, 16)">
      <circle cx="0" cy="0" r="5.5" fill="#ff5f57"/>
      <circle cx="16" cy="0" r="5.5" fill="#febc2e"/>
      <circle cx="32" cy="0" r="5.5" fill="#28c840"/>
    </g>
    <text x="640" y="22" fill="#555560" font-size="12" font-weight="600" text-anchor="middle">imboss — Core Chat</text>

    <!-- COLUMN 1: LEFT NAV BAR (Width 56) -->
    <g id="nav-bar-light" transform="translate(0, 40)">
      <rect width="56" height="760" fill="#ebecef" stroke="#e0e0e4" stroke-width="1"/>
      
      <!-- Nav Icons -->
      <!-- Item: Chat (Active) -->
      <rect x="8" y="16" width="40" height="40" rx="10" fill="#007aff"/>
      <circle cx="28" cy="36" r="8" fill="none" stroke="#ffffff" stroke-width="2"/>
      
      <!-- Item: Employees -->
      <g transform="translate(8, 68)" opacity="0.6">
        <rect width="40" height="40" rx="10" fill="transparent"/>
        <circle cx="20" cy="20" r="6" fill="#444450"/>
      </g>
      <!-- Item: Projects -->
      <g transform="translate(8, 120)" opacity="0.6">
        <rect width="40" height="40" rx="10" fill="transparent"/>
        <rect x="14" y="14" width="12" height="12" rx="2" fill="none" stroke="#444450" stroke-width="2"/>
      </g>
      <!-- Item: Settings (Bottom) -->
      <g transform="translate(8, 690)" opacity="0.6">
        <circle cx="20" cy="20" r="7" fill="none" stroke="#444450" stroke-width="2"/>
      </g>
    </g>

    <!-- COLUMN 2: LIST PANE (Width 270) -->
    <g id="list-pane-light" transform="translate(56, 40)">
      <rect width="270" height="760" fill="#f8f8fa" stroke="#e3e3e7" stroke-width="1"/>
      
      <!-- List Pane Header -->
      <text x="18" y="32" fill="#1a1a1e" font-size="18" font-weight="700">Chats</text>
      <!-- Pane Action Button (+) -->
      <g transform="translate(224, 16)">
        <rect width="28" height="28" rx="6" fill="#e8e8ed" stroke="#d5d5db" stroke-width="1"/>
        <path d="M14 8v12M8 14h12" stroke="#222" stroke-width="1.8" stroke-linecap="round"/>
      </g>

      <!-- Search & Filter Bar -->
      <g transform="translate(16, 52)">
        <rect width="238" height="32" rx="7" fill="#ffffff" stroke="#dcdce2" stroke-width="1"/>
        <text x="12" y="21" fill="#9999a2" font-size="12">Search chats...</text>
        <rect x="196" y="7" width="32" height="18" rx="4" fill="#f0f0f4"/>
        <text x="212" y="19" fill="#888894" font-size="10" text-anchor="middle">⌘K</text>
      </g>

      <!-- Chat Item 1 (Selected) -->
      <g transform="translate(10, 96)">
        <rect width="250" height="66" rx="8" fill="#e9effd" stroke="#bfd6fe" stroke-width="1"/>
        <circle cx="28" cy="33" r="14" fill="#007aff"/>
        <text x="28" y="37" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">A</text>
        <text x="50" y="26" fill="#0f172a" font-size="13" font-weight="600">UI/UX Redesign Sprint</text>
        <text x="50" y="44" fill="#475569" font-size="11">How should we streamline the...</text>
        <text x="236" y="24" fill="#94a3b8" font-size="10" text-anchor="end">14:15</text>
      </g>

      <!-- Chat Item 2 -->
      <g transform="translate(10, 168)">
        <rect width="250" height="66" rx="8" fill="transparent"/>
        <circle cx="28" cy="33" r="14" fill="#64748b"/>
        <text x="28" y="37" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">E</text>
        <text x="50" y="26" fill="#1e293b" font-size="13" font-weight="500">Database Synchronization</text>
        <text x="50" y="44" fill="#64748b" font-size="11">Upstream v1.20.0 merged clean...</text>
        <text x="236" y="24" fill="#94a3b8" font-size="10" text-anchor="end">Yesterday</text>
      </g>

      <!-- Chat Item 3 -->
      <g transform="translate(10, 240)">
        <rect width="250" height="66" rx="8" fill="transparent"/>
        <circle cx="28" cy="33" r="14" fill="#10b981"/>
        <text x="28" y="37" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">G</text>
        <text x="50" y="26" fill="#1e293b" font-size="13" font-weight="500">Task Graph Metro-Rail</text>
        <text x="50" y="44" fill="#64748b" font-size="11">Verification of connector paths...</text>
        <text x="236" y="24" fill="#94a3b8" font-size="10" text-anchor="end">Nov 8</text>
      </g>
    </g>

    <!-- COLUMN 3: MAIN CHAT STAGE (Width 954) -->
    <g id="chat-stage-light" transform="translate(326, 40)">
      <rect width="954" height="760" fill="#ffffff"/>

      <!-- Stage Top Header -->
      <g id="chat-header-light">
        <rect width="954" height="52" fill="#ffffff" stroke="#eaeaea" stroke-width="1"/>
        <text x="24" y="32" fill="#0f172a" font-size="15" font-weight="700">UI/UX Redesign Sprint</text>
        <rect x="180" y="17" width="56" height="20" rx="4" fill="#eff6ff"/>
        <text x="208" y="31" fill="#2563eb" font-size="11" font-weight="500" text-anchor="middle">#design</text>

        <!-- Right Header Actions -->
        <g transform="translate(860, 14)">
          <rect width="26" height="26" rx="6" fill="#f1f5f9"/>
          <path d="M13 8v10M8 13h10" stroke="#475569" stroke-width="1.6" stroke-linecap="round"/>
        </g>
        <g transform="translate(900, 14)">
          <circle cx="13" cy="13" r="13" fill="#f1f5f9"/>
          <circle cx="13" cy="13" r="4" fill="none" stroke="#475569" stroke-width="1.6"/>
        </g>
      </g>

      <!-- Message Feed Area -->
      <g id="message-feed-light" transform="translate(0, 52)">
        <!-- User Message Bubble -->
        <g transform="translate(480, 28)">
          <rect width="440" height="68" rx="12" fill="#007aff" filter="url(#shadowLight)"/>
          <text x="20" y="26" fill="#ffffff" font-size="13" font-weight="400">我们可以把整个客户端的布局和视觉设计系统在</text>
          <text x="20" y="48" fill="#ffffff" font-size="13" font-weight="400">FigCraft 中先进行完整的设计打磨吗？</text>
        </g>

        <!-- Assistant Message Bubble -->
        <g transform="translate(34, 116)">
          <circle cx="16" cy="16" r="16" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="16" y="20" fill="#2563eb" font-size="12" font-weight="700" text-anchor="middle">AI</text>
          
          <rect x="46" y="0" width="620" height="150" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
          <text x="68" y="28" fill="#0f172a" font-size="13" font-weight="700">完全可以，而且强烈推荐设计先行（Design-First）！</text>
          <text x="68" y="52" fill="#334155" font-size="13">我们已将当前代码库中的所有 Token 与组件骨架抽取到 FigCraft 中：</text>
          
          <!-- Callout card inside assistant bubble -->
          <rect x="68" y="68" width="576" height="60" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
          <text x="86" y="92" fill="#1e293b" font-size="12" font-weight="600">🎯 第一阶段：全局 App 框架与 Design Tokens 体系</text>
          <text x="86" y="112" fill="#64748b" font-size="11">覆盖 56px 侧边栏、270px 列表面板、主会话工作区及自适应栅格规范。</text>
        </g>
      </g>

      <!-- Bottom Docked Composer Bar -->
      <g id="composer-bar-light" transform="translate(34, 630)">
        <rect width="886" height="106" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" filter="url(#shadowLight)"/>
        <text x="20" y="32" fill="#94a3b8" font-size="13">Ask anything, press Enter to send, Shift+Enter for newline...</text>
        
        <!-- Bottom toolbar in composer -->
        <g transform="translate(16, 68)">
          <!-- Attach Project Button -->
          <rect width="84" height="26" rx="6" fill="#f1f5f9"/>
          <text x="42" y="17" fill="#475569" font-size="11" text-anchor="middle">+ Attach</text>
          <!-- Mention Employee Button -->
          <rect x="94" width="84" height="26" rx="6" fill="#f1f5f9"/>
          <text x="136" y="17" fill="#475569" font-size="11" text-anchor="middle">@ Employee</text>
          
          <!-- Send Button (Right) -->
          <rect x="806" y="-4" width="64" height="30" rx="8" fill="#007aff"/>
          <text x="838" y="15" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">Send</text>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- FRAME 2: DESKTOP APP SHELL & CHAT VIEW (DARK THEME) -->
  <!-- ====================================================================== -->
  <g id="frame-chat-dark" transform="translate(1440, 100)">
    <!-- Window frame shadow & background -->
    <rect width="1280" height="800" rx="14" fill="#141416" filter="url(#shadowDark)" stroke="#26272b" stroke-width="1"/>
    
    <!-- Titlebar macOS dots -->
    <g transform="translate(18, 16)">
      <circle cx="0" cy="0" r="5.5" fill="#ff5f57"/>
      <circle cx="16" cy="0" r="5.5" fill="#febc2e"/>
      <circle cx="32" cy="0" r="5.5" fill="#28c840"/>
    </g>
    <text x="640" y="22" fill="#888890" font-size="12" font-weight="600" text-anchor="middle">imboss — Core Chat (Dark Mode)</text>

    <!-- COLUMN 1: LEFT NAV BAR (Dark) -->
    <g id="nav-bar-dark" transform="translate(0, 40)">
      <rect width="56" height="760" fill="#111113" stroke="#222226" stroke-width="1"/>
      <rect x="8" y="16" width="40" height="40" rx="10" fill="#2563eb"/>
      <circle cx="28" cy="36" r="8" fill="none" stroke="#ffffff" stroke-width="2"/>
      <g transform="translate(8, 68)" opacity="0.4">
        <circle cx="20" cy="20" r="6" fill="#ffffff"/>
      </g>
      <g transform="translate(8, 120)" opacity="0.4">
        <rect x="14" y="14" width="12" height="12" rx="2" fill="none" stroke="#ffffff" stroke-width="2"/>
      </g>
    </g>

    <!-- COLUMN 2: LIST PANE (Dark) -->
    <g id="list-pane-dark" transform="translate(56, 40)">
      <rect width="270" height="760" fill="#18181b" stroke="#26272b" stroke-width="1"/>
      <text x="18" y="32" fill="#f4f4f5" font-size="18" font-weight="700">Chats</text>
      <g transform="translate(224, 16)">
        <rect width="28" height="28" rx="6" fill="#27272a" stroke="#3f3f46" stroke-width="1"/>
        <path d="M14 8v12M8 14h12" stroke="#fafafa" stroke-width="1.8" stroke-linecap="round"/>
      </g>

      <!-- Search & Filter Bar -->
      <g transform="translate(16, 52)">
        <rect width="238" height="32" rx="7" fill="#27272a" stroke="#3f3f46" stroke-width="1"/>
        <text x="12" y="21" fill="#71717a" font-size="12">Search chats...</text>
      </g>

      <!-- Chat Item 1 (Selected Dark) -->
      <g transform="translate(10, 96)">
        <rect width="250" height="66" rx="8" fill="#1e293b" stroke="#334155" stroke-width="1"/>
        <circle cx="28" cy="33" r="14" fill="#3b82f6"/>
        <text x="28" y="37" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">A</text>
        <text x="50" y="26" fill="#f8fafc" font-size="13" font-weight="600">UI/UX Redesign Sprint</text>
        <text x="50" y="44" fill="#94a3b8" font-size="11">How should we streamline the...</text>
      </g>
    </g>

    <!-- COLUMN 3: MAIN CHAT STAGE (Dark) -->
    <g id="chat-stage-dark" transform="translate(326, 40)">
      <rect width="954" height="760" fill="#121214"/>
      <rect width="954" height="52" fill="#18181b" stroke="#27272a" stroke-width="1"/>
      <text x="24" y="32" fill="#fafafa" font-size="15" font-weight="700">UI/UX Redesign Sprint</text>

      <!-- Feed Area -->
      <g transform="translate(0, 52)">
        <g transform="translate(480, 28)">
          <rect width="440" height="68" rx="12" fill="#2563eb"/>
          <text x="20" y="26" fill="#ffffff" font-size="13">我们可以把整个客户端的布局和视觉设计系统在</text>
          <text x="20" y="48" fill="#ffffff" font-size="13">FigCraft 中先进行完整的设计打磨吗？</text>
        </g>
        <g transform="translate(34, 116)">
          <circle cx="16" cy="16" r="16" fill="#27272a"/>
          <text x="16" y="20" fill="#60a5fa" font-size="12" font-weight="700" text-anchor="middle">AI</text>
          <rect x="46" y="0" width="620" height="150" rx="12" fill="#1e1e24" stroke="#2e2e38" stroke-width="1"/>
          <text x="68" y="28" fill="#f8fafc" font-size="13" font-weight="700">完全可以，而且强烈推荐设计先行（Design-First）！</text>
          <text x="68" y="52" fill="#94a3b8" font-size="13">当前深色主题色阶遵循规范：--imb-p-window (#1c1c1e)，--imb-surface (#242426)。</text>
        </g>
      </g>

      <!-- Composer Bar Dark -->
      <g transform="translate(34, 630)">
        <rect width="886" height="106" rx="12" fill="#1c1c20" stroke="#32323a" stroke-width="1.2"/>
        <text x="20" y="32" fill="#71717a" font-size="13">Ask anything, press Enter to send, Shift+Enter for newline...</text>
        <g transform="translate(16, 68)">
          <rect width="84" height="26" rx="6" fill="#27272a"/>
          <text x="42" y="17" fill="#a1a1aa" font-size="11" text-anchor="middle">+ Attach</text>
          <rect x="806" y="-4" width="64" height="30" rx="8" fill="#2563eb"/>
          <text x="838" y="15" fill="#ffffff" font-size="12" font-weight="600" text-anchor="middle">Send</text>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- FRAME 3: EMPLOYEE DETAIL & EXECUTIVE ID CARD -->
  <!-- ====================================================================== -->
  <g id="frame-employee" transform="translate(60, 960)">
    <rect width="1280" height="800" rx="14" fill="#0d0e12" filter="url(#shadowDark)" stroke="#26272b" stroke-width="1"/>
    <text x="640" y="26" fill="#888890" font-size="12" font-weight="600" text-anchor="middle">imboss — Employee Detail &amp; Executive ID Badge</text>

    <!-- Left Employees list (270) -->
    <g transform="translate(56, 40)">
      <rect width="270" height="760" fill="#141417" stroke="#202126" stroke-width="1"/>
      <text x="18" y="32" fill="#f4f4f5" font-size="18" font-weight="700">Employees</text>
      
      <!-- Employee item 1 -->
      <g transform="translate(10, 80)">
        <rect width="250" height="64" rx="8" fill="#1f222a" stroke="#333842" stroke-width="1"/>
        <circle cx="28" cy="32" r="14" fill="#e11d48"/>
        <text x="28" y="36" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">CDO</text>
        <text x="50" y="26" fill="#f8fafc" font-size="13" font-weight="600">Executive Assistant</text>
        <text x="50" y="44" fill="#94a3b8" font-size="11">Chief Digital Officer</text>
      </g>

      <!-- Employee item 2 -->
      <g transform="translate(10, 150)">
        <rect width="250" height="64" rx="8" fill="transparent"/>
        <circle cx="28" cy="32" r="14" fill="#0284c7"/>
        <text x="28" y="36" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">ENG</text>
        <text x="50" y="26" fill="#e2e8f0" font-size="13" font-weight="500">Full-Stack Architect</text>
        <text x="50" y="44" fill="#64748b" font-size="11">Code &amp; Systems Specialist</text>
      </g>
    </g>

    <!-- Right Workspace Stage: Executive Card (Width 954) -->
    <g transform="translate(326, 40)">
      <rect width="954" height="760" fill="#101114"/>

      <!-- TOP EXECUTIVE ID BADGE WIDGET -->
      <g id="executive-id-card" transform="translate(48, 36)">
        <!-- Card Backdrop with Titanium gradient -->
        <rect width="858" height="230" rx="16" fill="url(#titaniumGrad)" stroke="#3f4553" stroke-width="1.4" filter="url(#cardShadow)"/>
        
        <!-- Lanyard Slot cutout at top center -->
        <rect x="409" y="10" width="40" height="6" rx="3" fill="#0b0c0f"/>

        <!-- Top Bar inside Card -->
        <g transform="translate(24, 26)">
          <!-- Chip graphic -->
          <rect width="28" height="20" rx="3" fill="url(#chipGrad)" stroke="#d97706" stroke-width="0.8"/>
          <text x="38" y="15" fill="#f59e0b" font-size="11" font-family="monospace" font-weight="700">EXEC-CDO #000</text>
          <rect x="156" y="2" width="68" height="18" rx="4" fill="#2563eb" opacity="0.3"/>
          <text x="190" y="14" fill="#60a5fa" font-size="10" font-weight="600" text-anchor="middle">TITANIUM</text>

          <!-- Card Header Actions -->
          <g transform="translate(680, -4)">
            <rect width="90" height="28" rx="6" fill="#2563eb"/>
            <text x="45" y="18" fill="#ffffff" font-size="11" font-weight="600" text-anchor="middle">🚀 New Chat</text>
            <rect x="98" width="70" height="28" rx="6" fill="#27272a" stroke="#3f3f46" stroke-width="1"/>
            <text x="133" y="18" fill="#e4e4e7" font-size="11" text-anchor="middle">Export</text>
          </g>
        </g>

        <!-- Card Hero Section: Avatar + Name + Role + Tenure -->
        <g transform="translate(32, 76)">
          <circle cx="44" cy="44" r="40" fill="#1e293b" stroke="#3b82f6" stroke-width="2.5"/>
          <text x="44" y="52" fill="#ffffff" font-size="24" font-weight="700" text-anchor="middle">🤖</text>
          
          <text x="104" y="32" fill="#ffffff" font-size="20" font-weight="700" letter-spacing="-0.5px">Executive Assistant (CDO)</text>
          <text x="104" y="54" fill="#94a3b8" font-size="13">Digital Orchestrator &amp; Strategic Operations</text>
          <text x="104" y="74" fill="#64748b" font-size="11">Joined: 2026-10-15 · Tenure: Active Service (25 days)</text>
        </g>

        <!-- Card HUD Metrics Bar -->
        <g transform="translate(24, 180)">
          <rect width="810" height="36" rx="8" fill="#0d0e12" opacity="0.6"/>
          <text x="40" y="23" fill="#94a3b8" font-size="11">Tasks Completed: <tspan fill="#ffffff" font-weight="700">142 sessions</tspan></text>
          <line x1="220" y1="8" x2="220" y2="28" stroke="#26272b" stroke-width="1"/>
          <text x="250" y="23" fill="#94a3b8" font-size="11">Messages Sent: <tspan fill="#ffffff" font-weight="700">1,840 replies</tspan></text>
          <line x1="430" y1="8" x2="430" y2="28" stroke="#26272b" stroke-width="1"/>
          <text x="460" y="23" fill="#94a3b8" font-size="11">Model Routing: <tspan fill="#38bdf8" font-weight="700">gemini-3.8-flash-high</tspan></text>
        </g>
      </g>

      <!-- Bottom Configuration Panels: Skills, MCP, Prompts -->
      <g transform="translate(48, 290)">
        <text x="0" y="20" fill="#f8fafc" font-size="15" font-weight="700">Skills &amp; Capabilities</text>
        <rect x="0" y="32" width="858" height="80" rx="10" fill="#17181c" stroke="#26272b" stroke-width="1"/>
        <text x="20" y="66" fill="#94a3b8" font-size="12">Configured Skills (4):</text>
        <rect x="140" y="48" width="100" height="26" rx="6" fill="#2563eb" opacity="0.2"/>
        <text x="190" y="65" fill="#60a5fa" font-size="11" text-anchor="middle">anysearch</text>
        <rect x="250" y="48" width="100" height="26" rx="6" fill="#2563eb" opacity="0.2"/>
        <text x="300" y="65" fill="#60a5fa" font-size="11" text-anchor="middle">orcanote</text>
        <rect x="360" y="48" width="100" height="26" rx="6" fill="#2563eb" opacity="0.2"/>
        <text x="410" y="65" fill="#60a5fa" font-size="11" text-anchor="middle">officecli</text>
        <rect x="470" y="48" width="100" height="26" rx="6" fill="#2563eb" opacity="0.2"/>
        <text x="520" y="65" fill="#60a5fa" font-size="11" text-anchor="middle">codex-ppt</text>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- FRAME 4: DESIGN TOKENS & ATOMIC SPEC SHEET -->
  <!-- ====================================================================== -->
  <g id="frame-tokens" transform="translate(1440, 960)">
    <rect width="1280" height="800" rx="14" fill="#141417" filter="url(#shadowDark)" stroke="#26272b" stroke-width="1"/>
    <text x="640" y="26" fill="#888890" font-size="12" font-weight="600" text-anchor="middle">imboss — Design Tokens &amp; Atomic System</text>

    <g transform="translate(50, 60)">
      <!-- Section 1: Color Palette -->
      <text x="0" y="20" fill="#ffffff" font-size="16" font-weight="700">1. Semantic Palette Primitives</text>
      
      <!-- Color Chips -->
      <g transform="translate(0, 36)">
        <!-- Accent Primary -->
        <rect width="120" height="60" rx="8" fill="#007aff"/>
        <text x="10" y="80" fill="#ffffff" font-size="11" font-weight="600">Accent Primary</text>
        <text x="10" y="96" fill="#71717a" font-size="10">#007aff / #2563eb</text>

        <!-- Window Light -->
        <g transform="translate(140, 0)">
          <rect width="120" height="60" rx="8" fill="#ededed"/>
          <text x="10" y="80" fill="#ffffff" font-size="11" font-weight="600">Window Light</text>
          <text x="10" y="96" fill="#71717a" font-size="10">#ededed</text>
        </g>

        <!-- Surface Light -->
        <g transform="translate(280, 0)">
          <rect width="120" height="60" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="80" fill="#ffffff" font-size="11" font-weight="600">Surface Light</text>
          <text x="10" y="96" fill="#71717a" font-size="10">#ffffff</text>
        </g>

        <!-- Window Dark -->
        <g transform="translate(420, 0)">
          <rect width="120" height="60" rx="8" fill="#141416" stroke="#27272a" stroke-width="1"/>
          <text x="10" y="80" fill="#ffffff" font-size="11" font-weight="600">Window Dark</text>
          <text x="10" y="96" fill="#71717a" font-size="10">#141416</text>
        </g>

        <!-- Surface Dark -->
        <g transform="translate(560, 0)">
          <rect width="120" height="60" rx="8" fill="#1e1e24" stroke="#2e2e38" stroke-width="1"/>
          <text x="10" y="80" fill="#ffffff" font-size="11" font-weight="600">Surface Dark</text>
          <text x="10" y="96" fill="#71717a" font-size="10">#1e1e24</text>
        </g>
      </g>

      <!-- Section 2: Spacing & Grid System -->
      <g transform="translate(0, 160)">
        <text x="0" y="20" fill="#ffffff" font-size="16" font-weight="700">2. Layout Grids &amp; Key Dimensions</text>
        <g transform="translate(0, 36)">
          <rect width="360" height="120" rx="8" fill="#1c1c20" stroke="#2d2d34" stroke-width="1"/>
          <text x="20" y="30" fill="#38bdf8" font-size="13" font-weight="600">Columns &amp; Panes</text>
          <text x="20" y="55" fill="#e4e4e7" font-size="12">• Left Nav Icon Bar: 56px fixed width</text>
          <text x="20" y="75" fill="#e4e4e7" font-size="12">• Master List Pane: 270px fixed width</text>
          <text x="20" y="95" fill="#e4e4e7" font-size="12">• Stage Header: 52px height</text>
        </g>
        <g transform="translate(390, 0)">
          <rect width="360" height="120" rx="8" fill="#1c1c20" stroke="#2d2d34" stroke-width="1"/>
          <text x="20" y="30" fill="#38bdf8" font-size="13" font-weight="600">Concentric Radii</text>
          <text x="20" y="55" fill="#e4e4e7" font-size="12">• Outer Window: 14px radius</text>
          <text x="20" y="75" fill="#e4e4e7" font-size="12">• Cards &amp; Message Bubbles: 12px / 8px</text>
          <text x="20" y="95" fill="#e4e4e7" font-size="12">• Action Buttons &amp; Chips: 6px / 4px</text>
        </g>
      </g>

      <!-- Section 3: Typography Hierarchy -->
      <g transform="translate(0, 340)">
        <text x="0" y="20" fill="#ffffff" font-size="16" font-weight="700">3. Typography Hierarchy</text>
        <g transform="translate(0, 40)">
          <text x="0" y="20" fill="#ffffff" font-size="20" font-weight="700">Title 1 — 20px SemiBold (-0.015em)</text>
          <text x="0" y="50" fill="#ffffff" font-size="17" font-weight="600">Title 2 / Section Head — 17px SemiBold</text>
          <text x="0" y="80" fill="#f4f4f5" font-size="15" font-weight="600">Headline / Item Title — 15px Medium</text>
          <text x="0" y="110" fill="#e4e4e7" font-size="13" font-weight="400">Body Regular — 13px Regular (line-height: 1.5)</text>
          <text x="0" y="135" fill="#a1a1aa" font-size="11" font-weight="400">Caption / Meta Subtitle — 11px Regular</text>
          <text x="0" y="160" fill="#38bdf8" font-size="12" font-family="monospace">Code / ID Tag — 12px Mono</text>
        </g>
      </g>
    </g>
  </g>
</svg>'''

def main():
    svg_content = create_svg()
    out_dir = os.path.abspath("docs/design")
    os.makedirs(out_dir, exist_ok=True)
    
    svg_path = os.path.join(out_dir, "imboss-baseline.svg")
    figcraft_path = os.path.join(out_dir, "imboss-baseline.figcraft")
    
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Generated SVG: {svg_path}")
    
    # Convert using figcraft-cli
    cmd = ["figcraft-cli", "convert", svg_path, figcraft_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Successfully converted to native FigCraft document: {figcraft_path}")
        # Print info
        info_cmd = ["figcraft-cli", "info", figcraft_path]
        info_res = subprocess.run(info_cmd, capture_output=True, text=True)
        print(info_res.stdout)
    else:
        print(f"Error converting to figcraft: {res.stderr}")

if __name__ == "__main__":
    main()
