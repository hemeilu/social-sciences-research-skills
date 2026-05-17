# nature-citation

社会科学文献引用技能，将手稿文本或独立论点转化为带 SSCI/CSSCI 索引分级的引用导出文件。

本技能支持中英文双语。接受中文手稿或引用请求（如「分段引用」「SSCI引用」「CSSCI文献」
「社会科学引用」「补引用」「支撑文献」「导出 Zotero」），以英文社科概念检索，
默认返回中文审阅笔记。

## 核心功能

- 将文本自动切分为可引用段落 (S001, S002, ...)
- 为每个段落检索 SSCI / CSSCI 候选文献
- 按照保守支撑等级评估每篇论文（强支撑 / 部分支撑 / 背景支撑 / 不建议引用）
- 标注每篇文献的索引级别（SSCI / A&HCI / Scopus Q1 / CSSCI / 北大核心 / 需核验）
- 导出一个参考文献管理器导入文件（`.enw` / `.ris` / `.rdf`）
- 可选生成 HTML 交互式引用浏览器

## 数据来源

按优先级排列：

1. **CrossRef** — 主要来源，DOI 查询和期刊元数据
2. **Semantic Scholar** — `fieldsOfStudy` 学科过滤
3. **Web of Science** — SSCI/A&HCI 索引核验
4. **Scopus** — Q1/Q2 级别核验
5. **SSRN** — 社科预印本和工作论文
6. **Google Scholar** — 末选发现工具

## 文献综述八分类

当用户请求文献综述时，输出必须包含全部八个类别：

| 类别 | 说明 |
|------|------|
| 经典理论文献 | 奠基性论文/著作 |
| 近五年研究 | 2020 年至今 |
| 国内研究 | 中文或基于中国的研究（CSSCI 来源） |
| 国外研究 | 非中文研究（SSCI 来源） |
| 理论研究 | 概念/形式模型构建 |
| 实证研究 | 数据、实验或准实验 |
| 争议与不足 | 矛盾发现、方法论争论 |
| 未来研究方向 | 文献自身指出的缺口 |

## 用法

```bash
# 分段引用检索
python scripts/nature_citation.py \
  --text "PASTE TEXT HERE" \
  --scope ssci \
  --outdir /tmp/social-citation \
  --format enw \
  --with-artifacts

# 常用参数
# --scope ssci          SSCI 期刊范围
# --scope cssci         CSSCI 中文期刊范围
# --scope top           各学科顶刊
# --from-year 2019      限定起始年份
# --per-segment 3       每段保留候选数
# --batch-size 10       长文批处理
```

## 核验规则

- SSCI 收录状态以 Clarivate Master Journal List 为准
- CSSCI 收录状态以南京大学评价中心最新目录为准
- 无法确认时必须标注「需核验」
- **禁止虚构**：不得捏造作者、标题、卷期、页码、DOI、出版社或出版年份

## 目录结构

- `SKILL.md`: 完整技能指令（Claude 读取）
- `references/journal-scope.md`: SSCI/CSSCI 期刊白名单 + 出版社白名单
- `references/search-strategy.md`: 社科 claim 解析 + 支撑等级 + 检索策略
- `references/ris-endnote.md`: RIS/ENW/Zotero RDF 导出格式说明
- `scripts/nature_citation.py`: 本地 CLI 工具（分段、检索、导出、HTML 生成）
