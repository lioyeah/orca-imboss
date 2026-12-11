import { mkdir } from "node:fs/promises";
import { join } from "node:path";
import { launchApp } from "../../tests/e2e/helpers/app";
import {
  createChat,
  appendMessage,
  createEmployee,
  ASSISTANT_ID,
} from "../../tests/e2e/helpers/fixtures";

async function main() {
  const screenshotsDir = join(process.cwd(), "docs", "design", "screenshots");
  await mkdir(screenshotsDir, { recursive: true });

  console.log("Launching real imboss Electron application...");
  const app = await launchApp({ locale: "zh-CN" });
  const { window } = app;

  try {
    // Set a consistent viewport
    await window.setViewportSize({ width: 1280, height: 800 });
    await window.waitForTimeout(1000);

    // 1. Seed sample chat
    console.log("Seeding realistic sample data...");
    const chatId = await createChat(window, "UI/UX 设计全案升级讨论");
    await appendMessage(
      window,
      chatId,
      null, // Boss
      "我们需要对 imboss 的界面和交互体验进行全面优化。整体设计方案准备在 FigCraft 中先做推演与原型定稿，然后再实现。"
    );
    await appendMessage(
      window,
      chatId,
      ASSISTANT_ID,
      "收到！这是一个非常理想的协作流程。设计先行可以让我们在 FigCraft 画布中完整推演不同信息层级、列表密度以及状态分支。\n\n我已从代码库中捕获了真实运行环境的各个界面状态，接下来我们即可按模块逐层展开重构。"
    );

    // Seed custom employee
    await createEmployee(window, "全栈架构顾问", "Tech Lead / Systems Architect");

    // Click on chats module
    const nav = window.getByRole("navigation", { name: "Modules" });
    const chatBtn = nav.locator("button").first();
    await chatBtn.click();
    await window.waitForTimeout(1000);

    // Click on the conversation to load the thread
    const chatItem = window.locator(".imb-chat-card, .imb-list-row, [role='listitem']").first();
    if (await chatItem.isVisible()) {
      await chatItem.click();
      await window.waitForTimeout(1000);
    }

    // Capture 1: Chat Module
    const pathChat = join(screenshotsDir, "01-chat-module.png");
    await window.screenshot({ path: pathChat });
    console.log(`Captured: ${pathChat}`);

    // Capture 2: Employee Workspace
    const empBtn = nav.locator("button").nth(1);
    await empBtn.click();
    await window.waitForTimeout(1200);

    const pathEmp = join(screenshotsDir, "02-employee-detail.png");
    await window.screenshot({ path: pathEmp });
    console.log(`Captured: ${pathEmp}`);

    // Capture 3: Scheduled Tasks
    const cronBtn = nav.locator("button").nth(2);
    await cronBtn.click();
    await window.waitForTimeout(1000);

    const pathCron = join(screenshotsDir, "03-scheduled-tasks.png");
    await window.screenshot({ path: pathCron });
    console.log(`Captured: ${pathCron}`);

    // Capture 4: Settings
    const settingsBtn = nav.locator("button[aria-label*='设置'], button[aria-label*='Settings'], button:has-text('设置'), button:has-text('Settings')").first();
    if (await settingsBtn.isVisible()) {
      await settingsBtn.click();
    } else {
      // Click bottom button
      const allButtons = await nav.locator("button").all();
      if (allButtons.length > 0) {
        await allButtons[allButtons.length - 1].click();
      }
    }
    await window.waitForTimeout(1000);

    const pathSettings = join(screenshotsDir, "04-settings.png");
    await window.screenshot({ path: pathSettings });
    console.log(`Captured: ${pathSettings}`);

    console.log("All real screen captures completed successfully!");
  } finally {
    await app.close();
  }
}

main().catch((err) => {
  console.error("Error capturing screens:", err);
  process.exit(1);
});
