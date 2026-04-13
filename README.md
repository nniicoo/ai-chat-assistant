# 📚 AI 知识库问答助手

> 上传你的文档，用自然语言提问，AI 从文档中精准找答案并注明来源。

---

## ✨ 项目亮点

| 特性 | 说明 |
|------|------|
| 📂 多文档支持 | 同时上传 PDF / Word / TXT，统一解析 |
| 🔍 智能检索 | BM25 算法找最相关段落，无需向量数据库 |
| 💬 多轮对话 | AI 记住上下文，支持追问和连续对话 |
| 📎 来源引用 | 每条回答都注明来自哪份文档 |
| 🛡️ 容错处理 | 自动跳过损坏页面，支持超大 PDF（300页上限） |
| 🖥️ 开箱即用 | Gradio 界面，本地运行，无需部署服务器 |

---

## 🏗️ 技术架构（RAG 模式）

```
用户上传文档（PDF / DOCX / TXT）
         ↓
  pdfplumber / python-docx 逐页解析（含异常页容错）
         ↓
  文本切片（500字/段，50字重叠，生成器节省内存）
         ↓
  BM25 关键词索引（纯内存，无需向量数据库）
         ↓
  用户提问 → 检索最相关 Top-3 段落
         ↓
  拼入 Prompt → 智谱 GLM-4-Flash API
         ↓
  回答 + 来源标注 → Gradio 6.x 界面展示
```

**RAG（Retrieval-Augmented Generation，检索增强生成）** 是目前企业 AI 落地最主流的方案：
让大模型只基于你提供的文档回答，不胡编乱造，且每条回答可追溯来源。

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/nniicoo/rag-knowledge-base.git
cd rag-knowledge-base
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

**方式 A（推荐）：.env 文件，一次配置永久生效**

在项目根目录新建 `.env` 文件，写入：
```
ZHIPUAI_API_KEY=你的智谱APIKey
```

**方式 B：环境变量（每次重启终端需重新设置）**
```bash
# Windows
set ZHIPUAI_API_KEY=你的APIKey

# macOS / Linux
export ZHIPUAI_API_KEY=你的APIKey
```

> 🔑 智谱 AI 免费注册申请 Key：[https://open.bigmodel.cn](https://open.bigmodel.cn)

### 4. 启动

```bash
python app.py
```

打开浏览器访问 **http://localhost:7860**

---

## 📖 使用方式

1. 点击左侧上传区，添加 PDF / DOCX / TXT 文件（支持同时上传多个）
2. 点击「解析并加入知识库」，等待状态栏显示 ✅ 解析成功
3. 在右侧输入框提问，按 Enter 发送，支持连续追问
4. AI 回答会标注信息来自哪份文档

**示例问答：**
```
用户：这份合同的付款方式是什么？
  AI：根据【合同.pdf】，付款方式为……（来源：合同.pdf）

用户：那违约金怎么计算？
  AI：根据您上传的【合同.pdf】，违约金条款规定……（来源：合同.pdf）
```

---

## 📁 项目结构

```
rag-knowledge-base/
├── app.py            # 主程序：Gradio 界面 + 多轮对话逻辑
├── rag_engine.py     # 核心引擎：文档解析 / 文本切片 / BM25 检索
├── requirements.txt  # Python 依赖列表
├── .env              # API Key 配置（不上传 GitHub）
├── .env.example      # Key 配置模板
├── .gitignore        # 忽略 .env 等敏感文件
└── README.md         # 本文件
```

---

## ⚙️ 依赖说明

| 库 | 用途 |
|----|------|
| `gradio` | Web 界面框架 |
| `zhipuai` | 智谱 GLM 大模型 API |
| `pdfplumber` | PDF 文字提取 |
| `python-docx` | Word 文档解析 |
| `python-dotenv` | 读取 .env 配置文件 |

---

## 🔧 已知限制 & 可扩展方向

**当前限制：**
- PDF 最多处理前 300 页（超出自动截断）
- 纯图片扫描版 PDF 无法提取文字（需 OCR）
- 知识库存在内存中，重启后需重新上传

**可扩展方向：**
- [ ] 接入向量数据库（Chroma / FAISS），提升语义检索精度
- [ ] 支持 OCR，处理扫描版 PDF
- [ ] 支持网页 URL 抓取入库
- [ ] 添加文档管理面板（查看 / 删除已上传文档）
- [ ] 持久化知识库，重启后无需重新上传

---

## 📄 License

MIT License · 欢迎 Fork 和 Star ⭐
"# rag-knowledge-base" 
