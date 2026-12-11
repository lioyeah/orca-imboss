#!/usr/bin/env python3
"""
Generate the updated Master Prototype for imboss-workspace.figcraft based on user's exact requirements:
1. Composer:
   - Remove model display badge (redundant with employee profile)
   - Unify all triggers (@, #, 📎) into a single "+" action button
   - Show hover expanded pill menu: [ + | 📎 附件 | @ 员工 | # 任务 ]
   - Inserted items rendered as elegant, interactive entity pills directly inside text / composer
2. Conversation List (ListPane):
   - WeChat-style multi-avatar composite box (rounded rect containing avatars with breathing active glow for working status)
   - Grouping: "进行中 (Active/Running)" dynamic sticky section pinned at top (Things 3 style state-machine grouping) followed by "历史会话"
   - Row layout: Avatar composite -> Title + Time on top, Description/preview + Status (Pin/Mute) below time, Tags at bottom
   - New Chat '+' button stretches on hover: [ + 新对话 | @ 呼叫员工 ]
3. Chat Header Actions:
   - Clarified purpose of the 3 buttons:
     1) MyMessageJump (jump through user's own sent messages)
     2) Thread Find (⌘F in-chat search)
     3) Halt (emergency stop/interrupt streaming run)
   - Redesigned into a much cleaner, discreet unified action cluster (or contextual display only when relevant)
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
    <!-- Breathing glow for active working employee avatar -->
    <filter id="breathingGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="#10b981" flood-opacity="0.8"/>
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

  <!-- MASTER CANVAS HEADER -->
  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#0f172a" font-size="28" font-weight="700" letter-spacing="-0.5px">imboss 深度交互重构 · 高保真原型全景图 (Interactive Prototype V3)</text>
    <text x="0" y="52" fill="#64748b" font-size="14">对齐 7 项最新反馈 · Things 3 状态机分组 · 微信多员工九宫格头像+呼吸态 · 悬浮一体化“+”菜单与实体高亮 · 顶部操作条极简收敛</text>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 1: CHAT COMPLETE PROTOTYPE (Top-Left: 60, 100) -->
  <!-- ====================================================================== -->
  <g id="board-1-chat" transform="translate(60, 100)">
    <rect width="360" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
    <text x="12" y="19" fill="#1d4ed8" font-size="12" font-weight="600">01 · 会话主界面全新升级态 (Chat Active Refined)</text>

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
          <path d="M22 13v2m0 14v2m-9-9h2m14 0h2m-2.5-6.5l-1.4 1.4m-9.7 9.7l-1.4 1.4m0-12.5l1.4 1.4m9.7 9.7l1.4 1.4" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        </g>
      </g>

      <!-- 2. MIDDLE LIST PANE (REFINED TO MATCH FEEDBACK 3, 4, 5, 6) -->
      <g id="b1-listpane" transform="translate(60, 32)">
        <rect width="270" height="768" fill="#fcfcfd" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Header: Title + FEEDBACK 4: Hover-Stretching New Chat Button -->
        <g transform="translate(16, 16)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700">会话</text>
          
          <!-- Stretched New Chat Capsule Button [ + 新对话 | @ 员工 ] -->
          <g transform="translate(112, 0)">
            <rect width="128" height="26" rx="13" fill="#0f172a"/>
            <!-- + icon -->
            <path d="M12 8v10M7 13h10" stroke="#ffffff" stroke-width="1.5" stroke-linecap="round"/>
            <text x="24" y="17" fill="#ffffff" font-size="11" font-weight="500">新对话</text>
            <line x1="68" y1="6" x2="68" y2="20" stroke="#334155" stroke-width="1"/>
            <text x="76" y="17" fill="#94a3b8" font-size="11">@ 员工</text>
          </g>
        </g>

        <!-- Search with ⌘K -->
        <g transform="translate(14, 52)">
          <rect width="242" height="28" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="18" fill="#94a3b8" font-size="11.5">搜索会话、标签或员工...</text>
          <rect x="204" y="5" width="28" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="0.8"/>
          <text x="218" y="17" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">⌘K</text>
        </g>

        <!-- ================================================================ -->
        <!-- FEEDBACK 5: THINGS-3 STYLE DYNAMIC STATUS-MACHINE GROUPING -->
        <!-- SECTION 1: 进行中 (RUNNING / ACTIVE - PINNED AT TOP) -->
        <!-- ================================================================ -->
        <g transform="translate(14, 90)">
          <!-- Section Sticky Header -->
          <g transform="translate(0, 0)">
            <circle cx="4" cy="7" r="3" fill="#10b981"/>
            <text x="12" y="10" fill="#0f172a" font-size="11" font-weight="700" letter-spacing="0.5px">进行中 (ACTIVE · 1)</text>
          </g>

          <!-- Row 1 (Selected & Running): FEEDBACK 3 & 6 - WeChat Multi-Avatar + Breathing Glow -->
          <g transform="translate(0, 18)">
            <rect width="242" height="76" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatShadow)"/>

            <!-- WECHAT STYLE COMPOSITE MULTI-AVATAR (40x40 rounded rect) -->
            <g transform="translate(10, 14)">
              <!-- Outer container -->
              <rect width="38" height="38" rx="8" fill="#e2e8f0"/>
              <!-- Mini Avatar 1: Assistant (Top Left) -->
              <rect x="2" y="2" width="16" height="16" rx="4" fill="#0f172a"/>
              <text x="10" y="13" fill="#ffffff" font-size="8" text-anchor="middle">🤖</text>
              
              <!-- Mini Avatar 2: Tech Lead (Top Right) - ACTIVE WORKING (BREATHING GLOW) -->
              <g filter="url(#breathingGlow)">
                <rect x="20" y="2" width="16" height="16" rx="4" fill="#10b981"/>
                <text x="28" y="13" fill="#ffffff" font-size="7" font-weight="700" text-anchor="middle">TL</text>
              </g>

              <!-- Mini Avatar 3: Data Specialist (Bottom Left) -->
              <rect x="2" y="20" width="16" height="16" rx="4" fill="#3b82f6"/>
              <text x="10" y="31" fill="#ffffff" font-size="7" font-weight="700" text-anchor="middle">DS</text>

              <!-- Mini Slot 4: Background or +1 -->
              <rect x="20" y="20" width="16" height="16" rx="4" fill="#cbd5e1"/>
              <text x="28" y="31" fill="#475569" font-size="7" font-weight="700" text-anchor="middle">+1</text>
            </g>

            <!-- Title & Time -->
            <text x="56" y="22" fill="#0f172a" font-size="12.5" font-weight="700">UI/UX 深度重构探讨</text>
            <text x="232" y="21" fill="#10b981" font-size="10" font-weight="600" text-anchor="end">进行中</text>

            <!-- Preview + Pin/Mute Status BELOW time (Feedback 3) -->
            <text x="56" y="38" fill="#64748b" font-size="11">全栈架构顾问正在执行分析...</text>
            <!-- Pin placed below time -->
            <text x="228" y="38" fill="#94a3b8" font-size="10" text-anchor="end">📌</text>

            <!-- Tags placed BELOW conversation description (Feedback 3) -->
            <g transform="translate(56, 48)">
              <rect width="52" height="16" rx="3" fill="#f1f5f9"/>
              <text x="26" y="11" fill="#475569" font-size="9" font-weight="500" text-anchor="middle">#design</text>
              <g transform="translate(58, 0)">
                <rect width="64" height="16" rx="3" fill="#eff6ff"/>
                <text x="32" y="11" fill="#2563eb" font-size="9" font-weight="500" text-anchor="middle">#upstream</text>
              </g>
            </g>
          </g>
        </g>

        <!-- ================================================================ -->
        <!-- SECTION 2: 历史会话 (RECENT / HISTORY) -->
        <!-- ================================================================ -->
        <g transform="translate(14, 204)">
          <text x="0" y="10" fill="#94a3b8" font-size="11" font-weight="600" letter-spacing="0.5px">历史会话 (RECENT)</text>

          <!-- History Item 1 -->
          <g transform="translate(0, 18)" opacity="0.8">
            <!-- Single / Dual Avatar -->
            <g transform="translate(10, 14)">
              <rect width="38" height="38" rx="8" fill="#f1f5f9"/>
              <rect x="4" y="4" width="30" height="30" rx="6" fill="#eff6ff"/>
              <text x="19" y="23" fill="#2563eb" font-size="11" font-weight="700" text-anchor="middle">TL</text>
            </g>

            <text x="56" y="22" fill="#334155" font-size="12.5" font-weight="600">上游分支合并验证</text>
            <text x="232" y="21" fill="#94a3b8" font-size="10" text-anchor="end">昨天</text>
            <text x="56" y="38" fill="#94a3b8" font-size="11">测试套件 20/20 全部通过...</text>
            <!-- Mute below time -->
            <text x="228" y="38" fill="#94a3b8" font-size="10" text-anchor="end">🔕</text>

            <!-- Tag at bottom -->
            <g transform="translate(56, 48)">
              <rect width="48" height="16" rx="3" fill="#f1f5f9"/>
              <text x="24" y="11" fill="#64748b" font-size="9" font-weight="500" text-anchor="middle">#infra</text>
            </g>
          </g>
        </g>
      </g>

      <!-- 3. MAIN CHAT STAGE -->
      <g id="b1-stage" transform="translate(330, 32)">
        <rect width="950" height="768" fill="#fafafa"/>

        <!-- ================================================================ -->
        <!-- FEEDBACK 7: CHAT HEADER ACTIONS RE-DESIGNED (CLEAN & CONTEXTUAL) -->
        <!-- ================================================================ -->
        <g id="b1-header" transform="translate(0, 0)">
          <rect width="950" height="56" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <!-- Avatar -->
          <circle cx="36" cy="28" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="36" y="32" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

          <!-- Eyebrow Tag Situtated ABOVE Title -->
          <g transform="translate(62, 14)">
            <text x="0" y="7" fill="#64748b" font-size="10" font-weight="600" letter-spacing="0.6px">TAGS · #DESIGN #UPSTREAM</text>
            <text x="0" y="26" fill="#0f172a" font-size="15" font-weight="700">UI/UX 深度重构探讨</text>
          </g>

          <!-- FEEDBACK 7: UNIFIED HEADER ACTION BAR (Purpose-driven & Unobtrusive) -->
          <!-- Clarification: 
               1) Find (⌘F) for searching in conversation;
               2) MyMessageJump (jump to own prompt) combined into quiet discrete icon;
               3) Halt button ONLY shows when agent is actually generating!
          -->
          <g transform="translate(800, 14)">
            <!-- Contextual Halt/Interrupt Button (Pulsing Red only when running) -->
            <g transform="translate(0, 0)">
              <rect width="76" height="28" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1"/>
              <rect x="8" y="10" width="8" height="8" rx="1.5" fill="#e11d48"/>
              <text x="22" y="18" fill="#e11d48" font-size="11" font-weight="600">中止运行</text>
            </g>

            <!-- Discrete Search Button -->
            <g transform="translate(84, 0)">
              <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
              <circle cx="12" cy="12" r="4" fill="none" stroke="#64748b" stroke-width="1.4"/>
              <line x1="15" y1="15" x2="18" y2="18" stroke="#64748b" stroke-width="1.4" stroke-linecap="round"/>
            </g>

            <!-- Jump to My Prompts -->
            <g transform="translate(118, 0)">
              <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
              <path d="M14 9l-4 5h8l-4-5z" fill="#64748b"/>
            </g>
          </g>
        </g>

        <!-- Message Stream (740px centered column) -->
        <g id="b1-stream" transform="translate(105, 76)">
          <text x="370" y="10" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">今天 15:10</text>

          <!-- User Message with INSERTED HIGHLIGHTED ENTITY PILLS (FEEDBACK 2) -->
          <g transform="translate(200, 32)">
            <path d="M 12 0 L 528 0 Q 540 0 540 12 L 540 68 Q 540 80 528 80 L 12 80 Q 0 80 0 68 L 0 12 Q 0 0 12 0 Z" fill="#2563eb"/>
            <!-- Text with integrated pills -->
            <text x="20" y="28" fill="#ffffff" font-size="13">请协助检查代码架构，并安排任务。</text>
            
            <!-- Highlighting inserted Entity Pills inside user message -->
            <g transform="translate(20, 38)">
              <!-- Pill 1: Employee @TL -->
              <rect width="112" height="22" rx="4" fill="#ffffff" opacity="0.2"/>
              <text x="8" y="15" fill="#ffffff" font-size="11" font-weight="600">@全栈架构顾问</text>

              <!-- Pill 2: Task #v1.20 -->
              <g transform="translate(120, 0)">
                <rect width="124" height="22" rx="4" fill="#ffffff" opacity="0.2"/>
                <text x="8" y="15" fill="#ffffff" font-size="11" font-weight="600">#v1.20-基线同步</text>
              </g>

              <!-- Pill 3: Attachment -->
              <g transform="translate(252, 0)">
                <rect width="116" height="22" rx="4" fill="#ffffff" opacity="0.2"/>
                <text x="8" y="15" fill="#ffffff" font-size="11">📎 package.json</text>
              </g>
            </g>
          </g>

          <!-- Assistant Response (Left-aligned, open & airy) -->
          <g transform="translate(0, 140)">
            <circle cx="16" cy="16" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="16" y="20" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

            <g transform="translate(44, 0)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">Assistant</text>
              <text x="74" y="14" fill="#94a3b8" font-size="11">已响应 · 刚刚</text>
              <text x="0" y="40" fill="#1e293b" font-size="13.5">已根据您的 7 条精准反馈进行全案重绘。右侧画板展示了点击 “+” 按钮展开的交互全貌。</text>

              <!-- Refined Callout Box -->
              <g transform="translate(0, 58)">
                <rect width="696" height="66" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="0" y1="0" x2="3" y2="66" stroke="#0f172a" stroke-width="3"/>
                <text x="18" y="26" fill="#0f172a" font-size="12" font-weight="600">优化落地清单：</text>
                <text x="18" y="46" fill="#64748b" font-size="12">1. 移除大模型提示 2. 单一+号展开浮动抽屉 3. 微信九宫格多员工头像+工作呼吸态 4. Things-3 动态状态机分组</text>
              </g>
            </g>
          </g>
        </g>

        <!-- ================================================================ -->
        <!-- FEEDBACK 1 & 2: REVOLUTIONARY FLOATING COMPOSER WITH SINGLE "+" -->
        <!-- ================================================================ -->
        <g id="b1-composer" transform="translate(105, 620)" filter="url(#floatShadow)">
          <!-- Unified Master Pill (Height 56px, clean and compact) -->
          <rect width="740" height="56" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

          <!-- LEFT: THE SINGLE "+" ACTION BUTTON (Integrated Trigger) -->
          <g transform="translate(12, 12)">
            <circle cx="16" cy="16" r="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <path d="M16 10v12M10 16h12" stroke="#64748b" stroke-width="1.8" stroke-linecap="round"/>
          </g>

          <!-- CENTER: TEXT INPUT AREA WITH INSERTED PILL PREVIEW -->
          <g transform="translate(56, 18)">
            <!-- Inserted Entity Pill inside live input draft -->
            <rect width="100" height="22" rx="4" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
            <text x="8" y="15" fill="#2563eb" font-size="11" font-weight="600">@全栈架构顾问</text>
            <text x="86" y="15" fill="#94a3b8" font-size="10">✕</text>

            <text x="110" y="16" fill="#94a3b8" font-size="13">键入输入消息，或在上方点击对象添加...</text>
          </g>

          <!-- RIGHT: SEND BUTTON (Pure circular button, NO redundant model text) -->
          <g transform="translate(692, 12)">
            <circle cx="16" cy="16" r="16" fill="#0f172a"/>
            <path d="M12 16l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 2: THE NEW "+" EXPANDED HOVER/CLICK INTERACTION (Top-Right: 1420, 100) -->
  <!-- ====================================================================== -->
  <g id="board-2-composer-interaction" transform="translate(1420, 100)">
    <rect width="360" height="28" rx="6" fill="#fef3c7" stroke="#fde68a" stroke-width="1"/>
    <text x="12" y="19" fill="#92400e" font-size="12" font-weight="600">02 · 输入框“+”号展开交互态 (The Unified + Menu)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#fafafa" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Unified Plus Menu Animation &amp; Overlays</text>

      <rect x="0" y="32" width="1280" height="768" fill="#f8fafc" opacity="0.6"/>

      <!-- INTERACTIVE DEMO: HOVER / CLICK EXPANSION OF THE "+" BUTTON -->
      <g transform="translate(320, 260)" filter="url(#popoverShadow)">
        <!-- Master Popover Card -->
        <rect width="640" height="280" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(24, 20)">
          <text x="0" y="14" fill="#0f172a" font-size="15" font-weight="700">点击或悬浮 “+” 号展开的对象选择抽屉</text>
          <text x="0" y="34" fill="#64748b" font-size="12">将原本杂乱分散在输入框底部的按钮，收敛为优雅的上下文菜单。选择后以高亮实体嵌入输入行。</text>
        </g>

        <!-- 3 Unified Sub-Options Grid -->
        <g transform="translate(24, 80)">
          <!-- Option 1: Attach File / Folder -->
          <g transform="translate(0, 0)">
            <rect width="186" height="150" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <circle cx="32" cy="34" r="18" fill="#eff6ff"/>
            <text x="32" y="40" fill="#2563eb" font-size="16" text-anchor="middle">📎</text>
            <text x="18" y="74" fill="#0f172a" font-size="13" font-weight="600">添加附件</text>
            <text x="18" y="94" fill="#64748b" font-size="11">本地文件、文件夹或关联常用项目</text>
            <rect x="18" y="112" width="60" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <text x="48" y="125" fill="#475569" font-size="10" text-anchor="middle">快捷键 ⌘U</text>
          </g>

          <!-- Option 2: @ Mention Employee -->
          <g transform="translate(202, 0)">
            <rect width="186" height="150" rx="10" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.2"/>
            <circle cx="32" cy="34" r="18" fill="#2563eb"/>
            <text x="32" y="40" fill="#ffffff" font-size="15" font-weight="700" text-anchor="middle">@</text>
            <text x="18" y="74" fill="#0f172a" font-size="13" font-weight="600">呼叫数字员工</text>
            <text x="18" y="94" fill="#2563eb" font-size="11">委派任务或引入跨领域顾问协同</text>
            <rect x="18" y="112" width="60" height="18" rx="4" fill="#ffffff" stroke="#bfdbfe" stroke-width="1"/>
            <text x="48" y="125" fill="#2563eb" font-size="10" font-weight="600" text-anchor="middle">键入 @</text>
          </g>

          <!-- Option 3: # Reference Task / Group -->
          <g transform="translate(404, 0)">
            <rect width="186" height="150" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <circle cx="32" cy="34" r="18" fill="#ecfdf5"/>
            <text x="32" y="40" fill="#059669" font-size="16" font-weight="700" text-anchor="middle">#</text>
            <text x="18" y="74" fill="#0f172a" font-size="13" font-weight="600">引用任务 / 会话</text>
            <text x="18" y="94" fill="#64748b" font-size="11">挂载历史工程上下文或关联任务组</text>
            <rect x="18" y="112" width="60" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <text x="48" y="125" fill="#475569" font-size="10" text-anchor="middle">键入 #</text>
          </g>
        </g>
      </g>

      <!-- The Active Expanded Single-Line Composer below -->
      <g transform="translate(270, 620)" filter="url(#floatShadow)">
        <rect width="740" height="56" rx="16" fill="#ffffff" stroke="#2563eb" stroke-width="1.6"/>
        
        <!-- Expanded Plus Button (Rotated 45deg to become 'x' or active blue) -->
        <g transform="translate(12, 12)">
          <circle cx="16" cy="16" r="16" fill="#2563eb"/>
          <path d="M12 12l8 8M20 12l-8 8" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
        </g>

        <!-- Focus caret -->
        <g transform="translate(56, 18)">
          <text x="0" y="16" fill="#0f172a" font-size="13">请协助审查系统设计，并协调 <tspan fill="#2563eb">|</tspan></text>
        </g>

        <g transform="translate(692, 12)">
          <circle cx="16" cy="16" r="16" fill="#0f172a"/>
          <path d="M12 16l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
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

        <!-- Employee 2: Tech Lead (WITH WORKING BREATHING INDICATOR) -->
        <g transform="translate(10, 168)" opacity="0.9">
          <g filter="url(#breathingGlow)">
            <circle cx="24" cy="34" r="14" fill="#10b981"/>
            <text x="24" y="38" fill="#ffffff" font-size="10" font-weight="700" text-anchor="middle">TL</text>
          </g>
          <text x="46" y="24" fill="#334155" font-size="13" font-weight="600">全栈架构顾问</text>
          <text x="46" y="42" fill="#10b981" font-size="11">● 正在执行代码分析与审查</text>
          <text x="46" y="58" fill="#64748b" font-size="10">绑定模型: gemini-3.8-flash-high</text>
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
            <text x="86" y="66" fill="#94a3b8" font-size="11">入职时间：2026-10-15 · 专属绑定模型: gemini-3.8-flash-high</text>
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

      <!-- Section Left: Scheduled Tasks -->
      <g transform="translate(40, 48)">
        <text x="0" y="18" fill="#0f172a" font-size="16" font-weight="700">定时任务自动化 (Cron Tasks)</text>
        <g transform="translate(0, 36)" filter="url(#floatShadow)">
          <rect width="560" height="120" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
          <g transform="translate(20, 20)">
            <text x="0" y="14" fill="#0f172a" font-size="14" font-weight="600">每日工程健康巡检 (Daily Health Audit)</text>
            <rect x="0" y="26" width="160" height="20" rx="4" fill="#f1f5f9"/>
            <text x="8" y="40" fill="#475569" font-size="10" font-family="monospace">0 9 * * 1-5 (工作日 09:00)</text>
            <text x="0" y="66" fill="#64748b" font-size="11">绑定执行人: 全栈架构顾问 · 下次运行: 明天 09:00:00</text>
            <g transform="translate(440, 4)">
              <rect width="36" height="20" rx="10" fill="#10b981"/>
              <circle cx="26" cy="10" r="8" fill="#ffffff"/>
            </g>
          </g>
        </g>
      </g>

      <!-- Section Right: Theme & Model Settings -->
      <g transform="translate(660, 48)">
        <text x="0" y="18" fill="#0f172a" font-size="16" font-weight="700">系统外观与模型配置 (Settings)</text>
        <g transform="translate(0, 36)">
          <rect width="580" height="260" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <g transform="translate(20, 20)">
            <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">1. 主题与着色 (Theme Presets - 18 色真实源码色板)</text>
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
              <circle cx="10" cy="10" r="8" fill="#31895F"/>
              <circle cx="34" cy="10" r="8" fill="#3370FF"/>
              <circle cx="58" cy="10" r="8" fill="#F58220"/>
              <circle cx="82" cy="10" r="8" fill="#FA5151"/>
              <circle cx="106" cy="10" r="8" fill="#8B5CF6"/>
              <circle cx="130" cy="10" r="8" fill="#0EA5E9"/>
              <circle cx="10" cy="34" r="8" fill="#64748B"/>
              <circle cx="34" cy="34" r="8" fill="#2563EB"/>
              <circle cx="58" cy="34" r="8" fill="#FF6B6B"/>
              <circle cx="82" cy="34" r="8" fill="#4F46E5"/>
              <circle cx="106" cy="34" r="8" fill="#D9A200"/>
              <circle cx="130" cy="34" r="8" fill="#14B8A6"/>
            </g>

            <line x1="0" y1="126" x2="540" y2="126" stroke="#f1f5f9" stroke-width="1"/>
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
