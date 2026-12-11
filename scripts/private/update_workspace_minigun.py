#!/usr/bin/env python3
"""
Generate the updated Master Prototype for imboss-workspace.figcraft based on user's brilliant Minigun Rotary Horizon concept:
1. Minigun Revolving Rotary Barrel Sync (转管机枪式同步旋转天际线):
   - In-stream tasks ALWAYS generate left-aligned (single or multiple).
   - The Sticky Horizon Dock aligns strictly by creation timestamp (oldest on left, newest feeding from right/target slot).
   - When scrolling down (collapse into dock) or scrolling up (extract from dock):
     The horizon dock horizontally rotates/rolls with spring physics (like a minigun barrel revolving) so the docking/undocking card aligns perfectly with its in-stream column counterpart!
   - Shows active revolving barrel track, slot guides, and parallax guide rails.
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
    <filter id="cardShadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="6" stdDeviation="12" flood-color="#0f172a" flood-opacity="0.09"/>
      <feDropShadow dx="0" dy="1" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.05"/>
    </filter>
    <filter id="activeCardGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="8" stdDeviation="16" flood-color="#10b981" flood-opacity="0.25"/>
      <feDropShadow dx="0" dy="1" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.08"/>
    </filter>
    <filter id="popoverShadow" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="12" stdDeviation="24" flood-color="#0f172a" flood-opacity="0.12"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <filter id="breathingGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="#10b981" flood-opacity="0.8"/>
    </filter>
    <filter id="waitingGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="#f59e0b" flood-opacity="0.8"/>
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
    <!-- Revolving Barrel Metallic Track Gradient -->
    <linearGradient id="barrelTrack" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="50%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#e2e8f0"/>
    </linearGradient>
  </defs>

  <!-- MASTER CANVAS HEADER -->
  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#0f172a" font-size="28" font-weight="700" letter-spacing="-0.5px">imboss 转管机枪式天际线视差系统 (Minigun Rotary Horizon V6)</text>
    <text x="0" y="52" fill="#64748b" font-size="14">正文始终左对齐生成 · 天际线严格按时序排列 · 进出吸顶时天际线如转管机枪（Minigun Barrel）精准水平旋入回位 · 严丝合缝的物理视差</text>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 1: CHAT STAGE WITH MINIGUN ROTARY HORIZON (Top-Left: 60, 100) -->
  <!-- ====================================================================== -->
  <g id="board-1-chat" transform="translate(60, 100)">
    <rect width="440" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
    <text x="12" y="19" fill="#1d4ed8" font-size="12" font-weight="600">01 · 会话舞台：转管机枪天际线同位吸附 (Minigun Horizon Stage)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

      <!-- Window Titlebar -->
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Minigun Rotary Horizon</text>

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

      <!-- 2. MIDDLE LIST PANE (3-TIER STATUS) -->
      <g id="b1-listpane" transform="translate(60, 32)">
        <rect width="270" height="768" fill="#fcfcfd" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Header with Stretched New Chat Button -->
        <g transform="translate(16, 16)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700">会话</text>
          <g transform="translate(112, 0)">
            <rect width="128" height="26" rx="13" fill="#0f172a"/>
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

        <!-- Group 1: Active -->
        <g transform="translate(14, 88)">
          <circle cx="4" cy="7" r="3" fill="#10b981"/>
          <text x="12" y="10" fill="#0f172a" font-size="10.5" font-weight="700">进行中 (ACTIVE · 1)</text>
          <g transform="translate(0, 16)">
            <rect width="242" height="74" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatShadow)"/>
            <g transform="translate(10, 13)">
              <rect width="38" height="38" rx="8" fill="#e2e8f0"/>
              <rect x="2" y="2" width="16" height="16" rx="4" fill="#0f172a"/>
              <text x="10" y="13" fill="#ffffff" font-size="8" text-anchor="middle">🤖</text>
              <g filter="url(#breathingGlow)">
                <rect x="20" y="2" width="16" height="16" rx="4" fill="#10b981"/>
                <text x="28" y="13" fill="#ffffff" font-size="7" font-weight="700" text-anchor="middle">TL</text>
              </g>
              <rect x="2" y="20" width="16" height="16" rx="4" fill="#3b82f6"/>
              <text x="10" y="31" fill="#ffffff" font-size="7" font-weight="700" text-anchor="middle">DS</text>
              <rect x="20" y="20" width="16" height="16" rx="4" fill="#cbd5e1"/>
              <text x="28" y="31" fill="#475569" font-size="7" font-weight="700" text-anchor="middle">+1</text>
            </g>
            <text x="56" y="22" fill="#0f172a" font-size="12.5" font-weight="700">UI/UX 深度重构探讨</text>
            <text x="232" y="21" fill="#10b981" font-size="10" font-weight="600" text-anchor="end">进行中</text>
            <text x="56" y="38" fill="#64748b" font-size="11">全栈架构顾问正在执行...</text>
            <text x="228" y="38" fill="#94a3b8" font-size="10" text-anchor="end">📌</text>
            <g transform="translate(56, 48)">
              <rect width="52" height="16" rx="3" fill="#f1f5f9"/>
              <text x="26" y="11" fill="#475569" font-size="9" font-weight="500" text-anchor="middle">#design</text>
            </g>
          </g>
        </g>

        <!-- Group 2: Waiting -->
        <g transform="translate(14, 196)">
          <circle cx="4" cy="7" r="3" fill="#f59e0b"/>
          <text x="12" y="10" fill="#92400e" font-size="10.5" font-weight="700">等待人工介入 (WAITING · 1)</text>
          <g transform="translate(0, 16)">
            <rect width="242" height="74" rx="8" fill="#fffbeb" stroke="#fde68a" stroke-width="1"/>
            <g transform="translate(10, 13)">
              <rect width="38" height="38" rx="8" fill="#fef3c7"/>
              <g filter="url(#waitingGlow)">
                <rect x="2" y="2" width="16" height="16" rx="4" fill="#f59e0b"/>
                <text x="10" y="13" fill="#ffffff" font-size="8" text-anchor="middle">⚡</text>
              </g>
              <rect x="20" y="2" width="16" height="16" rx="4" fill="#2563eb"/>
              <text x="28" y="13" fill="#ffffff" font-size="7" font-weight="700" text-anchor="middle">TL</text>
              <rect x="2" y="20" width="34" height="16" rx="4" fill="#fde68a"/>
              <text x="19" y="31" fill="#92400e" font-size="8" font-weight="700" text-anchor="middle">待审批</text>
            </g>
            <text x="56" y="22" fill="#92400e" font-size="12.5" font-weight="700">基线代码合并回归确认</text>
            <text x="232" y="21" fill="#d97706" font-size="10" font-weight="700" text-anchor="end">需确认</text>
            <text x="56" y="38" fill="#b45309" font-size="11">工具请求执行 git push...</text>
          </g>
        </g>
      </g>

      <!-- 3. MAIN CHAT STAGE -->
      <g id="b1-stage" transform="translate(330, 32)">
        <rect width="950" height="768" fill="#fafafa"/>

        <!-- Header with Playing Card Stack Avatar -->
        <g id="b1-header" transform="translate(0, 0)">
          <rect width="950" height="60" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <!-- Stacking Cards -->
          <g transform="translate(24, 16) rotate(-8 14 18)">
            <rect width="28" height="34" rx="5" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>
            <text x="14" y="22" fill="#64748b" font-size="9" font-weight="700" text-anchor="middle">DS</text>
          </g>
          <g transform="translate(34, 14) rotate(6 14 18)">
            <rect width="28" height="34" rx="5" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1"/>
            <text x="14" y="22" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">🤖</text>
          </g>
          <g transform="translate(44, 10)" filter="url(#activeCardGlow)">
            <rect width="32" height="40" rx="6" fill="#10b981" stroke="#ffffff" stroke-width="1.8"/>
            <text x="16" y="20" fill="#ffffff" font-size="11" font-weight="800" text-anchor="middle">TL</text>
            <circle cx="16" cy="30" r="2.5" fill="#ffffff"/>
          </g>

          <g transform="translate(94, 14)">
            <text x="0" y="8" fill="#64748b" font-size="10" font-weight="600" letter-spacing="0.6px">TAGS · #MINIGUN-ROTARY #HORIZON-DOCK</text>
            <text x="0" y="28" fill="#0f172a" font-size="15" font-weight="700">UI/UX 深度重构探讨 (当前执行: 全栈顾问 TL)</text>
          </g>

          <g transform="translate(860, 16)">
            <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <circle cx="12" cy="12" r="4" fill="none" stroke="#64748b" stroke-width="1.4"/>
            <line x1="15" y1="15" x2="18" y2="18" stroke="#64748b" stroke-width="1.4" stroke-linecap="round"/>
            <g transform="translate(34, 0)">
              <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
              <path d="M14 9l-4 5h8l-4-5z" fill="#64748b"/>
            </g>
          </g>
        </g>

        <!-- ================================================================ -->
        <!-- USER'S MINIGUN ROTARY HORIZON DOCK (NEW REALIGNMENT MECHANISM) -->
        <!-- ================================================================ -->
        <g id="minigun-horizon-dock" transform="translate(0, 60)">
          <!-- Gunmetal / Precision Barrel Guide Shelf (Height 44px) -->
          <rect width="950" height="44" fill="url(#barrelTrack)" stroke="#e2e8f0" stroke-width="1"/>
          
          <!-- Rotary Barrel Calibrated Slots & Alignment Marker -->
          <g transform="translate(24, 14)">
            <circle cx="6" cy="6" r="4" fill="#0f172a"/>
            <text x="18" y="10" fill="#0f172a" font-size="11" font-weight="800" letter-spacing="0.5px">ROTARY DOCK</text>
          </g>

          <!-- Revolving Guide Axis -->
          <line x1="130" y1="22" x2="920" y2="22" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 4"/>

          <!-- Slot 1 (Oldest Task #447 - Rotated to Position A) -->
          <g transform="translate(145, 8)" filter="url(#cardShadow)">
            <rect width="180" height="60" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
            <g transform="translate(10, 8)">
              <circle cx="6" cy="6" r="3" fill="#10b981"/>
              <text x="14" y="9" fill="#0f172a" font-size="10.5" font-weight="700">#447 界面切图提取</text>
              <text x="0" y="24" fill="#64748b" font-size="9.5">时序 Slot 1 · 已就绪</text>
            </g>
          </g>

          <!-- Slot 2 (Task #451 - Rotated to Position B) -->
          <g transform="translate(335, 8)" filter="url(#cardShadow)">
            <rect width="180" height="60" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.2"/>
            <g transform="translate(10, 8)">
              <circle cx="6" cy="6" r="3" fill="#3b82f6"/>
              <text x="14" y="9" fill="#0f172a" font-size="10.5" font-weight="700">#451 依赖项合规检查</text>
              <text x="0" y="24" fill="#2563eb" font-size="9.5">时序 Slot 2 · 运行中 85%</text>
            </g>
          </g>

          <!-- Slot 3 (DYNAMIC TARGET: Minigun Chamber Ready to Catch Task #458!) -->
          <g transform="translate(525, 8)" filter="url(#floatShadow)">
            <!-- Golden Chamfered Rotary Target Gate -->
            <rect width="180" height="60" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="6 3"/>
            <g transform="translate(10, 8)">
              <circle cx="6" cy="6" r="3" fill="#2563eb"/>
              <text x="14" y="9" fill="#1d4ed8" font-size="10.5" font-weight="700">#458 架构重构 (同位点)</text>
              <text x="0" y="24" fill="#2563eb" font-size="9.5">转管旋入目标位 · 严丝合缝</text>
            </g>
          </g>

          <!-- Minigun Rotary Directional Spring Arrows -->
          <g transform="translate(720, 16)">
            <path d="M0 6h40m-6-4l4 4-4 4" stroke="#2563eb" stroke-width="1.8" fill="none" stroke-linecap="round"/>
            <text x="50" y="10" fill="#2563eb" font-size="10" font-weight="700">转管水平滚转同步</text>
          </g>
        </g>

        <!-- Message Stream (Always Left-Aligned!) -->
        <g id="b1-stream" transform="translate(105, 126)">
          <text x="370" y="10" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">今天 15:10</text>

          <!-- User Message -->
          <g transform="translate(200, 24)">
            <path d="M 12 0 L 528 0 Q 540 0 540 12 L 540 48 Q 540 60 528 60 L 12 60 Q 0 60 0 48 L 0 12 Q 0 0 12 0 Z" fill="#2563eb"/>
            <text x="20" y="26" fill="#ffffff" font-size="13">请同时开启代码重构与用量审计流水线。</text>
            <text x="20" y="46" fill="#ffffff" font-size="12" opacity="0.85">要求生成独立任务卡，按左对齐排布，向上滚动时以转管机枪方式归位。</text>
          </g>

          <!-- Assistant Response (LEFT-ALIGNED TASKS GENERATION) -->
          <g transform="translate(0, 104)">
            <circle cx="16" cy="16" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="16" y="20" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

            <g transform="translate(44, 0)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">Assistant</text>
              <text x="74" y="14" fill="#94a3b8" font-size="11">全栈顾问 TL · 刚刚</text>
              <text x="0" y="38" fill="#1e293b" font-size="13.5">已遵照指令左对齐生成新任务。当前任务正沿垂直视差轨道与上方天际线的 Slot 3 精确啮合：</text>

              <!-- IN-STREAM CARDS (Strictly Left-Aligned Generation) -->
              <g transform="translate(0, 56)">
                <!-- TASK CARD 1: #458 (Aligning directly up to Slot 3) -->
                <g transform="translate(0, 0)" filter="url(#cardShadow)">
                  <rect width="230" height="140" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
                  <g transform="translate(14, 16)">
                    <circle cx="4" cy="6" r="4" fill="#10b981"/>
                    <text x="14" y="10" fill="#047857" font-size="11" font-weight="700">任务 #458 · 架构重构</text>
                    <text x="0" y="34" fill="#0f172a" font-size="12" font-weight="600">模块解耦与状态机提炼</text>
                    <rect x="0" y="46" width="202" height="6" rx="3" fill="#f1f5f9"/>
                    <rect x="0" y="46" width="160" height="6" rx="3" fill="#10b981"/>
                    <text x="0" y="72" fill="#64748b" font-size="10.5">目标: /chat-module/composer</text>
                    <text x="0" y="88" fill="#64748b" font-size="10.5">执行人: 全栈顾问 TL · 耗时 4.2s</text>
                    <rect x="0" y="98" width="80" height="20" rx="4" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
                    <text x="40" y="112" fill="#334155" font-size="10" font-weight="500" text-anchor="middle">查看 Diff</text>
                  </g>
                </g>

                <!-- TASK CARD 2: #459 (Left-Aligned next to #458) -->
                <g transform="translate(246, 0)" filter="url(#cardShadow)">
                  <rect width="230" height="140" rx="10" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
                  <g transform="translate(14, 16)">
                    <circle cx="4" cy="6" r="4" fill="#3b82f6"/>
                    <text x="14" y="10" fill="#1d4ed8" font-size="11" font-weight="700">任务 #459 · 用量审计</text>
                    <text x="0" y="34" fill="#0f172a" font-size="12" font-weight="600">模型 Token 消耗分析</text>
                    <rect x="0" y="46" width="202" height="6" rx="3" fill="#f1f5f9"/>
                    <rect x="0" y="46" width="90" height="6" rx="3" fill="#3b82f6"/>
                    <text x="0" y="72" fill="#64748b" font-size="10.5">样本: 最近 30 天 180 次调用</text>
                    <text x="0" y="88" fill="#64748b" font-size="10.5">执行人: 数据分析专家 DS</text>
                    <rect x="0" y="98" width="80" height="20" rx="4" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
                    <text x="40" y="112" fill="#1d4ed8" font-size="10" font-weight="500" text-anchor="middle">实时日志</text>
                  </g>
                </g>

                <!-- Upward Parallax Docking Guide Line to Minigun Horizon -->
                <path d="M 115 0 L 115 -18 Q 115 -35 250 -45 L 615 -45 L 615 -68" fill="none" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="3 3"/>
                <text x="380" y="-35" fill="#2563eb" font-size="10" font-weight="700" text-anchor="middle">▲ 滚动时转管机枪轨道同步滚转并接驳吸顶 (Revolving Barrel Sync)</text>
              </g>
            </g>
          </g>
        </g>

        <!-- COMPOSER -->
        <g id="b1-composer" transform="translate(105, 620)" filter="url(#floatShadow)">
          <rect width="740" height="56" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <g transform="translate(12, 12)">
            <circle cx="16" cy="16" r="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <path d="M16 10v12M10 16h12" stroke="#64748b" stroke-width="1.8" stroke-linecap="round"/>
          </g>
          <g transform="translate(56, 18)">
            <text x="0" y="16" fill="#94a3b8" font-size="13">键入输入消息，悬停左侧 “+” 沿逆时针弧线挤出...</text>
          </g>
          <g transform="translate(684, 10)">
            <circle cx="18" cy="18" r="14" fill="#0f172a"/>
            <path d="M14 18l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 2: MINIGUN ROTARY HORIZON PHYSICAL MECHANISM (Top-Right: 1420, 100) -->
  <!-- ====================================================================== -->
  <g id="board-2-fluid-animations" transform="translate(1420, 100)">
    <rect width="480" height="28" rx="6" fill="#fef3c7" stroke="#fde68a" stroke-width="1"/>
    <text x="12" y="19" fill="#92400e" font-size="12" font-weight="600">02 · 转管机枪式同步滚转物理机制 (Minigun Barrel Mechanism)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#fafafa" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Minigun Revolving Physics Spec</text>

      <rect x="0" y="32" width="1280" height="768" fill="#f8fafc" opacity="0.6"/>

      <!-- ================================================================ -->
      <!-- CORE SPEC: MINIGUN REVOLVING BARREL EXPLANATION -->
      <!-- ================================================================ -->
      <g transform="translate(60, 60)" filter="url(#popoverShadow)">
        <rect width="1160" height="680" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(32, 26)">
          <text x="0" y="16" fill="#0f172a" font-size="18" font-weight="700">转管机枪（Minigun Barrel）视差物理联动系统设计图解</text>
          <text x="0" y="42" fill="#64748b" font-size="13">解决核心矛盾：正文任务卡必须“左对齐生成”，而天际线必须“按时序从左往右排列”。通过滚转补偿实现完美接驳：</text>
        </g>

        <!-- 3-STAGE VISUAL BREAKDOWN -->
        <g transform="translate(32, 80)">
          <!-- STEP 1: LEFT-ALIGNED IN-STREAM SPAWN -->
          <g transform="translate(0, 0)">
            <rect width="1096" height="170" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <g transform="translate(20, 20)">
              <rect width="28" height="28" rx="6" fill="#0f172a"/>
              <text x="14" y="18" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">1</text>
              <text x="38" y="19" fill="#0f172a" font-size="14" font-weight="700">正文左对齐出生 (Left-Aligned In-Stream Spawn)</text>
              <text x="0" y="44" fill="#64748b" font-size="12">无论当前生成 1 张还是多张卡片，正文区域永远保持以用户阅读视线最优的左边缘对齐（X = 149px）。</text>

              <!-- In-Stream Cards Illustration -->
              <g transform="translate(0, 56)">
                <rect width="180" height="70" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
                <text x="14" y="24" fill="#0f172a" font-size="11" font-weight="700">新任务 #458 (左起生成)</text>
                <text x="14" y="44" fill="#10b981" font-size="10">● 正文 X 起始点 = 0px</text>

                <g transform="translate(196, 0)">
                  <rect width="180" height="70" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
                  <text x="14" y="24" fill="#0f172a" font-size="11" font-weight="700">新任务 #459 (第二列)</text>
                  <text x="14" y="44" fill="#3b82f6" font-size="10">● 正文 X 起始点 = 196px</text>
                </g>
              </g>
            </g>
          </g>

          <!-- STEP 2: MINIGUN BARREL HORIZONTAL ROTARY COMPENSATION -->
          <g transform="translate(0, 190)">
            <rect width="1096" height="210" rx="10" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.2"/>
            <g transform="translate(20, 20)">
              <rect width="28" height="28" rx="6" fill="#2563eb"/>
              <text x="14" y="18" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">2</text>
              <text x="38" y="19" fill="#1d4ed8" font-size="14" font-weight="700">转管机枪滚转补偿 (The Minigun Rotary Transition)</text>
              <text x="0" y="44" fill="#2563eb" font-size="12">当向上滚动界面使卡片触顶时，上方天际线像机枪枪管转动一样，根据已有卡片数量自动水平向左滚动（Scroll Offset ΔX）：</text>

              <!-- Diagram of the Revolving Barrel Motion -->
              <g transform="translate(0, 60)">
                <!-- Barrel Rail -->
                <rect width="1056" height="48" rx="24" fill="#ffffff" stroke="#3b82f6" stroke-width="1.5"/>

                <!-- Chamber 1 (Older, shifting left) -->
                <g transform="translate(20, 8)">
                  <rect width="140" height="32" rx="16" fill="#f1f5f9"/>
                  <text x="70" y="20" fill="#64748b" font-size="10.5" font-weight="600" text-anchor="middle">Slot 1 (#447)</text>
                </g>

                <!-- Chamber 2 (Shifting left) -->
                <g transform="translate(172, 8)">
                  <rect width="140" height="32" rx="16" fill="#f1f5f9"/>
                  <text x="70" y="20" fill="#64748b" font-size="10.5" font-weight="600" text-anchor="middle">Slot 2 (#451)</text>
                </g>

                <!-- Active Chamber (Target Slot rotating into vertical alignment with the in-stream card) -->
                <g transform="translate(324, 6)">
                  <rect width="210" height="36" rx="18" fill="#2563eb" filter="url(#activeCardGlow)"/>
                  <text x="105" y="22" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">Slot 3 (#458) 弹膛转正对接！</text>
                </g>

                <!-- Rotary rotation dynamic lines -->
                <g transform="translate(560, 14)">
                  <path d="M0 10 Q 30 -5 60 10 Q 90 25 120 10" fill="none" stroke="#2563eb" stroke-width="2" stroke-linecap="round"/>
                  <text x="140" y="14" fill="#1d4ed8" font-size="11" font-weight="700">水平旋转滚转中 (Spring ΔX: -380px)</text>
                </g>
              </g>

              <text x="0" y="132" fill="#475569" font-size="11.5">★ 核心体验：在用户眼中，吸顶的瞬间既没有“卡片凭空横跳”的突兀感，也没有时序打乱的困惑，而是整个天际线以极具力量感的机械转管动作，将卡片平滑“吞入”对应的时序弹仓！</text>
            </g>
          </g>

          <!-- STEP 3: REVERSE REVOLUTION (ROLL-DOWN EXTRACTION) -->
          <g transform="translate(0, 420)">
            <rect width="1096" height="150" rx="10" fill="#ecfdf5" stroke="#a7f3d0" stroke-width="1"/>
            <g transform="translate(20, 20)">
              <rect width="28" height="28" rx="6" fill="#059669"/>
              <text x="14" y="18" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">3</text>
              <text x="38" y="19" fill="#047857" font-size="14" font-weight="700">逆向解耦回溯 (Roll-Down Extraction)</text>
              <text x="0" y="44" fill="#065f46" font-size="12">当用户向下滚动回到历史会话时，天际线反向逆转滚回，被唤起的卡片从天际线“出仓”，严丝合缝地重降回正文的左对齐坐标。</text>
              
              <g transform="translate(0, 56)">
                <path d="M20 16h60m-6-6l6 6-6 6" stroke="#059669" stroke-width="2" fill="none" stroke-linecap="round"/>
                <text x="100" y="20" fill="#047857" font-size="11.5" font-weight="700">完全可逆的双向阻尼弹簧运动方程 (F = -kx - cv)</text>
              </g>
            </g>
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
        <g transform="translate(8, 116)">
          <rect width="44" height="44" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <rect x="-8" y="12" width="3" height="20" rx="1.5" fill="#0f172a"/>
          <path d="M22 14a4 4 0 100 8 4 4 0 000-8zm-8 16c0-3.3 3.6-6 8-6s8 2.7 8 6v1H14v-1z" fill="#0f172a"/>
        </g>
      </g>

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

        <!-- Employee 1 -->
        <g transform="translate(10, 92)">
          <rect width="240" height="68" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatShadow)"/>
          <circle cx="24" cy="34" r="14" fill="#eff6ff"/>
          <text x="24" y="38" fill="#2563eb" font-size="10" font-weight="700" text-anchor="middle">CDO</text>
          <text x="46" y="24" fill="#0f172a" font-size="13" font-weight="600">Executive Assistant</text>
          <text x="46" y="42" fill="#64748b" font-size="11">首席执行助理 · 钛金级</text>
          <text x="46" y="58" fill="#10b981" font-size="10">● 在职活跃中</text>
        </g>

        <!-- Employee 2 -->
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

      <g transform="translate(320, 32)">
        <rect width="960" height="768" fill="#fafafa"/>

        <g id="badge-card-light" transform="translate(48, 28)" filter="url(#floatShadow)">
          <rect width="864" height="210" rx="16" fill="url(#titaniumLight)" stroke="#cbd5e1" stroke-width="1.2"/>
          <rect x="412" y="8" width="40" height="5" rx="2.5" fill="#cbd5e1"/>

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

          <g transform="translate(28, 66)">
            <circle cx="36" cy="36" r="34" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
            <text x="36" y="44" fill="#0f172a" font-size="24" text-anchor="middle">🤖</text>
            <text x="86" y="28" fill="#0f172a" font-size="20" font-weight="700">Executive Assistant (CDO)</text>
            <text x="86" y="48" fill="#64748b" font-size="13">全局任务编排、数字员工指挥与自动化执行</text>
            <text x="86" y="66" fill="#94a3b8" font-size="11">入职时间：2026-10-15 · 专属绑定模型: gemini-3.8-flash-high</text>
          </g>

          <g transform="translate(24, 156)">
            <rect width="816" height="36" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <text x="32" y="23" fill="#64748b" font-size="11">累计完成会话: <tspan fill="#0f172a" font-weight="700">142 个</tspan></text>
            <line x1="210" y1="8" x2="210" y2="28" stroke="#e2e8f0" stroke-width="1"/>
            <text x="240" y="23" fill="#64748b" font-size="11">生成回复消息: <tspan fill="#0f172a" font-weight="700">1,840 条</tspan></text>
            <line x1="420" y1="8" x2="420" y2="28" stroke="#e2e8f0" stroke-width="1"/>
            <text x="450" y="23" fill="#64748b" font-size="11">活跃效率指标: <tspan fill="#10b981" font-weight="700">98.4% 卓越</tspan></text>
          </g>
        </g>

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
