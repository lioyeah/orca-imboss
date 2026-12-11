#!/usr/bin/env python3
"""
Generate the updated Master Prototype for imboss-workspace.figcraft based on user's brilliant 7 UX refinements:
1. Composer "+" Button Interaction:
   - Squirts counter-clockwise / upward-left arc: [ 📎 | @ | # ] like compressed fluid bubbles emerging outwards, NEVER pushing or eating the input text area!
2. Composer Send/Halt/Steer Button Interaction:
   - Floats and squirts OUTWARDS to the RIGHT, expanding gracefully into the margin without encroaching on text!
3. Chat Header Avatar: Dynamic Natural Stacking Cards (活泼抽卡堆叠):
   - Replaces static circle with overlapping, tilted playing-card style employee mini badges.
   - The active working employee's card rises up, shifts forward in z-index with emerald breathing border.
   - When multiple work simultaneously, active cards fan out side-by-side with staggered depth.
4. In-Chat Task Cards (竖向大任务卡横向排列):
   - Transformed from full-width horizontal strips into rich, vertical cards (220px W x 160px H) displayed in an elegant horizontal carousel/strip.
5, 6, 7. Sticky Floating Parallax Horizon & Roll-Down Dock (悬浮视差任务卡天际线):
   - Born inline under the AI response that created them.
   - When the user scrolls down, message moves up, but the task cards reach the top header under-edge and "dock/catch" there, partially peeking out (错落天际线).
   - In extreme long threads with multiple cards, they form a horizontal dock under the header, interactive with horizontal scroll, hover expansion, and elastic compression.
   - When scrolling back up to the original AI message, the docked card seamlessly unlocks and gets pulled back down into its natural place in the thread!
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
    <!-- Breathing glow for active working employee (Emerald) -->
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
  </defs>

  <!-- MASTER CANVAS HEADER -->
  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#0f172a" font-size="28" font-weight="700" letter-spacing="-0.5px">imboss 物理动效与视差天际线原型 (Physical Springs &amp; Horizon Parallax V5)</text>
    <text x="0" y="52" fill="#64748b" font-size="14">逆时针向左挤出微菜单 · 发送键向右外展 · 顶部活泼抽卡堆叠 · 竖向横排任务卡与滚动吸顶视差天际线 (Sticky Horizon Dock)</text>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 1: CHAT COMPLETE REAL STAGE WITH STICKY HORIZON & DOCKED CARDS -->
  <!-- ====================================================================== -->
  <g id="board-1-chat" transform="translate(60, 100)">
    <rect width="400" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
    <text x="12" y="19" fill="#1d4ed8" font-size="12" font-weight="600">01 · 会话舞台：自然卡牌堆叠与顶部悬停天际线 (Horizon Stage)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

      <!-- Window Titlebar -->
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Chat with Dynamic Horizon</text>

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

        <!-- Header -->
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

        <!-- Search -->
        <g transform="translate(14, 52)">
          <rect width="242" height="28" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="18" fill="#94a3b8" font-size="11.5">搜索会话、标签或员工...</text>
          <rect x="204" y="5" width="28" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="0.8"/>
          <text x="218" y="17" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">⌘K</text>
        </g>

        <!-- Dynamic Groups -->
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

        <!-- ================================================================ -->
        <!-- USER IDEA 3: HEADER WITH DYNAMIC STACKING CARDS AVATAR -->
        <!-- ================================================================ -->
        <g id="b1-header" transform="translate(0, 0)">
          <rect width="950" height="60" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <!-- NATURAL STACKING CARDS FOR EMPLOYEES (活泼堆叠卡牌) -->
          <!-- Card 1 (Bottom Card: Data Specialist - Idle, slightly rotated -6deg) -->
          <g transform="translate(24, 16) rotate(-8 14 18)">
            <rect width="28" height="34" rx="5" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1"/>
            <text x="14" y="22" fill="#64748b" font-size="9" font-weight="700" text-anchor="middle">DS</text>
          </g>

          <!-- Card 2 (Middle Card: Executive Assistant - Idle, tilted +5deg) -->
          <g transform="translate(34, 14) rotate(6 14 18)">
            <rect width="28" height="34" rx="5" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1"/>
            <text x="14" y="22" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">🤖</text>
          </g>

          <!-- Card 3 (TOP ACTIVE CARD: Tech Lead - WORKING! Elevated, Emerald Glow, Pulled Forward) -->
          <g transform="translate(44, 10)" filter="url(#activeCardGlow)">
            <rect width="32" height="40" rx="6" fill="#10b981" stroke="#ffffff" stroke-width="1.8"/>
            <text x="16" y="20" fill="#ffffff" font-size="11" font-weight="800" text-anchor="middle">TL</text>
            <circle cx="16" cy="30" r="2.5" fill="#ffffff"/>
          </g>

          <!-- Title & Eyebrow -->
          <g transform="translate(94, 14)">
            <text x="0" y="8" fill="#64748b" font-size="10" font-weight="600" letter-spacing="0.6px">TAGS · #DESIGN #HORIZON-DOCK</text>
            <text x="0" y="28" fill="#0f172a" font-size="15" font-weight="700">UI/UX 深度重构探讨 (当前活动: 全栈顾问 TL)</text>
          </g>

          <!-- Right: Discrete Search & Jump -->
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
        <!-- USER IDEA 5 & 6: STICKY FLOATING PARALLAX HORIZON DOCK -->
        <!-- (When scrolled past, older task cards catch & peek out under header) -->
        <!-- ================================================================ -->
        <g id="sticky-horizon-dock" transform="translate(0, 60)">
          <!-- Glassmorphism Under-edge Shelf (Height 42px) -->
          <rect width="950" height="42" fill="#ffffff" fill-opacity="0.9" stroke="#e2e8f0" stroke-width="1"/>
          
          <g transform="translate(24, 12)">
            <text x="0" y="15" fill="#64748b" font-size="11" font-weight="600">已吸顶驻留任务天际线 (Pinned Horizon):</text>
          </g>

          <!-- Card Peek 1 (From Message #12 - Docked & Peeking) -->
          <g transform="translate(230, 8)" filter="url(#cardShadow)">
            <rect width="180" height="60" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
            <g transform="translate(10, 8)">
              <circle cx="6" cy="6" r="3" fill="#10b981"/>
              <text x="14" y="9" fill="#0f172a" font-size="10.5" font-weight="700">#447 界面切图提取</text>
              <text x="0" y="24" fill="#64748b" font-size="9.5">已就绪 · 点击滚动回溯</text>
            </g>
          </g>

          <!-- Card Peek 2 (From Message #18 - Docked) -->
          <g transform="translate(424, 8)" filter="url(#cardShadow)">
            <rect width="180" height="60" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="1.2"/>
            <g transform="translate(10, 8)">
              <circle cx="6" cy="6" r="3" fill="#3b82f6"/>
              <text x="14" y="9" fill="#0f172a" font-size="10.5" font-weight="700">#451 依赖项合规检查</text>
              <text x="0" y="24" fill="#2563eb" font-size="9.5">运行中 (85%) · 悬停展开</text>
            </g>
          </g>

          <!-- Card Peek 3 (Staggered Peek from older rounds) -->
          <g transform="translate(618, 8)" opacity="0.6">
            <rect width="140" height="60" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>
            <text x="14" y="17" fill="#64748b" font-size="10.5">#439 更多 2 项...</text>
          </g>
        </g>

        <!-- Message Stream (Under the sticky horizon) -->
        <g id="b1-stream" transform="translate(105, 126)">
          <text x="370" y="10" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">今天 15:10</text>

          <!-- User Message -->
          <g transform="translate(200, 24)">
            <path d="M 12 0 L 528 0 Q 540 0 540 12 L 540 48 Q 540 60 528 60 L 12 60 Q 0 60 0 48 L 0 12 Q 0 0 12 0 Z" fill="#2563eb"/>
            <text x="20" y="26" fill="#ffffff" font-size="13">请同时开启代码重构与用量审计流水线。</text>
            <text x="20" y="46" fill="#ffffff" font-size="12" opacity="0.85">要求生成独立任务卡，并在会话中横向展开追踪。</text>
          </g>

          <!-- Assistant Response (Inline Born Task Cards) -->
          <g transform="translate(0, 104)">
            <circle cx="16" cy="16" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="16" y="20" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

            <g transform="translate(44, 0)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">Assistant</text>
              <text x="74" y="14" fill="#94a3b8" font-size="11">全栈顾问 TL · 刚刚</text>
              <text x="0" y="38" fill="#1e293b" font-size="13.5">已为您并行创建 2 项纵深任务卡。当您向下滚动离开可见区时，它们将自动在顶部吸顶错落驻留：</text>

              <!-- ================================================================ -->
              <!-- USER IDEA 4: RICH VERTICAL TASK CARDS DISPLAYED HORIZONTALLY -->
              <!-- ================================================================ -->
              <g transform="translate(0, 56)">
                <!-- TASK CARD 1: Rich Vertical Card (230px W x 140px H) -->
                <g transform="translate(0, 0)" filter="url(#cardShadow)">
                  <rect width="230" height="140" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
                  <g transform="translate(14, 16)">
                    <!-- Status dot + ID -->
                    <circle cx="4" cy="6" r="4" fill="#10b981"/>
                    <text x="14" y="10" fill="#047857" font-size="11" font-weight="700">任务 #458 · 架构重构</text>
                    <text x="0" y="34" fill="#0f172a" font-size="12" font-weight="600">模块解耦与状态机提炼</text>
                    
                    <!-- Progress bar -->
                    <rect x="0" y="46" width="202" height="6" rx="3" fill="#f1f5f9"/>
                    <rect x="0" y="46" width="160" height="6" rx="3" fill="#10b981"/>

                    <!-- Detailed metadata rows inside vertical space -->
                    <text x="0" y="72" fill="#64748b" font-size="10.5">目标: /chat-module/composer</text>
                    <text x="0" y="88" fill="#64748b" font-size="10.5">执行人: 全栈顾问 TL · 耗时 4.2s</text>

                    <!-- Bottom quick action -->
                    <rect x="0" y="98" width="80" height="20" rx="4" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
                    <text x="40" y="112" fill="#334155" font-size="10" font-weight="500" text-anchor="middle">查看 Diff</text>
                  </g>
                </g>

                <!-- TASK CARD 2: Rich Vertical Card (Running) -->
                <g transform="translate(246, 0)" filter="url(#cardShadow)">
                  <rect width="230" height="140" rx="10" fill="#ffffff" stroke="#3b82f6" stroke-width="1.4"/>
                  <g transform="translate(14, 16)">
                    <circle cx="4" cy="6" r="4" fill="#3b82f6"/>
                    <text x="14" y="10" fill="#1d4ed8" font-size="11" font-weight="700">任务 #459 · 用量审计</text>
                    <text x="0" y="34" fill="#0f172a" font-size="12" font-weight="600">模型 Token 消耗分析</text>
                    
                    <rect x="0" y="46" width="202" height="6" rx="3" fill="#f1f5f9"/>
                    <rect x="0" y="46" width="90" height="6" rx="3" fill="#3b82f6"/>

                    <text x="0" y="72" fill="#64748b" font-size="10.5">样本: 最近 30 天 180 次调用</text>
                    <text x="0" y="88" fill="#64748b" font-size="10.5">执行人: 数据分析专家 DS · 正在运算</text>

                    <rect x="0" y="98" width="80" height="20" rx="4" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
                    <text x="40" y="112" fill="#1d4ed8" font-size="10" font-weight="500" text-anchor="middle">实时日志</text>
                  </g>
                </g>

                <!-- Scroll Carousel Indicator (Horizontal layout) -->
                <g transform="translate(490, 50)" opacity="0.5">
                  <circle cx="16" cy="16" r="16" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
                  <path d="M14 10l6 6-6 6" stroke="#475569" stroke-width="1.8" fill="none" stroke-linecap="round"/>
                </g>
              </g>
            </g>
          </g>
        </g>

        <!-- ================================================================ -->
        <!-- USER IDEA 1 & 2: COMPOSER WITH COUNTER-CLOCKWISE "+" & RIGHT-SQUIRT SEND -->
        <!-- ================================================================ -->
        <g id="b1-composer" transform="translate(105, 620)" filter="url(#floatShadow)">
          <rect width="740" height="56" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

          <!-- LEFT: The "+" Button (Idle State) -->
          <g transform="translate(12, 12)">
            <circle cx="16" cy="16" r="16" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <path d="M16 10v12M10 16h12" stroke="#64748b" stroke-width="1.8" stroke-linecap="round"/>
          </g>

          <!-- CENTER: Pure Text Area (NEVER PUSHED OR ENCROACHED!) -->
          <g transform="translate(56, 18)">
            <text x="0" y="16" fill="#94a3b8" font-size="13">键入输入消息，悬停左侧 “+” 或右侧发送键体验外展流体...</text>
          </g>

          <!-- RIGHT: SEND BUTTON (Idle) -->
          <g transform="translate(684, 10)">
            <circle cx="18" cy="18" r="14" fill="#0f172a"/>
            <path d="M14 18l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
          </g>
        </g>
      </g>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 2: PHYSICAL SPRINGS & HORIZON PARALLAX SPEC (Top-Right: 1420, 100) -->
  <!-- ====================================================================== -->
  <g id="board-2-fluid-animations" transform="translate(1420, 100)">
    <rect width="440" height="28" rx="6" fill="#fef3c7" stroke="#fde68a" stroke-width="1"/>
    <text x="12" y="19" fill="#92400e" font-size="12" font-weight="600">02 · 逆时针向左挤出与视差天际线机制 (Physical Motion Spec)</text>

    <g transform="translate(0, 36)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#fafafa" stroke="#e2e8f0" stroke-width="1"/>
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Outward Elastic Squirt &amp; Sticky Horizon Rules</text>

      <rect x="0" y="32" width="1280" height="768" fill="#f8fafc" opacity="0.6"/>

      <!-- ================================================================ -->
      <!-- SPEC 1: COUNTER-CLOCKWISE OUTWARD SQUIRT (USER IDEA 1) -->
      <!-- ================================================================ -->
      <g transform="translate(80, 70)" filter="url(#popoverShadow)">
        <rect width="1120" height="320" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(28, 22)">
          <text x="0" y="14" fill="#0f172a" font-size="16" font-weight="700">机制 A：输入框两端“向外挤出”流体阻尼规范 (Outward Squirts)</text>
          <text x="0" y="36" fill="#64748b" font-size="12">严禁向内挤占已有打字区！左端 “+” 沿逆时针向上/向左挤出气泡，右端终止/插话沿向右外延弹性扩展：</text>
        </g>

        <!-- Visual simulation of the Composer -->
        <g transform="translate(200, 110)">
          <!-- Main Composer Body (Stays intact, no deformation to text) -->
          <rect width="720" height="56" rx="16" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" filter="url(#floatShadow)"/>
          <text x="60" y="34" fill="#334155" font-size="13">已经键入的珍贵内容：完全不被推挤或遮挡，光标稳定停在当前位置 |</text>

          <!-- 1. LEFT COUNTER-CLOCKWISE SQUIRT (USER IDEA 1) -->
          <!-- The 3 mini buttons pop out in an upward-left arc: [ 📎, @, # ] -->
          <g transform="translate(14, 14)">
            <circle cx="14" cy="14" r="14" fill="#2563eb"/>
            <path d="M10 10l8 8M18 10l-8 8" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>

            <!-- Squirting Arc path indicator -->
            <path d="M-8 8 Q -30 -10 -40 -35" fill="none" stroke="#93c5fd" stroke-width="1.5" stroke-dasharray="3 3"/>

            <!-- Bubble 1: 📎 Attach (Up & Left: dx=-36, dy=-46) -->
            <g transform="translate(-48, -48)" filter="url(#floatShadow)">
              <rect width="76" height="30" rx="15" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
              <text x="12" y="19" fill="#0f172a" font-size="11" font-weight="600">📎 附件</text>
            </g>

            <!-- Bubble 2: @ Employee (Straight Up: dx=10, dy=-54) -->
            <g transform="translate(38, -52)" filter="url(#floatShadow)">
              <rect width="76" height="30" rx="15" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.4"/>
              <text x="12" y="19" fill="#2563eb" font-size="11" font-weight="700">@ 员工</text>
            </g>

            <!-- Bubble 3: # Task (Up & Right: dx=92, dy=-44) -->
            <g transform="translate(124, -46)" filter="url(#floatShadow)">
              <rect width="76" height="30" rx="15" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
              <text x="12" y="19" fill="#059669" font-size="11" font-weight="600"># 任务</text>
            </g>
          </g>

          <!-- 2. RIGHT OUTWARD RIGHT-SQUIRT (USER IDEA 2) -->
          <!-- In running state, hovered send button squirts OUTWARDS to the RIGHT -->
          <g transform="translate(676, 12)">
            <!-- Outer capsule expanding out to the right (dx=0 to 140) -->
            <rect x="0" y="0" width="136" height="32" rx="16" fill="#ffffff" stroke="#f43f5e" stroke-width="1.4" filter="url(#floatShadow)"/>
            
            <!-- Halt Button -->
            <g transform="translate(6, 4)">
              <rect width="58" height="24" rx="12" fill="#fff1f2"/>
              <rect x="10" y="8" width="8" height="8" rx="1.5" fill="#e11d48"/>
              <text x="24" y="16" fill="#e11d48" font-size="10.5" font-weight="700">终止</text>
            </g>

            <!-- Steer Button -->
            <g transform="translate(68, 4)">
              <rect width="60" height="24" rx="12" fill="#0f172a"/>
              <text x="10" y="16" fill="#ffffff" font-size="10.5" font-weight="600">⏎ 插话</text>
            </g>
          </g>
        </g>
      </g>

      <!-- ================================================================ -->
      <!-- SPEC 2: STICKY PARALLAX HORIZON & DOCKED RECOVERY (USER IDEA 5, 6, 7) -->
      <!-- ================================================================ -->
      <g transform="translate(80, 420)" filter="url(#popoverShadow)">
        <rect width="1120" height="330" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <g transform="translate(28, 22)">
          <text x="0" y="14" fill="#0f172a" font-size="16" font-weight="700">机制 B：任务卡“出生 -> 滚动吸顶 -> 悬挂天际线 -> 回溯带回”四阶生命周期</text>
          <text x="0" y="36" fill="#64748b" font-size="12">彻底解决对话多轮滚动后“任务卡走失”与“必须来回翻找”的痛点：</text>
        </g>

        <!-- 4 Step Diagram -->
        <g transform="translate(28, 80)">
          <!-- Phase 1: Born Inline -->
          <g transform="translate(0, 0)">
            <rect width="250" height="190" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <text x="14" y="24" fill="#0f172a" font-size="12" font-weight="700">阶段 1: 原生诞生态</text>
            <text x="14" y="44" fill="#64748b" font-size="11">位于产生它的 AI 回复下方，横向排布大卡片，展示完整执行进度与详情。</text>
            <rect x="20" y="90" width="100" height="70" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
            <text x="70" y="130" fill="#2563eb" font-size="11" text-anchor="middle">任务卡 #1</text>
          </g>

          <path d="M260 95h16" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/>

          <!-- Phase 2: Scrolling up & Approaching Header -->
          <g transform="translate(284, 0)">
            <rect width="250" height="190" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <text x="14" y="24" fill="#0f172a" font-size="12" font-weight="700">阶段 2: 向上推挤触顶</text>
            <text x="14" y="44" fill="#64748b" font-size="11">随着用户继续聊天，对话向上推移。当卡片上边缘触碰标题栏下边界时触发粘滞。</text>
            <rect x="20" y="80" width="210" height="8" fill="#0f172a"/>
            <text x="125" y="74" fill="#64748b" font-size="10" text-anchor="middle">标题栏底边界 (Threshold)</text>
            <rect x="30" y="88" width="80" height="50" rx="4" fill="#eff6ff" stroke="#3b82f6" stroke-width="1"/>
            <text x="70" y="118" fill="#1d4ed8" font-size="10" text-anchor="middle">卡片被拦截</text>
          </g>

          <path d="M544 95h16" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/>

          <!-- Phase 3: Horizon Dock Pinned -->
          <g transform="translate(568, 0)">
            <rect width="250" height="190" rx="8" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.2"/>
            <text x="14" y="24" fill="#1d4ed8" font-size="12" font-weight="700">阶段 3: 错落悬挂天际线</text>
            <text x="14" y="44" fill="#2563eb" font-size="11">即使原始消息早已滚出屏幕，多张任务卡依然在天际线露出一半，可横向滑动与悬停展开。</text>
            <rect x="14" y="90" width="222" height="34" rx="6" fill="#ffffff" stroke="#3b82f6" stroke-width="1"/>
            <text x="24" y="112" fill="#0f172a" font-size="11" font-weight="600">已吸顶: #447, #451, #458</text>
          </g>

          <path d="M828 95h16" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/>

          <!-- Phase 4: Roll-down Recovery -->
          <g transform="translate(852, 0)">
            <rect width="240" height="190" rx="8" fill="#ecfdf5" stroke="#a7f3d0" stroke-width="1.2"/>
            <text x="14" y="24" fill="#047857" font-size="12" font-weight="700">阶段 4: 滚动回溯带回</text>
            <text x="14" y="44" fill="#065f46" font-size="11">当用户向上翻阅回到原始 AI 回复时，悬挂的卡片自动从天际线“脱钩”，丝滑随回复带回！</text>
            <path d="M120 90v40m-6-6l6 6 6-6" stroke="#10b981" stroke-width="2" fill="none" stroke-linecap="round"/>
            <text x="120" y="150" fill="#047857" font-size="10.5" font-weight="700" text-anchor="middle">平滑拉回原生位置</text>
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
