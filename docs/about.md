---
title: 关于本书
hide:
  - toc
---

# 关于本书

<div class="chap-en">About This Book</div>

《深入浅出 SQL》（Head First SQL，Lynn Beighley 著）的中文译注。本站把逐章翻译的 Markdown 组织成一本可在浏览器里连续阅读的电子书：统一的排版、可检索的全文与按章编排的目录。

## 体例

- 译文尽量忠实于原文，专业术语首次出现时以「中文（English）」标注，其后统一使用中文；SQL 关键字、表名、列名、变量名保留原文。
- 原书穿插在正文中的小练习（如 Sharpen your pencil）与自测栏目完整保留并翻译。
- 十二章分为四卷，按卷编排。原文以图片 PDF 呈现，正文经 OCR 对照页面图校对；原书的照片、漫画不逐幅收入，漫画对白与图中数据已译入正文或重排为表格；SQL 用可复制代码块呈现。
- 术语集中在附录的[术语表](glossary.md)，按英文条目排序。

## 技术实现

- 源文件：根目录下的 <code>cN.md</code>。
- 构建：<code>scripts/build_site.py</code> 生成章节页、目录、术语表与导航，MkDocs + Material 渲染。
- 部署：GitHub Actions 构建并发布到 GitHub Pages（见 <code>.github/workflows/deploy.yml</code>）。

本书译文仅供学习交流，不得用于商业用途。
