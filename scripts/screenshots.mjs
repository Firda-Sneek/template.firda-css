// Screenshots van demo/index.html: licht/donker, smal (390px) en breed (1280px).
// Gebruik: node scripts/screenshots.mjs  (vereist playwright-core of playwright en Chrome/Chromium)
// CHROME=/pad/naar/chrome om een eigen browser te kiezen.
import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
let pw;
try { pw = require("playwright"); } catch { pw = require("playwright-core"); }
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const url = pathToFileURL(path.join(root, "demo/index.html")).href;
const browser = await pw.chromium.launch({ executablePath: process.env.CHROME || undefined });
for (const [naam, width, scheme] of [
  ["licht-breed", 1280, "light"], ["donker-breed", 1280, "dark"],
  ["licht-smal", 390, "light"], ["donker-smal", 390, "dark"],
]) {
  const page = await browser.newPage({ viewport: { width, height: 900 }, colorScheme: scheme, deviceScaleFactor: 1 });
  await page.goto(url);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(root, `screenshots/demo-${naam}.png`), fullPage: true });
  await page.close();
}
await browser.close();
