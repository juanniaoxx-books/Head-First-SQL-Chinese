# 深入浅出 SQL

**Head First SQL** · Lynn Beighley · O’Reilly, 2007 · 中文译注

> 一本把数据库和 SQL 讲成课堂对话的入门书：从「表是什么」到 SELECT、UPDATE、多表连接、子查询与事务，穿插大量短文、小练习与问答。

## 收录范围

- **第 1–12 章全译**，分为四卷：数据、检索与修改；表设计与查询进阶；多表设计与高级查询；数据库管理与安全。原文的栏目、小练习、答案与 Q&A 完整保留。
- 原书是图片 PDF，正文经 OCR 识别后逐页对照页面图校对重排；原书代码与数据表用可复制的 SQL 代码块、Markdown 表格呈现。
- 原书的照片、漫画与插图未作为位图收入；漫画对白、图中的表与批注已按 OCR/页面图译成文字。
- 原书的 Intro 前言与三个附录（Leftovers、MySQL 安装、Tools roundup）此次未收录。

## 排版约定

- 章节标题、主要小节用 `##`；没有 1.1 式编号。
- SQL 用 `sql` 代码块；查询输出用 `text` 或 Markdown 表。
- 原文中 OCR 错字已据页面图修正；原书自身的数据不一致通常照录，不擅改。
- 术语表在附录 `glossary`。

## 完成情况

| 章节 | 状态 |
| --- | --- |
| 第 1 章 数据和表 | 已译完（p35–86） |
| 第 2 章 SELECT 语句 | 已译完（p87–151） |
| 第 3 章 DELETE 与 UPDATE | 已译完（p152–191） |
| 第 4 章 聪明的表设计 | 已译完（p192–228） |
| 第 5 章 ALTER | 已译完（p229–265） |
| 第 6 章 高级 SELECT | 已译完（p266–311） |
| 第 7 章 多表数据库设计 | 已译完（p312–373） |
| 第 8 章 连接与多表操作 | 已译完（p374–409） |
| 第 9 章 子查询 | 已译完（p410–447） |
| 第 10 章 外连接、自连接与并集 | 已译完（p448–485） |
| 第 11 章 约束、视图与事务 | 已译完（p486–523） |
| 第 12 章 安全性 | 已译完（p524–555） |

全书 12 章、约 10.5 万汉字、566 个 SQL 代码块、281 张表格。

## 本地预览

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/mkdocs build --strict
python scripts/check_links.py
```

## 目录结构

```text
book.yml           章与站的配置（十二章平铺）
c1.md … c12.md     章节源文件（原文页标保留为 <!-- pNN -->）
work/              OCR 原文、页面图、分片与翻译进度（不入库）
scripts/           抽取、OCR、切分、构建、链接检查
docs/              MkDocs 源与 assets
data/glossary.tsv  术语表
```
