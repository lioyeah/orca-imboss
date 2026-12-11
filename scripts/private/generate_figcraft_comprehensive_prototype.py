#!/usr/bin/env python3
"""
Generate a complete, code-faithful interactive prototype and architecture map
for orca-imboss in FigCraft:
- Board 1: Chat Module Complete State (ListPane filters, Header, 740px Stream, Tool Progress, Floating Composer)
- Board 2: Chat Interactive Overlays (@ RefPopup, Attach Menu Popover, Context Menu)
- Board 3: Employees Workspace (Executive ID Badge, HUD Metrics, Career Drawer, Skills & MCP Tokens)
- Board 4: Scheduled Tasks (Cron) & Settings (18-color theme swatch, Model configs)
"""

import os
import subprocess
import re

def create_master_prototype_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2800 2500" width="2800" height="2500" style="background:#f4f5f8; font-family:-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', Roboto, sans-serif;">
  <defs>
    <filter id="winShadow" x="-3%" y="-3%" width="106%" height="106%">
      <feDropShadow dx="0" dy="16" stdDeviation="28" flood-color="#0f172a" flood-opacity="0.08"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.04"/>
    </filter>
    <filter id="floatShadow" x="-6%" y="-12%" width="112%" height="130%">
      <feDropShadow dx="0" dy="10" stdDeviation="22" flood-color="#0f172a" flood-opacity="0.08"/>
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.04"/>
    </filter>
    <filter id="popoverShadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="12" stdDeviation="24" flood-color="#0f172a" flood-opacity="0.12"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <linearGradient id="titaniumLight" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="50%" stop-color="#f1f5f9"/>
      <stop offset="100%" stop-color="#e2e8f0"/>
    </linearGradient>
    <linearGradient id="chipGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
  </defs>

  <!-- MASTER CANVAS HEADER & INTERACTION LEGEND -->
  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#0f172a" font-size="28" font-weight="700" letter-spacing="-0.5px">imboss 真实交互架构与高保真原型总图 (Interactive Master Architecture)</text>
    <text x="0" y="52" fill="#64748b" font-size="14">严格遵循源码真实功能编排 · 涵盖 4 大全功能模块、二级交互浮层与真实业务数据样例 · 纯净亮色桌面级质感</text>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 1: CHAT MODULE COMPLETE REAL STATE (Top-Left: 60, 100) -->
  <!-- ====================================================================== -->
  <g id="board-1-chat" transform="translate(60, 100)">
    <rect width="320" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
    <text x="12" y="19" fill="#1d4ed8" font-size="12" font-weight="600">01 · 会话模块完整运行态 (Chat Active)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

      <!-- Window Titlebar -->
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Chat</text>

      <!-- 1. LEFT NAV RAIL -->
      <g id="b1-nav" transform="translate(0, 32)">
        <rect width="60" height="768" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
        <g transform="translate(18, 16)">
          <circle cx="12" cy="12" r="12" fill="#0f172a"/>
          <circle cx="12" cy="12" r="5" fill="#ffffff"/>
        </g>
        <line x1="14" y1="52" x2="46" y2="52" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Active Chat -->
        <g transform="translate(8, 64)">
          <rect width="44" height="44" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <rect x="-8" y="12" width="3" height="20" rx="1.5" fill="#0f172a"/>
          <path d="M14 14h16c1.1 0 2 .9 2 2v10c0 1.1-.9 2-2 2h-9l-5 4v-4h-2c-1.1 0-2-.9-2-2V16c0-1.1.9-2 2-2z" fill="#0f172a"/>
        </g>
        <!-- Employees -->
        <g transform="translate(8, 116)" opacity="0.45">
          <path d="M22 14a4 4 0 100 8 4 4 0 000-8zm-8 16c0-3.3 3.6-6 8-6s8 2.7 8 6v1H14v-1z" fill="#0f172a"/>
        </g>
        <!-- Cron -->
        <g transform="translate(8, 168)" opacity="0.45">
          <circle cx="22" cy="22" r="9" fill="none" stroke="#0f172a" stroke-width="1.8"/>
          <path d="M22 17v5l3.5 2" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        </g>
        <!-- Settings -->
        <g transform="translate(8, 706)" opacity="0.45">
          <circle cx="22" cy="22" r="5" fill="none" stroke="#0f172a" stroke-width="1.8"/>
          <path d="M22 13v2m0 14v2m-9-9h2m14 0h2m-2.5-6.5l-1.4 1.4m-9.7 9.7l-1.4 1.4" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        </g>
      </g>

      <!-- 2. MIDDLE LIST PANE (Chats) -->
      <g id="b1-listpane" transform="translate(60, 32)">
        <rect width="260" height="768" fill="#fcfcfd" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Header: Real EmployeeChatPicker + New Chat -->
        <g transform="translate(16, 16)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700">会话</text>
          <g transform="translate(164, 0)">
            <rect width="26" height="26" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="13" y="17" fill="#475569" font-size="11" text-anchor="middle">@</text>
            <g transform="translate(32, 0)">
              <rect width="26" height="26" rx="6" fill="#0f172a"/>
              <path d="M13 7v12M7 13h12" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
            </g>
          </g>
        </g>

        <!-- FilterBar with keyword + tags -->
        <g transform="translate(14, 52)">
          <rect width="232" height="30" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="19" fill="#94a3b8" font-size="12">搜索对话或标签...</text>
          <rect x="194" y="6" width="28" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="0.8"/>
          <text x="208" y="18" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">⌘K</text>
        </g>

        <!-- Row 1: Selected (With Pin & Tag) -->
        <g transform="translate(10, 92)">
          <rect width="240" height="68" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatShadow)"/>
          <circle cx="24" cy="34" r="14" fill="#f1f5f9"/>
          <text x="24" y="38" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">UI</text>
          
          <text x="46" y="24" fill="#0f172a" font-size="13" font-weight="600">UI/UX 全案重构探讨</text>
          <text x="228" y="23" fill="#94a3b8" font-size="10" text-anchor="end">15:10</text>
          <text x="46" y="42" fill="#64748b" font-size="11">代码库真实功能完整还原...</text>
          
          <!-- Pin Icon + Tag Chip -->
          <text x="46" y="58" fill="#94a3b8" font-size="10">📌</text>
          <rect x="62" y="48" width="52" height="14" rx="3" fill="#f1f5f9"/>
          <text x="88" y="58" fill="#475569" font-size="9" font-weight="500" text-anchor="middle">#design</text>
        </g>

        <!-- Row 2: Inactive (With Mute) -->
        <g transform="translate(10, 168)" opacity="0.75">
          <circle cx="24" cy="33" r="14" fill="#f1f5f9"/>
          <text x="24" y="37" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">DB</text>
          <text x="46" y="24" fill="#334155" font-size="13" font-weight="500">上游分支同步验证</text>
          <text x="228" y="23" fill="#94a3b8" font-size="10" text-anchor="end">昨天</text>
          <text x="46" y="42" fill="#94a3b8" font-size="11">测试套件 20/20 全部通过...</text>
          <text x="46" y="58" fill="#94a3b8" font-size="10">🔕</text>
        </g>

        <!-- Row 3: Direct Chat with Employee -->
        <g transform="translate(10, 238)" opacity="0.75">
          <circle cx="24" cy="33" r="14" fill="#eff6ff"/>
          <text x="24" y="37" fill="#2563eb" font-size="11" font-weight="600" text-anchor="middle">TL</text>
          <text x="46" y="24" fill="#334155" font-size="13" font-weight="500">全栈架构顾问</text>
          <text x="228" y="23" fill="#94a3b8" font-size="10" text-anchor="end">11-08</text>
          <text x="46" y="42" fill="#94a3b8" font-size="11">远程后端与 Binder RPC 校验...</text>
        </g>
      </g>

      <!-- 3. MAIN CHAT STAGE -->
      <g id="b1-stage" transform="translate(320, 32)">
        <rect width="960" height="768" fill="#fafafa"/>

        <!-- Header -->
        <g id="b1-header" transform="translate(0, 0)">
          <rect width="960" height="56" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <circle cx="36" cy="28" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="36" y="32" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

          <!-- Eyebrow Tag Situtated ABOVE Title -->
          <g transform="translate(62, 14)">
            <text x="0" y="7" fill="#64748b" font-size="10" font-weight="600" letter-spacing="0.6px">TAGS · #DESIGN #SYSTEM-CORE</text>
            <text x="0" y="26" fill="#0f172a" font-size="15" font-weight="700">UI/UX 全案重构探讨</text>
          </g>

          <!-- Right Real Actions -->
          <g transform="translate(810, 14)">
            <!-- MyMessageJump -->
            <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <path d="M14 9l-4 5h8l-4-5z" fill="#64748b"/>
            <!-- ⌘F Thread Find -->
            <g transform="translate(36, 0)">
              <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
              <circle cx="12" cy="12" r="4.5" fill="none" stroke="#64748b" stroke-width="1.5"/>
              <line x1="15.5" y1="15.5" x2="19" y2="19" stroke="#64748b" stroke-width="1.5" stroke-linecap="round"/>
            </g>
            <!-- Halt Button -->
            <g transform="translate(72, 0)">
              <rect width="28" height="28" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1"/>
              <rect x="10" y="10" width="8" height="8" rx="1.5" fill="#e11d48"/>
            </g>
          </g>
        </g>

        <!-- Message Stream (740px centered column) -->
        <g id="b1-stream" transform="translate(110, 76)">
          <text x="370" y="10" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">今天 15:10</text>

          <!-- User Message -->
          <g transform="translate(260, 32)">
            <path d="M 12 0 L 468 0 Q 480 0 480 12 L 480 56 Q 480 68 468 68 L 12 68 Q 0 68 0 56 L 0 12 Q 0 0 12 0 Z" fill="#2563eb"/>
            <text x="20" y="28" fill="#ffffff" font-size="13.5">请遍历代码库的所有面板，绘制完整的真实交互原型。</text>
            <text x="20" y="50" fill="#ffffff" font-size="13.5">确保所有功能严格源自真实代码，注入丰富样例数据。</text>
          </g>

          <!-- Real Feature: ProgressGroup Tool Execution State -->
          <g transform="translate(44, 118)">
            <rect width="696" height="36" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <circle cx="20" cy="18" r="4" fill="#10b981"/>
            <text x="32" y="22" fill="#475569" font-size="11" font-family="monospace">Tool: git diff --stat (upstream/main...HEAD) · 140ms · Success</text>
          </g>

          <!-- Assistant Response -->
          <g transform="translate(0, 168)">
            <circle cx="16" cy="16" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="16" y="20" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

            <g transform="translate(44, 0)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">Assistant</text>
              <text x="74" y="14" fill="#94a3b8" font-size="11">gemini-3.8-flash · 刚刚</text>
              <text x="0" y="40" fill="#1e293b" font-size="13.5">已为您建立完整的真实原型架构。右侧展示了呼出 `@` 员工与 `📎` 附件时的交互状态。</text>

              <!-- Markdown Code Callout -->
              <g transform="translate(0, 58)">
                <rect width="696" height="66" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="0" y1="0" x2="3" y2="66" stroke="#0f172a" stroke-width="3"/>
                <text x="18" y="26" fill="#0f172a" font-size="12" font-weight="600">架构全景索引：</text>
                <text x="18" y="46" fill="#64748b" font-size="12">1. 会话流核心态 2. 交互浮层态 3. 数字员工工作台 4. 定时调度与全局设置</text>
              </g>
            </g>
          </g>
        </g>

        <!-- Floating Composer with Attachment Chip -->
        <g id="b1-composer" transform="translate(110, 610)" filter="url(#floatShadow)">
          <rect width="740" height="96" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <!-- In-composer attachment chip -->
          <g transform="translate(18, 12)">
            <rect width="180" height="22" rx="4" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="8" y="15" fill="#64748b" font-size="10">📎 package.json (2.4KB)</text>
            <text x="168" y="15" fill="#94a3b8" font-size="10">✕</text>
          </g>

          <g transform="translate(18, 42)">
            <text x="0" y="14" fill="#94a3b8" font-size="13">键入 @ 呼叫员工，# 引用任务，Enter 发送...</text>
          </g>

          <!-- Micro Tools -->
          <g transform="translate(16, 62)">
            <rect width="68" height="24" rx="5" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <text x="12" y="16" fill="#64748b" font-size="11">📎 附件</text>

            <g transform="translate(76, 0)">
              <rect width="72" height="24" rx="5" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
              <text x="10" y="16" fill="#64748b" font-size="11">@ 员工</text>
            </g>

            <g transform="translate(156, 0)">
              <rect width="72" height="24" rx="5" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
              <text x="10" y="16" fill="#64748b" font-size="11"># 任务</text>
            </g>

            <g transform="translate(236, 4)">
              <circle cx="6" cy="8" r="3" fill="#10b981"/>
              <text x="14" y="11" fill="#94a3b8" font-size="10">gemini-3.8-flash</text>
            </g>

            <g transform="translate(672, -4)">
              <circle cx="14" cy="14" r="14" fill="#0f172a"/>
              <path d="M10 14l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 2: CHAT INTERACTIVE OVERLAYS (@ POPUP & ATTACH MENU) (Top-Right: 1420, 100) -->
  <!-- ====================================================================== -->
  <g id="board-2-overlays" transform="translate(1420, 100)">
    <rect width="320" height="28" rx="6" fill="#fef3c7" stroke="#fde68a" stroke-width="1"/>
    <text x="12" y="19" fill="#92400e" font-size="12" font-weight="600">02 · 交互浮层态 (@ 员工唤起与附件菜单)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#fafafa" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Active Overlays</text>

      <!-- Subdued stage backdrop -->
      <rect x="0" y="32" width="1280" height="768" fill="#f8fafc" opacity="0.6"/>

      <!-- INTERACTION 1: REF POPUP (@ MENTION CANDIDATE LIST) -->
      <!-- Positioned floating above composer -->
      <g id="overlay-ref-popup" transform="translate(420, 340)" filter="url(#popoverShadow)">
        <rect width="320" height="220" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(14, 16)">
          <text x="0" y="12" fill="#64748b" font-size="11" font-weight="600">选择要呼叫的数字员工 (@)</text>
        </g>

        <!-- Candidate 1 (Selected) -->
        <g transform="translate(8, 36)">
          <rect width="304" height="52" rx="6" fill="#eff6ff"/>
          <circle cx="24" cy="26" r="14" fill="#2563eb"/>
          <text x="24" y="30" fill="#ffffff" font-size="10" font-weight="700" text-anchor="middle">CDO</text>
          <text x="46" y="22" fill="#0f172a" font-size="12" font-weight="600">Executive Assistant</text>
          <text x="46" y="38" fill="#2563eb" font-size="10">首席执行助理 · 默认主助理 (ID 0)</text>
        </g>

        <!-- Candidate 2 -->
        <g transform="translate(8, 92)">
          <circle cx="24" cy="26" r="14" fill="#f1f5f9"/>
          <text x="24" y="30" fill="#475569" font-size="10" font-weight="600" text-anchor="middle">TL</text>
          <text x="46" y="22" fill="#334155" font-size="12" font-weight="500">全栈架构顾问</text>
          <text x="46" y="38" fill="#64748b" font-size="10">系统架构 · 代码编写与审查</text>
        </g>

        <!-- Candidate 3 -->
        <g transform="translate(8, 148)">
          <circle cx="24" cy="26" r="14" fill="#f1f5f9"/>
          <text x="24" y="30" fill="#475569" font-size="10" font-weight="600" text-anchor="middle">DS</text>
          <text x="46" y="22" fill="#334155" font-size="12" font-weight="500">数据分析专家</text>
          <text x="46" y="38" fill="#64748b" font-size="10">Excel / 数据报表与多维分析</text>
        </g>
      </g>

      <!-- INTERACTION 2: ATTACH MENU POPOVER (AttachMenuButton) -->
      <g id="overlay-attach-menu" transform="translate(780, 410)" filter="url(#popoverShadow)">
        <rect width="260" height="180" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(14, 16)">
          <text x="0" y="12" fill="#64748b" font-size="11" font-weight="600">添加附件与工程关联</text>
        </g>

        <!-- Row 1: File -->
        <g transform="translate(8, 36)">
          <rect width="244" height="30" rx="5" fill="#f8fafc"/>
          <text x="14" y="20" fill="#0f172a" font-size="12">📄 本地文件 (File)...</text>
        </g>
        <!-- Row 2: Folder -->
        <g transform="translate(8, 70)">
          <rect width="244" height="30" rx="5" fill="transparent"/>
          <text x="14" y="20" fill="#334155" font-size="12">📁 本地目录 (Folder)...</text>
        </g>
        <!-- Row 3: Conversation Reference -->
        <g transform="translate(8, 104)">
          <rect width="244" height="30" rx="5" fill="transparent"/>
          <text x="14" y="20" fill="#334155" font-size="12">💬 关联已有会话 (Chat Ref)...</text>
        </g>
        <!-- Row 4: Common Project (Auto Tagging) -->
        <g transform="translate(8, 138)">
          <rect width="244" height="30" rx="5" fill="transparent"/>
          <text x="14" y="20" fill="#334155" font-size="12">📦 常用项目: orca-imboss</text>
        </g>
      </g>

      <!-- Focused Floating Composer at bottom showing typed '@' trigger -->
      <g transform="translate(270, 610)" filter="url(#floatShadow)">
        <rect width="740" height="96" rx="16" fill="#ffffff" stroke="#3b82f6" stroke-width="1.6"/>
        <text x="20" y="38" fill="#0f172a" font-size="14">请协助分析这个模块，并请 <tspan fill="#2563eb" font-weight="600">@</tspan><tspan fill="#3b82f6">|</tspan></text>
        <g transform="translate(16, 62)">
          <rect width="68" height="24" rx="5" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
          <text x="12" y="16" fill="#1d4ed8" font-size="11">📎 附件</text>
          <rect x="76" width="72" height="24" rx="5" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
          <text x="86" y="16" fill="#1d4ed8" font-size="11">@ 员工</text>
          <g transform="translate(672, -4)">
            <circle cx="14" cy="14" r="14" fill="#0f172a"/>
            <path d="M10 14l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 3: EMPLOYEES WORKSPACE WITH RICH SAMPLE DATA (Bottom-Left: 60, 1020) -->
  <!-- ====================================================================== -->
  <g id="board-3-employees" transform="translate(60, 1020)">
    <rect width="360" height="28" rx="6" fill="#ecfdf5" stroke="#a7f3d0" stroke-width="1"/>
    <text x="12" y="19" fill="#047857" font-size="12" font-weight="600">03 · 数字员工工作台全景 (Employees Workspace)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Employees</text>

      <!-- Nav Rail (Employees Selected) -->
      <g transform="translate(0, 32)">
        <rect width="60" height="768" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
        <g transform="translate(18, 16)">
          <circle cx="12" cy="12" r="12" fill="#0f172a"/>
          <circle cx="12" cy="12" r="5" fill="#ffffff"/>
        </g>
        <line x1="14" y1="52" x2="46" y2="52" stroke="#e2e8f0" stroke-width="1"/>
        <g transform="translate(8, 64)" opacity="0.45">
          <path d="M14 14h16c1.1 0 2 .9 2 2v10c0 1.1-.9 2-2 2h-9l-5 4v-4h-2c-1.1 0-2-.9-2-2V16c0-1.1.9-2 2-2z" fill="#0f172a"/>
        </g>
        <!-- Active Employees -->
        <g transform="translate(8, 116)">
          <rect width="44" height="44" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <rect x="-8" y="12" width="3" height="20" rx="1.5" fill="#0f172a"/>
          <path d="M22 14a4 4 0 100 8 4 4 0 000-8zm-8 16c0-3.3 3.6-6 8-6s8 2.7 8 6v1H14v-1z" fill="#0f172a"/>
        </g>
      </g>

      <!-- Employee ListPane -->
      <g transform="translate(60, 32)">
        <rect width="260" height="768" fill="#fcfcfd" stroke="#e2e8f0" stroke-width="1"/>
        <g transform="translate(16, 16)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700">员工</text>
          <!-- Hire Button (+) -->
          <g transform="translate(196, 0)">
            <rect width="26" height="26" rx="6" fill="#0f172a"/>
            <path d="M13 7v12M7 13h12" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
          </g>
        </g>
        <g transform="translate(14, 52)">
          <rect width="232" height="30" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="19" fill="#94a3b8" font-size="12">搜索员工名字或职责...</text>
        </g>

        <!-- Employee 1: Selected Assistant -->
        <g transform="translate(10, 92)">
          <rect width="240" height="68" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatShadow)"/>
          <circle cx="24" cy="34" r="14" fill="#eff6ff"/>
          <text x="24" y="38" fill="#2563eb" font-size="10" font-weight="700" text-anchor="middle">CDO</text>
          <text x="46" y="24" fill="#0f172a" font-size="13" font-weight="600">Executive Assistant</text>
          <text x="46" y="42" fill="#64748b" font-size="11">首席执行助理 · 钛金级</text>
          <text x="46" y="58" fill="#10b981" font-size="10">● 在职活跃中</text>
        </g>

        <!-- Employee 2: Tech Lead -->
        <g transform="translate(10, 168)" opacity="0.75">
          <circle cx="24" cy="34" r="14" fill="#f1f5f9"/>
          <text x="24" y="38" fill="#475569" font-size="10" font-weight="600" text-anchor="middle">TL</text>
          <text x="46" y="24" fill="#334155" font-size="13" font-weight="500">全栈架构顾问</text>
          <text x="46" y="42" fill="#94a3b8" font-size="11">系统工程与代码重构</text>
        </g>
      </g>

      <!-- Employee Detail Stage -->
      <g transform="translate(320, 32)">
        <rect width="960" height="768" fill="#fafafa"/>

        <!-- EXECUTIVE ID BADGE (Refined Light Titanium Edition) -->
        <g id="badge-card-light" transform="translate(48, 28)" filter="url(#floatShadow)">
          <rect width="864" height="210" rx="16" fill="url(#titaniumLight)" stroke="#cbd5e1" stroke-width="1.2"/>
          <rect x="412" y="8" width="40" height="5" rx="2.5" fill="#cbd5e1"/>

          <!-- Top Chip & Code -->
          <g transform="translate(24, 22)">
            <rect width="28" height="20" rx="3" fill="url(#chipGold)" stroke="#d97706" stroke-width="0.8"/>
            <text x="38" y="15" fill="#b45309" font-size="11" font-family="monospace" font-weight="700">EXEC-CDO #000</text>
            <rect x="156" y="2" width="76" height="18" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
            <text x="194" y="14" fill="#475569" font-size="10" font-weight="600" text-anchor="middle">TITANIUM</text>

            <!-- Real Action Buttons: Start Chat / Export / Retire -->
            <g transform="translate(560, -4)">
              <rect width="96" height="28" rx="6" fill="#0f172a"/>
              <text x="48" y="18" fill="#ffffff" font-size="11" font-weight="600" text-anchor="middle">🚀 发起新会话</text>

              <g transform="translate(104, 0)">
                <rect width="72" height="28" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
                <text x="36" y="18" fill="#334155" font-size="11" text-anchor="middle">导出档案</text>
              </g>

              <g transform="translate(184, 0)">
                <rect width="56" height="28" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1"/>
                <text x="28" y="18" fill="#e11d48" font-size="11" text-anchor="middle">解雇</text>
              </g>
            </g>
          </g>

          <!-- Hero: Avatar + Name + Role -->
          <g transform="translate(28, 66)">
            <circle cx="36" cy="36" r="34" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
            <text x="36" y="44" fill="#0f172a" font-size="24" text-anchor="middle">🤖</text>
            <text x="86" y="28" fill="#0f172a" font-size="20" font-weight="700">Executive Assistant (CDO)</text>
            <text x="86" y="48" fill="#64748b" font-size="13">全局任务编排、数字员工指挥与自动化执行</text>
            <text x="86" y="66" fill="#94a3b8" font-size="11">入职时间：2026-10-15 · 默认工作目录：/workshop/Github repos/ai-assistant-dev</text>
          </g>

          <!-- Real HUD Performance Bar -->
          <g transform="translate(24, 156)">
            <rect width="816" height="36" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <text x="32" y="23" fill="#64748b" font-size="11">累计完成会话: <tspan fill="#0f172a" font-weight="700">142 个</tspan></text>
            <line x1="210" y1="8" x2="210" y2="28" stroke="#e2e8f0" stroke-width="1"/>
            <text x="240" y="23" fill="#64748b" font-size="11">生成回复消息: <tspan fill="#0f172a" font-weight="700">1,840 条</tspan></text>
            <line x1="420" y1="8" x2="420" y2="28" stroke="#e2e8f0" stroke-width="1"/>
            <text x="450" y="23" fill="#64748b" font-size="11">活跃效率指标: <tspan fill="#10b981" font-weight="700">98.4% 卓越</tspan></text>
          </g>
        </g>

        <!-- Bottom Capabilities & Skills Drawer -->
        <g transform="translate(48, 260)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700">已授权技能与 MCP 扩展</text>
          <g transform="translate(0, 32)">
            <rect width="864" height="76" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <g transform="translate(18, 24)">
              <rect width="90" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
              <text x="45" y="18" fill="#1d4ed8" font-size="11" font-weight="600" text-anchor="middle">anysearch</text>
              <g transform="translate(98, 0)">
                <rect width="90" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
                <text x="45" y="18" fill="#1d4ed8" font-size="11" font-weight="600" text-anchor="middle">orcanote</text>
              </g>
              <g transform="translate(196, 0)">
                <rect width="90" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
                <text x="45" y="18" fill="#1d4ed8" font-size="11" font-weight="600" text-anchor="middle">officecli</text>
              </g>
              <g transform="translate(294, 0)">
                <rect width="90" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
                <text x="45" y="18" fill="#1d4ed8" font-size="11" font-weight="600" text-anchor="middle">codex-ppt</text>
              </g>
            </g>
          </g>

          <!-- Career History Drawer Preview -->
          <text x="0" y="146" fill="#0f172a" font-size="15" font-weight="700">最近履历与调度任务 (Career Runs)</text>
          <g transform="translate(0, 160)">
            <rect width="864" height="180" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <g transform="translate(18, 20)">
              <text x="0" y="14" fill="#0f172a" font-size="12" font-weight="600">任务 #447: 真实客户端全量界面截图与提取</text>
              <text x="0" y="32" fill="#64748b" font-size="11">执行耗时: 12.4s · 消耗 Tokens: 3,420 · 状态: 完成</text>
              <line x1="0" y1="46" x2="828" y2="46" stroke="#f1f5f9" stroke-width="1"/>

              <text x="0" y="70" fill="#0f172a" font-size="12" font-weight="600">任务 #435: 上游 v1.20.0 冲突自动分析与回归验证</text>
              <text x="0" y="88" fill="#64748b" font-size="11">执行耗时: 45.1s · 消除 5 处冲突 · 测试通过率: 100%</text>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 4: SCHEDULED TASKS & SETTINGS MATRIX (Bottom-Right: 1420, 1020) -->
  <!-- ====================================================================== -->
  <g id="board-4-cron-settings" transform="translate(1420, 1020)">
    <rect width="360" height="28" rx="6" fill="#f5f3ff" stroke="#ddd6fe" stroke-width="1"/>
    <text x="12" y="19" fill="#6d28d9" font-size="12" font-weight="600">04 · 定时自动化调度与系统设置 (Cron &amp; Settings)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Cron &amp; Settings</text>

      <!-- Section Left: Scheduled Tasks (Width 600) -->
      <g transform="translate(40, 48)">
        <text x="0" y="18" fill="#0f172a" font-size="16" font-weight="700">定时任务自动化 (Cron Tasks)</text>
        
        <!-- Task Card 1 (Active) -->
        <g transform="translate(0, 36)" filter="url(#floatShadow)">
          <rect width="560" height="120" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
          <g transform="translate(20, 20)">
            <text x="0" y="14" fill="#0f172a" font-size="14" font-weight="600">每日工程健康巡检 (Daily Health Audit)</text>
            <!-- Cronstrue readable expression -->
            <rect x="0" y="26" width="160" height="20" rx="4" fill="#f1f5f9"/>
            <text x="8" y="40" fill="#475569" font-size="10" font-family="monospace">0 9 * * 1-5 (工作日 09:00)</text>
            <text x="0" y="66" fill="#64748b" font-size="11">绑定执行人: 全栈架构顾问 · 下次运行: 明天 09:00:00</text>
            
            <!-- Switch & Run now -->
            <g transform="translate(440, 4)">
              <rect width="36" height="20" rx="10" fill="#10b981"/>
              <circle cx="26" cy="10" r="8" fill="#ffffff"/>
            </g>
          </g>
        </g>
      </g>

      <!-- Section Right: Theme & Model Settings (Width 600) -->
      <g transform="translate(660, 48)">
        <text x="0" y="18" fill="#0f172a" font-size="16" font-weight="700">系统外观与模型配置 (Settings)</text>

        <g transform="translate(0, 36)">
          <rect width="580" height="260" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <g transform="translate(20, 20)">
            <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">1. 主题与着色 (Theme Presets - 18 色真实源码色板)</text>
            
            <!-- Mode Toggle: Light / Dark / System -->
            <g transform="translate(0, 26)">
              <rect width="72" height="26" rx="6" fill="#0f172a"/>
              <text x="36" y="17" fill="#ffffff" font-size="11" font-weight="600" text-anchor="middle">浅色 (Light)</text>
              <rect x="80" width="72" height="26" rx="6" fill="#f1f5f9"/>
              <text x="116" y="17" fill="#64748b" font-size="11" text-anchor="middle">深色 (Dark)</text>
              <rect x="160" width="72" height="26" rx="6" fill="#f1f5f9"/>
              <text x="196" y="17" fill="#64748b" font-size="11" text-anchor="middle">跟随系统</text>
            </g>

            <!-- 18 Swatches Grid -->
            <g transform="translate(0, 68)">
              <!-- Row 1 -->
              <circle cx="10" cy="10" r="8" fill="#31895F"/>
              <circle cx="34" cy="10" r="8" fill="#3370FF"/>
              <circle cx="58" cy="10" r="8" fill="#F58220"/>
              <circle cx="82" cy="10" r="8" fill="#FA5151"/>
              <circle cx="106" cy="10" r="8" fill="#8B5CF6"/>
              <circle cx="130" cy="10" r="8" fill="#0EA5E9"/>
              <!-- Row 2 -->
              <circle cx="10" cy="34" r="8" fill="#64748B"/>
              <circle cx="34" cy="34" r="8" fill="#2563EB"/>
              <circle cx="58" cy="34" r="8" fill="#FF6B6B"/>
              <circle cx="82" cy="34" r="8" fill="#4F46E5"/>
              <circle cx="106" cy="34" r="8" fill="#D9A200"/>
              <circle cx="130" cy="34" r="8" fill="#14B8A6"/>
            </g>

            <line x1="0" y1="126" x2="540" y2="126" stroke="#f1f5f9" stroke-width="1"/>

            <!-- Model Settings -->
            <g transform="translate(0, 142)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">2. 模型路由与 API 接入</text>
              <text x="0" y="34" fill="#64748b" font-size="11">默认提供商: Google DeepMind · 当前模型: gemini-3.8-flash-high</text>
              <rect x="0" y="46" width="300" height="28" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
              <text x="12" y="64" fill="#94a3b8" font-size="11">•••••••••••••••••••••••• (API Key 配置有效)</text>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>
</svg>'''

def main():
    svg_content = create_master_prototype_svg()
    # Strip any dangerous XML comments
    svg_content = re.sub(r'<!--\s*-+.*?-+\s*-->', '', svg_content)
    
    out_dir = "docs/design"
    svg_path = os.path.join(out_dir, "imboss-workspace.svg")
    figcraft_path = os.path.join(out_dir, "imboss-workspace.figcraft")
    preview_path = os.path.join(out_dir, "imboss-workspace-preview.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Generated SVG: {svg_path}")

    # Convert to native FigCraft document
    cmd = ["figcraft-cli", "convert", svg_path, figcraft_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Converted Master Prototype to FigCraft: {figcraft_path}")
        info = subprocess.run(["figcraft-cli", "info", figcraft_path], capture_output=True, text=True)
        print(info.stdout)
    else:
        print(f"Error converting to FigCraft: {res.stderr}")

    # Render high-res master preview
    render_cmd = ["figcraft-cli", "render", "--out", preview_path, figcraft_path]
    render_res = subprocess.run(render_cmd, capture_output=True, text=True)
    if render_res.returncode == 0:
        print(f"Rendered Master Preview: {preview_path}")

if __name__ == "__main__":
    main()
