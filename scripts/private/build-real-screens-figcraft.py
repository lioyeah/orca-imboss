#!/usr/bin/env python3
"""
Embed real client screenshots into a structured, annotated FigCraft workspace canvas.
"""

import os
import base64
import subprocess

def encode_img(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")

def build_svg():
    screens_dir = "docs/design/screenshots"
    img1 = encode_img(os.path.join(screens_dir, "01-chat-module.png"))
    img2 = encode_img(os.path.join(screens_dir, "02-employee-detail.png"))
    img3 = encode_img(os.path.join(screens_dir, "03-scheduled-tasks.png"))
    img4 = encode_img(os.path.join(screens_dir, "04-settings.png"))

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2800 1960" width="2800" height="1960" style="background:#0f1013; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="16" stdDeviation="32" flood-color="#000000" flood-opacity="0.6"/>
      <feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#000000" flood-opacity="0.3"/>
    </filter>
  </defs>

  <!-- MASTER CANVAS HEADER -->
  <g transform="translate(60, 48)">
    <text x="0" y="24" fill="#ffffff" font-size="28" font-weight="700" letter-spacing="-0.5px">imboss 实机真实界面全集 (Real Client UI Surface)</text>
    <text x="0" y="52" fill="#8e8e98" font-size="14">直接从真实运行的 Electron 客户端截取 · 包含全套组件、字体、间距与实际渲染状态 · 用于 FigCraft 原型重构与深度优化</text>
  </g>

  <!-- SCREEN 1: CHAT MODULE -->
  <g id="screen-chat" transform="translate(60, 130)">
    <!-- Header Badge -->
    <rect width="260" height="32" rx="6" fill="#2563eb" opacity="0.15"/>
    <text x="14" y="21" fill="#60a5fa" font-size="13" font-weight="600">01 · 主会话流 (Chat Module)</text>
    <text x="280" y="21" fill="#71717a" font-size="12">1280 × 800 · 消息气泡 / Composer / @员工 / #任务 / 标签</text>
    
    <!-- Screenshot Window Frame -->
    <g transform="translate(0, 44)" filter="url(#shadow)">
      <rect width="1280" height="800" rx="10" fill="#18181b" stroke="#2e2e38" stroke-width="1.5"/>
      <clipPath id="clip1">
        <rect width="1280" height="800" rx="10"/>
      </clipPath>
      <image href="data:image/png;base64,{img1}" width="1280" height="800" clip-path="url(#clip1)"/>
    </g>
  </g>

  <!-- SCREEN 2: EMPLOYEE WORKSPACE -->
  <g id="screen-employees" transform="translate(1420, 130)">
    <!-- Header Badge -->
    <rect width="280" height="32" rx="6" fill="#10b981" opacity="0.15"/>
    <text x="14" y="21" fill="#34d399" font-size="13" font-weight="600">02 · 数字员工工作台 (Employees)</text>
    <text x="300" y="21" fill="#71717a" font-size="12">1280 × 800 · Executive Badge / 技能卡片 / 任务履历抽屉</text>

    <!-- Screenshot Window Frame -->
    <g transform="translate(0, 44)" filter="url(#shadow)">
      <rect width="1280" height="800" rx="10" fill="#18181b" stroke="#2e2e38" stroke-width="1.5"/>
      <clipPath id="clip2">
        <rect width="1280" height="800" rx="10"/>
      </clipPath>
      <image href="data:image/png;base64,{img2}" width="1280" height="800" clip-path="url(#clip2)"/>
    </g>
  </g>

  <!-- SCREEN 3: SCHEDULED TASKS (CRON) -->
  <g id="screen-cron" transform="translate(60, 1050)">
    <!-- Header Badge -->
    <rect width="260" height="32" rx="6" fill="#f59e0b" opacity="0.15"/>
    <text x="14" y="21" fill="#fbbf24" font-size="13" font-weight="600">03 · 定时自动化调度 (Cron Tasks)</text>
    <text x="280" y="21" fill="#71717a" font-size="12">1280 × 800 · 空状态提示 / 任务流水线触发器</text>

    <!-- Screenshot Window Frame -->
    <g transform="translate(0, 44)" filter="url(#shadow)">
      <rect width="1280" height="800" rx="10" fill="#18181b" stroke="#2e2e38" stroke-width="1.5"/>
      <clipPath id="clip3">
        <rect width="1280" height="800" rx="10"/>
      </clipPath>
      <image href="data:image/png;base64,{img3}" width="1280" height="800" clip-path="url(#clip3)"/>
    </g>
  </g>

  <!-- SCREEN 4: SETTINGS & MODEL PREFERENCES -->
  <g id="screen-settings" transform="translate(1420, 1050)">
    <!-- Header Badge -->
    <rect width="260" height="32" rx="6" fill="#8b5cf6" opacity="0.15"/>
    <text x="14" y="21" fill="#a78bfa" font-size="13" font-weight="600">04 · 系统设置与模型配置 (Settings)</text>
    <text x="280" y="21" fill="#71717a" font-size="12">1280 × 800 · 模型提供商 / 环境变量 / API Key 管理</text>

    <!-- Screenshot Window Frame -->
    <g transform="translate(0, 44)" filter="url(#shadow)">
      <rect width="1280" height="800" rx="10" fill="#18181b" stroke="#2e2e38" stroke-width="1.5"/>
      <clipPath id="clip4">
        <rect width="1280" height="800" rx="10"/>
      </clipPath>
      <image href="data:image/png;base64,{img4}" width="1280" height="800" clip-path="url(#clip4)"/>
    </g>
  </g>
</svg>'''
    return svg

def main():
    svg_content = build_svg()
    out_dir = "docs/design"
    svg_path = os.path.join(out_dir, "imboss-real-client.svg")
    figcraft_path = os.path.join(out_dir, "imboss-real-client.figcraft")
    preview_path = os.path.join(out_dir, "imboss-real-client-preview.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Written SVG: {svg_path}")

    # Convert to figcraft native
    cmd = ["figcraft-cli", "convert", svg_path, figcraft_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Converted to FigCraft: {figcraft_path}")
        info = subprocess.run(["figcraft-cli", "info", figcraft_path], capture_output=True, text=True)
        print(info.stdout)
    else:
        print("Error converting to FigCraft:", res.stderr)

    # Render high-res preview
    render_cmd = ["figcraft-cli", "render", "--out", preview_path, figcraft_path]
    subprocess.run(render_cmd)
    print(f"Rendered Preview: {preview_path}")

if __name__ == "__main__":
    main()
