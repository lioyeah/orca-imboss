#!/usr/bin/env python3
"""
Build the permanent master workspace file `docs/design/imboss-workspace.figcraft`.
Contains:
- Frame 1 (Left): Real Client Light Mode Baseline (with real screenshot)
- Frame 2 (Right): Interactive Vector Redesign Canvas (Light Mode)
"""

import os
import base64
import subprocess
import re

def encode_img(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

def build_workspace():
    real_light_img = encode_img("docs/design/screenshots/01-chat-real-light.png")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2800 1200" width="2800" height="1200" style="background:#f1f3f7; font-family:-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', Roboto, sans-serif;">
  <defs>
    <filter id="ambientWin" x="-4%" y="-4%" width="108%" height="108%">
      <feDropShadow dx="0" dy="16" stdDeviation="30" flood-color="#0f172a" flood-opacity="0.08"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.04"/>
    </filter>
    <filter id="floatComposerShadow" x="-6%" y="-12%" width="112%" height="130%">
      <feDropShadow dx="0" dy="8" stdDeviation="20" flood-color="#0f172a" flood-opacity="0.07"/>
      <feDropShadow dx="0" dy="1" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.04"/>
    </filter>
  </defs>

  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#0f172a" font-size="26" font-weight="700" letter-spacing="-0.5px">imboss 永久协同设计工作台 (Master Workspace)</text>
    <text x="0" y="50" fill="#64748b" font-size="14">固定单一文件 · 左侧为真实客户端亮色实机截图 · 右侧为可直接编辑的矢量优化画板 · 支持随时沟通与微调</text>
  </g>

  <!-- FRAME 1: REAL CLIENT LIGHT MODE BASELINE -->
  <g id="frame-baseline-real" transform="translate(60, 100)">
    <rect width="260" height="28" rx="6" fill="#e2e8f0"/>
    <text x="12" y="19" fill="#334155" font-size="12" font-weight="600">真机实机截图 (Real Client Light)</text>
    
    <g transform="translate(0, 36)" filter="url(#ambientWin)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
      <clipPath id="clipRealLight">
        <rect width="1280" height="800" rx="12"/>
      </clipPath>
      <image href="data:image/png;base64,{real_light_img}" width="1280" height="800" clip-path="url(#clipRealLight)"/>
    </g>
  </g>

  <!-- FRAME 2: EDITABLE REDESIGN CANVAS -->
  <g id="frame-redesign-active" transform="translate(1420, 100)">
    <rect width="280" height="28" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1"/>
    <text x="12" y="19" fill="#1d4ed8" font-size="12" font-weight="600">协同设计区 (Active Design Canvas)</text>

    <g id="window-shell" transform="translate(0, 36)" filter="url(#ambientWin)">
      <rect width="1280" height="800" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

      <!-- Window Titlebar -->
      <g transform="translate(18, 14)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="18" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">imboss — Active Workspace</text>

      <!-- 1. LEFT NAV RAIL -->
      <g id="nav-rail" transform="translate(0, 32)">
        <rect width="60" height="768" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>

        <!-- App Brand Icon -->
        <g transform="translate(18, 16)">
          <circle cx="12" cy="12" r="12" fill="#0f172a"/>
          <circle cx="12" cy="12" r="5" fill="#ffffff"/>
        </g>
        <line x1="14" y1="52" x2="46" y2="52" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Nav 1: Chats (Active) -->
        <g id="nav-item-chats" transform="translate(8, 64)">
          <rect width="44" height="44" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          <rect x="-8" y="12" width="3" height="20" rx="1.5" fill="#0f172a"/>
          <path d="M14 14h16c1.1 0 2 .9 2 2v10c0 1.1-.9 2-2 2h-9l-5 4v-4h-2c-1.1 0-2-.9-2-2V16c0-1.1.9-2 2-2z" fill="#0f172a"/>
        </g>

        <!-- Nav 2: Employees (Inactive) -->
        <g id="nav-item-employees" transform="translate(8, 116)" opacity="0.45">
          <rect width="44" height="44" rx="8" fill="transparent"/>
          <path d="M22 14a4 4 0 100 8 4 4 0 000-8zm-8 16c0-3.3 3.6-6 8-6s8 2.7 8 6v1H14v-1z" fill="#0f172a"/>
        </g>

        <!-- Nav 3: Cron (Inactive) -->
        <g id="nav-item-cron" transform="translate(8, 168)" opacity="0.45">
          <rect width="44" height="44" rx="8" fill="transparent"/>
          <circle cx="22" cy="22" r="9" fill="none" stroke="#0f172a" stroke-width="1.8"/>
          <path d="M22 17v5l3.5 2" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        </g>

        <!-- Nav 4: Settings (Bottom) -->
        <g id="nav-item-settings" transform="translate(8, 706)" opacity="0.45">
          <rect width="44" height="44" rx="8" fill="transparent"/>
          <circle cx="22" cy="22" r="5" fill="none" stroke="#0f172a" stroke-width="1.8"/>
          <path d="M22 13v2m0 14v2m-9-9h2m14 0h2m-2.5-6.5l-1.4 1.4m-9.7 9.7l-1.4 1.4m0-12.5l1.4 1.4m9.7 9.7l1.4 1.4" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        </g>
      </g>

      <!-- 2. MIDDLE LIST PANE -->
      <g id="list-pane" transform="translate(60, 32)">
        <rect width="260" height="768" fill="#fcfcfd" stroke="#e2e8f0" stroke-width="1"/>

        <!-- Header -->
        <g transform="translate(16, 16)">
          <text x="0" y="18" fill="#0f172a" font-size="15" font-weight="700" letter-spacing="-0.2px">会话</text>
          
          <g transform="translate(164, 0)">
            <!-- Employee Picker trigger -->
            <rect width="26" height="26" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="13" y="17" fill="#475569" font-size="11" text-anchor="middle">@</text>

            <!-- New Chat '+' button -->
            <g transform="translate(32, 0)">
              <rect width="26" height="26" rx="6" fill="#0f172a"/>
              <path d="M13 7v12M7 13h12" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
            </g>
          </g>
        </g>

        <!-- FilterBar with Search + ⌘K -->
        <g transform="translate(14, 52)">
          <rect width="232" height="30" rx="6" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="10" y="19" fill="#94a3b8" font-size="12">搜索对话或输入标签...</text>
          <rect x="194" y="6" width="28" height="18" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="0.8"/>
          <text x="208" y="18" fill="#64748b" font-size="10" font-weight="600" text-anchor="middle">⌘K</text>
        </g>

        <!-- Selected Row -->
        <g id="list-row-selected" transform="translate(10, 92)">
          <rect width="240" height="66" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" filter="url(#floatComposerShadow)"/>
          <circle cx="24" cy="33" r="14" fill="#f1f5f9"/>
          <text x="24" y="37" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">UI</text>
          
          <text x="46" y="24" fill="#0f172a" font-size="13" font-weight="600">UI/UX 全案重构探讨</text>
          <text x="228" y="23" fill="#94a3b8" font-size="10" text-anchor="end">15:10</text>
          <text x="46" y="42" fill="#64748b" font-size="11">对齐国际化桌面软件设计规范...</text>
          
          <rect x="46" y="48" width="52" height="14" rx="3" fill="#f1f5f9"/>
          <text x="72" y="58" fill="#475569" font-size="9" font-weight="500" text-anchor="middle">#design</text>
        </g>

        <!-- Inactive Row -->
        <g transform="translate(10, 164)" opacity="0.7">
          <circle cx="24" cy="33" r="14" fill="#f1f5f9"/>
          <text x="24" y="37" fill="#64748b" font-size="11" font-weight="600" text-anchor="middle">DB</text>
          <text x="46" y="24" fill="#334155" font-size="13" font-weight="500">上游分支合并验证</text>
          <text x="228" y="23" fill="#94a3b8" font-size="10" text-anchor="end">昨天</text>
          <text x="46" y="42" fill="#94a3b8" font-size="11">已解决 5 处冲突并通过测试...</text>
        </g>
      </g>

      <!-- 3. MAIN CHAT STAGE -->
      <g id="chat-stage" transform="translate(320, 32)">
        <rect width="960" height="768" fill="#fafafa"/>

        <!-- Header -->
        <g id="stage-header" transform="translate(0, 0)">
          <rect width="960" height="56" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
          
          <circle cx="36" cy="28" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
          <text x="36" y="32" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

          <!-- Eyebrow Tag Situated ABOVE Title -->
          <g transform="translate(62, 14)">
            <text x="0" y="7" fill="#64748b" font-size="10" font-weight="600" letter-spacing="0.6px">TAGS · #DESIGN #SYSTEM-CORE</text>
            <text x="0" y="26" fill="#0f172a" font-size="15" font-weight="700" letter-spacing="-0.3px">UI/UX 全案重构探讨</text>
          </g>

          <!-- Trailing Real Actions -->
          <g transform="translate(810, 14)">
            <!-- MyMessageJump -->
            <rect width="28" height="28" rx="6" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
            <path d="M14 9l-4 5h8l-4-5z" fill="#64748b"/>
            
            <!-- Thread Search ⌘F -->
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
        <g id="stream-container" transform="translate(110, 76)">
          <!-- Time Separator -->
          <g transform="translate(370, 10)">
            <text x="0" y="0" fill="#94a3b8" font-size="11" font-weight="500" text-anchor="middle">今天 15:10</text>
          </g>

          <!-- User Message -->
          <g id="bubble-user" transform="translate(260, 32)">
            <path d="M 12 0 L 468 0 Q 480 0 480 12 L 480 60 Q 480 72 468 72 L 12 72 Q 0 72 0 60 L 0 12 Q 0 0 12 0 Z" fill="#2563eb"/>
            <text x="20" y="28" fill="#ffffff" font-size="13.5" font-weight="400">优先采用亮色模式，并去除所有堆砌感。</text>
            <text x="20" y="52" fill="#ffffff" font-size="13.5" font-weight="400">我们需要像 Linear 那样纯净克制、细节经得起推敲的桌面级质感。</text>
          </g>

          <!-- Assistant Response -->
          <g id="bubble-assistant" transform="translate(0, 126)">
            <circle cx="16" cy="16" r="15" fill="#f1f5f9" stroke="#e2e8f0" stroke-width="1"/>
            <text x="16" y="20" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">🤖</text>

            <g transform="translate(44, 0)">
              <text x="0" y="14" fill="#0f172a" font-size="13" font-weight="600">Assistant</text>
              <text x="74" y="14" fill="#94a3b8" font-size="11">gemini-3.8-flash · 刚刚</text>

              <text x="0" y="42" fill="#1e293b" font-size="13.5" font-weight="400">完全赞同。我们彻底剥离了冗余的色块与生硬的托架，回归最地道的纯净桌面级设计：</text>

              <g transform="translate(0, 60)">
                <rect width="696" height="74" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
                <line x1="0" y1="0" x2="3" y2="74" stroke="#0f172a" stroke-width="3"/>
                <text x="20" y="28" fill="#0f172a" font-size="12" font-weight="600">💎 设计原则提炼：</text>
                <text x="20" y="48" fill="#475569" font-size="12">1. 严禁无意义的双层拼接盒子；2. 功能按使用频次自然收纳；3. 留白为主，强调字体质感。</text>
              </g>
            </g>
          </g>
        </g>

        <!-- Floating Composer -->
        <g id="floating-composer" transform="translate(110, 610)" filter="url(#floatComposerShadow)">
          <rect width="740" height="92" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>

          <!-- Upper input -->
          <g transform="translate(18, 16)">
            <text x="0" y="17" fill="#94a3b8" font-size="13.5">输入消息，或键入 @ 呼叫员工，# 引用任务...</text>
          </g>

          <!-- Lower Micro-tools -->
          <g transform="translate(16, 52)">
            <rect width="68" height="26" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
            <text x="12" y="17" fill="#64748b" font-size="11">📎 附件</text>

            <g transform="translate(76, 0)">
              <rect width="76" height="26" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
              <text x="10" y="17" fill="#64748b" font-size="11">@ 员工</text>
            </g>

            <g transform="translate(160, 0)">
              <rect width="76" height="26" rx="6" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>
              <text x="10" y="17" fill="#64748b" font-size="11"># 任务</text>
            </g>

            <g transform="translate(244, 4)">
              <circle cx="6" cy="9" r="3" fill="#10b981"/>
              <text x="14" y="12" fill="#94a3b8" font-size="11">gemini-3.8-flash</text>
            </g>

            <g transform="translate(668, -4)">
              <circle cx="16" cy="16" r="16" fill="#0f172a"/>
              <path d="M12 16l8-4-4 8-1.5-2.5-2.5-1.5z" fill="#ffffff"/>
            </g>
          </g>
        </g>

      </g>
    </g>
  </g>
</svg>'''
    return svg

def main():
    svg_content = build_workspace()
    out_dir = "docs/design"
    svg_path = os.path.join(out_dir, "imboss-workspace.svg")
    figcraft_path = os.path.join(out_dir, "imboss-workspace.figcraft")
    preview_path = os.path.join(out_dir, "imboss-workspace-preview.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Generated SVG: {svg_path}")

    # Convert to native FigCraft document
    res = subprocess.run(["figcraft-cli", "convert", svg_path, figcraft_path], capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Master FigCraft Workspace ready: {figcraft_path}")
    else:
        print(f"Error converting: {res.stderr}")

    subprocess.run(["figcraft-cli", "render", "--out", preview_path, figcraft_path])
    print(f"Preview updated: {preview_path}")

if __name__ == "__main__":
    main()
