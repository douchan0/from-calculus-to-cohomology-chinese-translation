"use strict";

const guide = "00_导读与阅读指南.md";
const article = document.querySelector("article");
const chapterLinks = document.querySelector("#chapter-links");
const sections = document.querySelector("#sections");
const sectionLinks = document.querySelector("#section-links");
const pageLinks = document.querySelector("#page-links");

function renderMath(tex, displayMode) {
  return window.katex.renderToString(tex, { displayMode, throwOnError: false });
}

function inlineMath(state, silent) {
  if (state.src[state.pos] !== "$") return false;
  const match = /^\$((?:\\.|[^$\\\n])+?)\$/.exec(state.src.slice(state.pos, state.posMax));
  if (!match || !match[1].trim()) return false;
  if (!silent) state.push("math_inline", "", 0).content = match[1];
  state.pos += match[0].length;
  return true;
}

function displayMath(state, startLine, endLine, silent) {
  const start = state.bMarks[startLine] + state.tShift[startLine];
  const firstLine = state.src.slice(start, state.eMarks[startLine]).trimEnd();
  if (!firstLine.startsWith("$$")) return false;

  let line = firstLine.slice(2);
  let nextLine = startLine + 1;
  const lines = [];
  while (!line.endsWith("$$")) {
    if (nextLine >= endLine) return false;
    lines.push(line);
    const lineStart = state.bMarks[nextLine] + state.tShift[nextLine];
    line = state.src.slice(lineStart, state.eMarks[nextLine]).trimEnd();
    nextLine += 1;
  }
  lines.push(line.slice(0, -2));
  if (silent) return true;
  const token = state.push("math_block", "", 0);
  token.content = lines.join("\n").trim();
  token.map = [startLine, nextLine];
  state.line = nextLine;
  return true;
}

const markdown = window.markdownit();
markdown.inline.ruler.before("escape", "math_inline", inlineMath);
markdown.block.ruler.after("fence", "math_block", displayMath, {
  alt: ["paragraph", "reference", "blockquote", "list"],
});
markdown.renderer.rules.math_inline = (tokens, index) => renderMath(tokens[index].content, false);
markdown.renderer.rules.math_block = (tokens, index) => renderMath(tokens[index].content, true) + "\n";

async function readMarkdown(file) {
  const response = await fetch(encodeURIComponent(file));
  if (!response.ok) throw new Error(`无法读取 ${file}`);
  return response.text();
}

function readChapterList(guideHtml) {
  const guideDocument = new DOMParser().parseFromString(guideHtml, "text/html");
  return [...guideDocument.querySelectorAll("table td:first-child a[href$='.md']")].map((link) => ({
    file: decodeURIComponent(link.getAttribute("href")),
    title: link.closest("tr").cells[1].textContent.trim(),
  }));
}

function chapterHref(file, hash = "") {
  return `?chapter=${encodeURIComponent(file)}${hash}`;
}

function appendLink(container, label, href) {
  const link = document.createElement("a");
  link.href = href;
  link.textContent = label;
  container.append(link);
  return link;
}

function addSectionLinks() {
  const used = new Set();
  for (const heading of article.querySelectorAll("h2, h3")) {
    const copy = heading.cloneNode(true);
    for (const math of copy.querySelectorAll(".katex")) math.remove();
    const label = copy.textContent.trim();
    const slug = label.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "-").replace(/(^-|-$)/g, "") || "小节";
    let id = slug;
    for (let count = 2; used.has(id); count += 1) id = `${slug}-${count}`;
    used.add(id);
    heading.id = id;
    const link = appendLink(sectionLinks, label || "小节", `#${encodeURIComponent(id)}`);
    if (heading.tagName === "H3") link.classList.add("subsection");
  }
  sections.hidden = used.size === 0;
}

function setUpContent(chapters, current) {
  const files = new Set(chapters.map(({ file }) => file));
  for (const link of article.querySelectorAll("a[href]")) {
    const [path, hash] = link.getAttribute("href").split("#", 2);
    const file = decodeURI(path);
    if (files.has(file)) link.href = chapterHref(file, hash ? `#${hash}` : "");
  }
  for (const table of article.querySelectorAll("table")) {
    const wrapper = document.createElement("div");
    wrapper.className = "table-scroll";
    wrapper.tabIndex = 0;
    wrapper.setAttribute("role", "region");
    wrapper.setAttribute("aria-label", "可横向滚动的表格");
    table.before(wrapper);
    wrapper.append(table);
  }
  for (const image of article.querySelectorAll("img")) image.loading = "lazy";
  addSectionLinks();

  for (const [offset, label] of [[-1, "上一篇"], [1, "下一篇"]]) {
    const neighbor = chapters[current + offset];
    if (neighbor) appendLink(pageLinks, `${label} · ${neighbor.title}`, chapterHref(neighbor.file));
  }
}

async function showChapter() {
  if (location.protocol === "file:") {
    article.textContent = "请从本地 HTTP 服务打开。进入 reading 目录，运行 npm ci 和 npm start。";
    return;
  }
  const guideHtml = markdown.render(await readMarkdown(guide));
  const chapters = readChapterList(guideHtml);
  const requested = new URLSearchParams(location.search).get("chapter") ?? guide;
  const current = chapters.findIndex(({ file }) => file === requested);
  const menu = document.querySelector("#chapters");
  menu.open = matchMedia("(min-width: 741px)").matches;
  for (const [index, chapter] of chapters.entries()) {
    const link = appendLink(chapterLinks, chapter.title, chapterHref(chapter.file));
    if (index === current) link.setAttribute("aria-current", "page");
  }
  if (current === -1) {
    article.textContent = "未找到这篇章节。请从全书目录选择。";
    return;
  }
  article.innerHTML = requested === guide ? guideHtml : markdown.render(await readMarkdown(requested));
  document.title = `${article.querySelector("h1").textContent} · 从微积分到上同调`;
  setUpContent(chapters, current);
  if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
}

showChapter().catch((error) => {
  article.textContent = `章节加载失败。 ${error.message}`;
});
