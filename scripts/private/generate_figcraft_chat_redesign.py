#!/usr/bin/env python3
"""
Generate high-fidelity FigCraft design for Chat Module Redesign V1 based on user's exact requirements:
1. Left nav icons: larger, refined monochrome / elegant style (no rainbow gaudiness)
2. Chat header tags: small font positioned *above* the conversation title (eyebrow label)
3. Chat stream: balanced responsive margins, content container max-width 780px
4. Floating composer: single-line default input with proper send button, plus an attached
   "half-rounded rectangle" bottom shelf for tools (@ employee, # task, attachments)
"""

import os
import base64
import subprocess

def encode_img(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

def create_redesign_svg():
    baseline_img = encode_img("docs/design/screenshots/01-chat-module.png")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2800 1200" width="2800" height="1200" style="background:#0c0d10; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Shadow for floating windows & cards -->
    <filter id="winShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="20" stdDeviation="40" flood-color="#000000" flood-opacity="0.6"/>
      <feDropShadow dx="0" dy="4" stdDeviation="10" flood-color="#000000" flood-opacity="0.3"/>
    </filter>
    <filter id="floatShadow" x="-8%" y="-15%" width="116%" height="135%">
      <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#000000" flood-opacity="0.45"/>
      <feDropShadow dx="0" dy="2" stdDeviation="5" flood-color="#000000" flood-opacity="0.2"/>
    </filter>
    
    <!-- Gradients -->
    <linearGradient id="userGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2563eb"/>
      <stop offset="100%" stop-color="#1d4ed8"/>
    </linearGradient>
    <linearGradient id="glowBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#3b82f6" stop-opacity="0.4"/>
      <stop offset="50%" stop-color="#60a5fa" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.3"/>
    </linearGradient>
  </defs>

  <!-- ====================================================================== -->
  <!-- TOP CANVAS HEADER -->
  <!-- ====================================================================== -->
  <g transform="translate(60, 40)">
    <text x="0" y="24" fill="#ffffff" font-size="26" font-weight="700" letter-spacing="-0.5px">imboss 对话主界面重构方案 (Chat Redesign V1)</text>
    <text x="0" y="50" fill="#90909c" font-size="14">按您提出的 4 项核心诉求定制：单色大图标导航 · 标签上移置顶 · 响应式阅读流宽 · 悬浮单行输入框+底半圆角工具托架</text>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 1: 当前实机界面 (BASELINE REFERENCE) -->
  <!-- ====================================================================== -->
  <g id="board-baseline" transform="translate(60, 110)">
    <!-- Header Badge -->
    <rect width="180" height="28" rx="6" fill="#3f3f46" opacity="0.3"/>
    <text x="12" y="19" fill="#a1a1aa" font-size="12" font-weight="600">原版实机对照 (Baseline)</text>
    
    <!-- Window with embedded real screenshot -->
    <g transform="translate(0, 38)" filter="url(#winShadow)">
      <rect width="1280" height="800" rx="12" fill="#18181b" stroke="#2e2e38" stroke-width="1.5"/>
      <clipPath id="clipBaseline">
        <rect width="1280" height="800" rx="12"/>
      </clipPath>
      <image href="data:image/png;base64,{baseline_img}" width="1280" height="800" clip-path="url(#clipBaseline)"/>
    </g>
  </g>

  <!-- ====================================================================== -->
  <!-- BOARD 2: 全新优化方案 (NEW REDESIGN V1) -->
  <!-- ====================================================================== -->
  <g id="board-redesign" transform="translate(1420, 110)">
    <!-- Header Badge -->
    <rect width="220" height="28" rx="6" fill="#2563eb" opacity="0.2"/>
    <text x="12" y="19" fill="#60a5fa" font-size="12" font-weight="600">优化方案 V1 (New Proposal)</text>

    <!-- Main Window Frame (1280 x 800) -->
    <g id="redesign-window" transform="translate(0, 38)" filter="url(#winShadow)">
      <!-- Window Background -->
      <rect width="1280" height="800" rx="12" fill="#121316" stroke="#26272e" stroke-width="1.2"/>

      <!-- Window Titlebar / Traffic lights -->
      <g transform="translate(18, 16)">
        <circle cx="0" cy="0" r="5" fill="#ff5f57"/>
        <circle cx="16" cy="0" r="5" fill="#febc2e"/>
        <circle cx="32" cy="0" r="5" fill="#28c840"/>
      </g>
      <text x="640" y="20" fill="#666672" font-size="11" font-weight="500" text-anchor="middle">imboss — UI/UX Redesign</text>

      <!-- ==================================================================== -->
      <!-- 1. LEFT TOOLBAR: LARGER MONOCHROME ICONS (NO RAINBOW) -->
      <!-- ==================================================================== -->
      <g id="col-navbar" transform="translate(0, 38)">
        <!-- Nav bar track: 62px width for comfortable larger touch/click targets -->
        <rect width="62" height="762" fill="#0d0e11" stroke="#1f2026" stroke-width="1"/>
        
        <!-- App Logo (Monochrome minimal ring) -->
        <g transform="translate(16, 16)">
          <circle cx="15" cy="15" r="14" fill="#1a1b22" stroke="#333542" stroke-width="1.2"/>
          <circle cx="15" cy="15" r="6" fill="#ffffff" opacity="0.9"/>
        </g>

        <!-- Divider -->
        <line x1="14" y1="62" x2="48" y2="62" stroke="#1c1d24" stroke-width="1"/>

        <!-- Nav Item 1: Chat (Active) - Sleek monochrome with crisp high-contrast icon -->
        <g transform="translate(9, 74)">
          <rect width="44" height="44" rx="10" fill="#1f212a" stroke="#383b4a" stroke-width="1"/>
          <!-- Active bar indicator on the left -->
          <rect x="-9" y="12" width="3" height="20" rx="1.5" fill="#3b82f6"/>
          <!-- Chat Icon (Clean 20px) -->
          <path d="M14 14h16c1.1 0 2 .9 2 2v10c0 1.1-.9 2-2 2h-9l-5 4v-4h-2c-1.1 0-2-.9-2-2V16c0-1.1.9-2 2-2z" fill="#ffffff" opacity="0.95"/>
        </g>

        <!-- Nav Item 2: Employees (Inactive Monochrome) -->
        <g transform="translate(9, 130)" opacity="0.5">
          <rect width="44" height="44" rx="10" fill="transparent"/>
          <!-- Employee / People Icon (20px) -->
          <path d="M22 14a4 4 0 100 8 4 4 0 000-8zm-8 16c0-3.3 3.6-6 8-6s8 2.7 8 6v1H14v-1z" fill="#ffffff"/>
        </g>

        <!-- Nav Item 3: Scheduled Tasks (Inactive Monochrome) -->
        <g transform="translate(9, 186)" opacity="0.5">
          <rect width="44" height="44" rx="10" fill="transparent"/>
          <!-- Clock / Cron Icon (20px) -->
          <circle cx="22" cy="22" r="9" fill="none" stroke="#ffffff" stroke-width="1.8"/>
          <path d="M22 17v5l3.5 2" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
        </g>

        <!-- Nav Item 4: Bottom Settings (Monochrome) -->
        <g transform="translate(9, 698)" opacity="0.55">
          <rect width="44" height="44" rx="10" fill="transparent"/>
          <!-- Gear / Settings Icon (20px) -->
          <circle cx="22" cy="22" r="5" fill="none" stroke="#ffffff" stroke-width="1.8"/>
          <path d="M22 12v2m0 16v2m-10-10h2m16 0h2m-3-7l-1.5 1.5m-11 11l-1.5 1.5m0-14l1.5 1.5m11 11l1.5 1.5" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
        </g>
      </g>

      <!-- ==================================================================== -->
      <!-- 2. MIDDLE LIST PANE (Chats List) -->
      <!-- ==================================================================== -->
      <g id="col-listpane" transform="translate(62, 38)">
        <rect width="260" height="762" fill="#141519" stroke="#1f2026" stroke-width="1"/>
        
        <!-- Header -->
        <text x="18" y="32" fill="#f4f4f6" font-size="16" font-weight="700">对话</text>
        <!-- New chat icon -->
        <g transform="translate(216, 16)">
          <rect width="28" height="28" rx="7" fill="#1e1f26" stroke="#2e2f3b" stroke-width="1"/>
          <path d="M14 8v12M8 14h12" stroke="#e2e8f0" stroke-width="1.6" stroke-linecap="round"/>
        </g>

        <!-- Search Bar -->
        <g transform="translate(14, 52)">
          <rect width="232" height="32" rx="8" fill="#1b1c22" stroke="#262732" stroke-width="1"/>
          <text x="12" y="21" fill="#666775" font-size="12">搜索对话...</text>
          <rect x="194" y="7" width="28" height="18" rx="4" fill="#24252e"/>
          <text x="208" y="19" fill="#7d7e8e" font-size="10" text-anchor="middle">⌘K</text>
        </g>

        <!-- Chat List Item (Selected) -->
        <g transform="translate(10, 94)">
          <rect width="240" height="64" rx="10" fill="#1b1e2a" stroke="#2e354d" stroke-width="1"/>
          <!-- Status avatar -->
          <circle cx="26" cy="32" r="14" fill="#282c3c"/>
          <text x="26" y="36" fill="#60a5fa" font-size="11" font-weight="700" text-anchor="middle">UI</text>
          <text x="48" y="26" fill="#ffffff" font-size="13" font-weight="600">UI/UX 设计全案升级</text>
          <text x="48" y="44" fill="#717182" font-size="11">我们需要对 imboss 的界面...</text>
          <text x="228" y="24" fill="#525260" font-size="10" text-anchor="end">14:52</text>
        </g>
      </g>

      <!-- ==================================================================== -->
      <!-- 3. MAIN CHAT STAGE -->
      <!-- ==================================================================== -->
      <g id="col-stage" transform="translate(322, 38)">
        <rect width="958" height="762" fill="#111215"/>

        
        <!-- REQUIREMENT 2: TAG PLACED *ABOVE* CONVERSATION TITLE -->
        
        <g id="stage-header" transform="translate(0, 0)">
          <rect width="958" height="58" fill="#141519" stroke="#1f2026" stroke-width="1"/>
          
          <!-- Eyebrow Tag Label (small font, sitting above the title) -->
          <g transform="translate(32, 18)">
            <!-- Dot indicator -->
            <circle cx="4" cy="4" r="3" fill="#3b82f6"/>
            <!-- Tag text -->
            <text x="12" y="7" fill="#60a5fa" font-size="10" font-weight="700" letter-spacing="0.5px">TASK · #DESIGN-SPRINT</text>
          </g>

          <!-- Main Conversation Title below the tag -->
          <text x="32" y="42" fill="#f8fafc" font-size="15" font-weight="700">UI/UX 设计全案升级讨论</text>

          <!-- Top-Right Actions -->
          <g transform="translate(884, 16)">
            <rect width="28" height="28" rx="6" fill="#1a1b22" stroke="#272834" stroke-width="1"/>
            <circle cx="14" cy="14" r="4.5" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
          </g>
          <g transform="translate(918, 16)">
            <rect width="28" height="28" rx="6" fill="#1a1b22" stroke="#272834" stroke-width="1"/>
            <path d="M14 9v10M9 14h10" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/>
          </g>
        </g>

        
        <!-- REQUIREMENT 3: RESPONSIVE CENTERED READING CONTAINER (MAX 780px) -->
        
        <!-- Centered Container at x=89 (780px width inside 958px stage) -->
        <g id="message-stream-container" transform="translate(89, 78)">
          
          <!-- User Message Bubble (Right-aligned inside the 780px column) -->
          <g transform="translate(240, 16)">
            <rect width="540" height="74" rx="14" fill="url(#userGrad)" filter="url(#floatShadow)"/>
            <text x="20" y="28" fill="#ffffff" font-size="13" font-weight="400">我们需要对 imboss 的界面和交互体验进行全面优化。</text>
            <text x="20" y="50" fill="#ffffff" font-size="13" font-weight="400">整体设计方案准备在 FigCraft 中先做推演与原型定稿，然后再实现。</text>
          </g>

          <!-- Assistant Response (Left-aligned, spacious & readable) -->
          <g transform="translate(0, 114)">
            <!-- Avatar -->
            <circle cx="18" cy="18" r="16" fill="#1e2230" stroke="#2c3349" stroke-width="1.2"/>
            <text x="18" y="22" fill="#60a5fa" font-size="12" font-weight="700" text-anchor="middle">AI</text>

            <!-- Card Content Box (Width 730) -->
            <g transform="translate(48, 0)">
              <rect width="732" height="186" rx="14" fill="#16171d" stroke="#242632" stroke-width="1"/>
              
              <text x="24" y="32" fill="#f8fafc" font-size="14" font-weight="700">收到！这是一个非常理想的协作流程。</text>
              <text x="24" y="58" fill="#a1a1b2" font-size="13">设计先行可以让我们在 FigCraft 画布中完整推演不同信息层级、列表密度以及状态分支。</text>
              
              <!-- Markdown Code / Callout Quote Box -->
              <rect x="24" y="78" width="684" height="84" rx="8" fill="#0d0e12" stroke="#1f212c" stroke-width="1"/>
              <line x1="24" y1="78" x2="24" y2="162" stroke="#3b82f6" stroke-width="4"/>
              <text x="44" y="104" fill="#38bdf8" font-size="12" font-weight="600">💡 4 项重点改进已被纳入本次重构：</text>
              <text x="44" y="126" fill="#94a3b8" font-size="12">• 侧栏导航：纯色极简大图标，消除花哨彩虹色</text>
              <text x="44" y="146" fill="#94a3b8" font-size="12">• 悬浮单行输入框 + 下挂半圆角快捷工具托架</text>
            </g>
          </g>
        </g>

        
        <!-- REQUIREMENT 4: FLOATING SINGLE-LINE COMPOSER + HALF-ROUNDED TOOL SHELF -->
        
        <!-- Floating Composer Dock (Centered at x=89, width 780px, sitting off-bottom) -->
        <g id="floating-composer-unit" transform="translate(89, 580)" filter="url(#floatShadow)">
          
          <!-- PART A: PRIMARY SINGLE-LINE INPUT BOX -->
          <!-- Top half: rounded top corners (rx=14, but bottom is flat to connect with shelf) -->
          <g id="composer-primary-input">
            <path d="M 0 14 Q 0 0 14 0 L 766 0 Q 780 0 780 14 L 780 48 L 0 48 Z" fill="#181a22" stroke="#2f3344" stroke-width="1.2"/>
            
            <!-- Input text placeholder (single-line compact) -->
            <text x="20" y="30" fill="#686b7c" font-size="13">给数字员工发送指令或输入消息...（按 Enter 发送）</text>

            <!-- Inline Send Button (Crisp right-aligned) -->
            <g transform="translate(738, 10)">
              <rect width="28" height="28" rx="8" fill="#2563eb"/>
              <!-- Send Arrow Icon -->
              <path d="M9 14l10-4-4 10-2-4-4-2z" fill="#ffffff"/>
            </g>
          </g>

          <!-- PART B: SUBORDINATE HALF-ROUNDED TOOL SHELF ("一半的圆角矩形") -->
          <!-- Bottom half: flat top, rounded bottom corners (rx=14) -->
          <g id="composer-tool-shelf" transform="translate(0, 48)">
            <path d="M 0 0 L 780 0 L 780 26 Q 780 40 766 40 L 14 40 Q 0 40 0 26 Z" fill="#13141a" stroke="#252836" stroke-width="1.2"/>
            <!-- Top subtle separator line -->
            <line x1="0" y1="0" x2="780" y2="0" stroke="#232635" stroke-width="1"/>

            <!-- Tool Button 1: @ Mention Employee -->
            <g transform="translate(14, 8)">
              <rect width="84" height="24" rx="6" fill="#1c1e28" stroke="#282c3c" stroke-width="1"/>
              <text x="10" y="16" fill="#60a5fa" font-size="11" font-weight="700">@</text>
              <text x="24" y="16" fill="#94a3b8" font-size="11">数字员工</text>
            </g>

            <!-- Tool Button 2: # Reference Task -->
            <g transform="translate(104, 8)">
              <rect width="72" height="24" rx="6" fill="#1c1e28" stroke="#282c3c" stroke-width="1"/>
              <text x="10" y="16" fill="#34d399" font-size="11" font-weight="700">#</text>
              <text x="24" y="16" fill="#94a3b8" font-size="11">任务</text>
            </g>

            <!-- Tool Button 3: Attach File -->
            <g transform="translate(182, 8)">
              <rect width="68" height="24" rx="6" fill="#1c1e28" stroke="#282c3c" stroke-width="1"/>
              <text x="10" y="16" fill="#a78bfa" font-size="11">📎</text>
              <text x="26" y="16" fill="#94a3b8" font-size="11">附件</text>
            </g>

            <!-- Right: Model Badge & Token hint -->
            <g transform="translate(630, 8)">
              <rect width="136" height="24" rx="6" fill="#1a1c26"/>
              <circle cx="12" cy="12" r="3.5" fill="#10b981"/>
              <text x="22" y="16" fill="#717182" font-size="10">gemini-3.8-flash</text>
            </g>
          </g>

        </g>
      </g>
    </g>
  </g>
</svg>'''

def main():
    svg_content = create_redesign_svg()
    out_dir = "docs/design"
    svg_path = os.path.join(out_dir, "chat-redesign.svg")
    figcraft_path = os.path.join(out_dir, "chat-redesign.figcraft")
    preview_path = os.path.join(out_dir, "chat-redesign-preview.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Generated SVG: {svg_path}")

    # Convert to FigCraft native format
    res = subprocess.run(["figcraft-cli", "convert", svg_path, figcraft_path], capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Successfully converted to FigCraft: {figcraft_path}")
    else:
        print(f"Error converting: {res.stderr}")

    # Render PNG preview
    render_res = subprocess.run(["figcraft-cli", "render", "--out", preview_path, figcraft_path], capture_output=True, text=True)
    if render_res.returncode == 0:
        print(f"Rendered high-res preview: {preview_path}")
    else:
        print(f"Error rendering preview: {render_res.stderr}")

if __name__ == "__main__":
    main()
