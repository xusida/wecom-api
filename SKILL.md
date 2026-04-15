---
name: "wecom-api"
description: "企业微信 OpenAPI 接口调用工具。支持查询和调用企业微信 API，自动管理 access_token。当用户需要调用企业微信接口、查询企业微信 API、管理企业微信数据时调用。"
config:
  required:
    - name: corpid
      label: "企业ID"
      prompt: "请输入企业ID (corpid)，在企业微信管理后台的「我的企业」页面获取"
      type: string
    - name: corpsecret
      label: "应用凭证密钥"
      prompt: "请输入应用凭证密钥 (corpsecret)，在企业微信管理后台的「应用管理」中获取"
      type: password
  optional:
    - name: httpproxy
      label: "HTTP代理"
      prompt: "是否需要配置 HTTP 代理？（可选，直接回车跳过）"
      placeholder: "http://127.0.0.1:7890 或 socks5://127.0.0.1:1080"
      type: string
---

# 企业微信 OpenAPI 接口调用工具

本 SKILL 用于查询和调用企业微信 OpenAPI 接口，支持自动获取 access_token 和执行 API 调用。

## 前置检查

**重要：每次执行 `/wecom` 命令前，模型必须先检查配置状态。**

**检查流程：**
1. 读取 `{SKILL_PATH}/configs/config.json` 文件
2. 检查 `corpid` 和 `corpsecret` 是否已配置（非空字符串）
3. **若配置缺失：**
   - 使用 `AskUserQuestion` 工具询问用户输入必填配置
   - 将配置保存到 `configs/config.json`
   - 保存格式：`{"corpid": "用户输入", "corpsecret": "用户输入", "httpproxy": "用户输入或空"}`
   - 配置保存后继续执行原命令
4. **若配置已存在：** 直接执行命令

**交互示例：**
```
用户: /wecom list
模型: [检测到配置缺失]
      请输入企业ID (corpid)：
用户: ww1234567890abcdef
模型: 请输入应用凭证密钥 (corpsecret)：
用户: abc123xyz456...
模型: 是否需要配置 HTTP 代理？（可选，直接回车跳过）
用户: [回车跳过]
模型: 配置已保存。正在执行命令...
      [显示接口列表]
```

## 目录结构

```
wecom-api/
├── SKILL.md              # SKILL 定义文档
├── README.md             # 使用说明
├── configs/              # 配置文件目录
│   ├── config.json       # 企业微信配置
│   └── README.md         # 配置说明
├── scripts/              # 执行脚本目录
│   ├── call_api.py       # API 调用脚本
│   └── README.md         # 脚本说明
├── references/           # 参考资料目录
│   ├── modules/          # API 模块拆分（42个功能模块）
│   │   ├── user.json     # 用户管理 (~20KB, 19 APIs)
│   │   ├── message.json  # 消息推送 (~36KB, 3 APIs)
│   │   └── ...
│   ├── tags_mapping.json # 模块-标签映射
│   └── README.md         # 参考资料说明
└── tests/                # 测试资源目录
    ├── benchmark.py      # 基准测试脚本
    ├── test_cases.json   # 测试用例
    └── README.md         # 测试说明
```

## 配置说明

本 SKILL 需要配置企业微信的企业 ID 和应用密钥。支持以下配置方式：

### 方式一：安装时自动配置（推荐）

SKILL 安装时，框架会根据 frontmatter 中的 `config` 声明自动引导用户输入配置：
- `corpid`：企业ID（必填）
- `corpsecret`：应用凭证密钥（必填）
- `httpproxy`：HTTP代理地址（可选）

### 方式二：首次使用自动检测

若安装时未配置，首次执行 `/wecom` 命令时会自动检测并引导配置（见「前置检查」章节）。

### 方式三：手动编辑配置文件

编辑 `configs/config.json` 文件：
```json
{
  "corpid": "your_corpid_here",
  "corpsecret": "your_corpsecret_here",
  "httpproxy": ""
}
```

### 方式四：执行初始化命令

```
/wecom init
```

**配置项说明：**
| 配置项 | 说明 | 是否必填 |
|--------|------|----------|
| corpid | 企业ID，在企业微信管理后台的「我的企业」页面获取 | 必填 |
| corpsecret | 应用凭证密钥，在企业微信管理后台的「应用管理」中获取 | 必填 |
| httpproxy | HTTP代理地址，如 `http://127.0.0.1:7890` 或 `socks5://127.0.0.1:1080` | 可选 |

## 支持的命令

### `/wecom init` - 初始化配置

首次使用前，需要配置企业微信的企业 ID 和应用密钥。

**使用方式：**
```
/wecom init
```

**模型应执行：**
1. 询问用户输入 `corpid`（企业ID）
2. 询问用户输入 `corpsecret`（应用凭证密钥）
3. 询问是否需要配置 HTTP 代理（可选）
4. 将配置保存到 `configs/config.json` 文件

**交互示例：**
```
用户: /wecom init
模型: 请输入企业ID (corpid)：
用户: your_corpid_here
模型: 请输入应用凭证密钥 (corpsecret)：
用户: your_corpsecret_here
模型: 是否需要配置 HTTP 代理？(直接回车跳过，或输入代理地址如 http://127.0.0.1:7890)：
用户: http://127.0.0.1:7890
模型: 配置已保存到 configs/config.json
```

**配置文件格式：**
```json
{
  "corpid": "用户输入的企业ID",
  "corpsecret": "用户输入的应用凭证密钥",
  "httpproxy": ""
}
```

**获取方式：**
- corpid: 在企业微信管理后台的"我的企业"页面获取
- corpsecret: 在企业微信管理后台的"应用管理"中，选择应用后获取

### `/wecom --help` - 查看帮助信息

显示所有可用命令和使用示例。

**使用方式：**
```
/wecom --help
```

**模型应返回：**
```
企业微信 API 接口调用工具

命令列表：
  /wecom init      初始化配置（首次使用必填）
  /wecom --help    显示帮助信息
  /wecom list      查询所有接口摘要
  /wecom call {提示词}  智能调用相关接口

使用示例：
  /wecom init                                    # 初始化配置
  /wecom list                                    # 列出所有接口
  /wecom call 获取用户userid的信息               # 获取用户信息
  /wecom call 给用户userid推送消息：测试             # 发送应用消息
  /wecom call 用用户userid给好友群发消息：你好       # 创建企业群发

更多信息请参考 SKILL.md 文档
```

### `/wecom list` - 查询所有接口摘要

列出所有可用的企业微信 API 接口及其摘要信息。

**使用方式：**
```
/wecom list
```

**执行方式：**
模型从 `references/modules/` 目录加载所有模块文件，汇总展示接口列表。

**模块列表：**
| 模块 | 说明 | API 数量 |
|------|------|---------|
| external_contact | 外部联系人 | 90 |
| school | 智慧校园 | 36 |
| oa | 办公自动化 | 34 |
| service | 服务商 | 29 |
| kf | 微信客服 | 28 |
| wedrive | 微盘 | 27 |
| report | 统计报表 | 24 |
| user | 用户管理 | 19 |
| license | 许可 | 19 |
| exmail | 企业邮箱 | 19 |
| ... | 其他模块 | ... |

**检索优化：**
- 根据用户查询关键词，先定位相关模块文件
- 只加载匹配模块而非全部文件，减少 token 消耗
- 可通过 `references/tags_mapping.json` 查找模块与标签的对应关系

### `/wecom call {提示词}` - 查询并调用相关接口

根据提示词查询相关的企业微信 API 接口，**由模型智能理解提示词并提取参数**，然后执行调用。

**使用方式：**
```
/wecom call 获取用户信息
/wecom call 创建部门
/wecom call 发送应用消息
```

**工作流程：**
1. 根据关键词搜索相关接口
2. 显示匹配的接口列表
3. **模型查看接口入参定义**
4. **模型根据入参定义，从提示词中智能识别参数值**
5. **执行 `scripts/call_api.py` 脚本调用 API（不直接读取配置）**
6. 对未识别的必需参数进行交互式输入
7. 返回执行结果

## 核心脚本：scripts/call_api.py

**⚠️ 安全说明：**
- `corpid` 和 `corpsecret` 是敏感信息，模型**不应该直接读取** `configs/config.json`
- 所有 API 调用必须通过 `scripts/call_api.py` 脚本执行
- 脚本自动处理 token 管理、代理配置等敏感操作

### 使用方式

**1. 获取 access_token：**
```bash
python3 scripts/call_api.py --token
```

**成功响应：**
```json
{"success": true, "access_token": "xxx..."}
```

**失败响应：**
```json
{"success": false, "error": "错误信息"}
```

**2. 调用 GET 接口：**
```bash
python3 scripts/call_api.py --path "/cgi-bin/user/get" --query '{"userid":"用户userid"}'
```

**3. 调用 POST 接口：**
```bash
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body '{"touser":"用户userid","msgtype":"text","agentid":100001,"text":{"content":"测试消息"}}'
```

### 参数说明

| 参数 | 说明 | 示例 |
|------|------|------|
| --token | 仅获取 access_token | `--token` |
| --path | API 路径 | `--path "/cgi-bin/user/get"` |
| --method | 请求方法，默认 GET | `--method "POST"` |
| --body-raw | 请求体原始 JSON 字符串（推荐，兼容所有 Shell） | `python3 scripts/call_api.py --body-raw '{"key":"value"}'` |
| --body-file | 请求体 JSON 文件路径（备选） | `--body-file body.tmp.json` |
| --query | 查询参数 JSON 字符串 | `--query '{"userid":"用户userid"}'` |

**推荐使用 `--body-raw`：** 直接传递 JSON 字符串，兼容所有 Shell 环境（包括 PowerShell）。

### 响应格式

**成功：**
```json
{
  "success": true,
  "data": {
    "errcode": 0,
    "errmsg": "ok",
    ...
  }
}
```

**失败：**
```json
{
  "success": false,
  "error": "错误信息"
}
```

### 脚本功能

- 自动读取 `configs/config.json` 中的凭证（模型不接触）
- 自动处理 HTTP 代理配置（模型不接触）
- 自动缓存 access_token，有效期内复用
- token 过期前 5 分钟自动刷新
- 统一处理所有 API 请求和响应

## 模型处理指南

### 当用户使用 `/wecom init` 命令时，模型应该：

1. **检查当前配置**
   - 读取 `configs/config.json` 检查是否已有配置
   - 如果已有配置，提示用户是否覆盖

2. **交互式收集配置**
   - 使用 `AskUserQuestion` 工具询问用户输入 `corpid`
   - 使用 `AskUserQuestion` 工具询问用户输入 `corpsecret`
   - 使用 `AskUserQuestion` 工具询问是否需要配置 HTTP 代理（可选）

3. **保存配置**
   - 将配置写入 `configs/config.json` 文件
   - 格式：
     ```json
     {
       "corpid": "用户输入的企业ID",
       "corpsecret": "用户输入的应用凭证密钥",
       "httpproxy": "用户输入的代理地址或空字符串"
     }
     ```

4. **验证配置**
   - 执行 `python3 scripts/call_api.py --token` 验证配置是否正确
   - 如果成功，提示配置完成
   - 如果失败，提示错误信息并建议检查配置

### 当用户使用 `/wecom --help` 命令时，模型应该：

显示帮助信息，包括：
- 所有可用命令列表
- 每个命令的使用示例
- 简要说明

### 当用户使用 `/wecom list` 命令时，模型应该：

从 `references/modules/` 目录加载所有模块文件，汇总展示接口列表。

### 当用户使用 `/wecom call {提示词}` 命令时，模型应该：

1. **搜索相关模块**
   - 根据关键词分析最相关的模块（如"消息"→message模块，"用户"→user模块）
   - 读取 `references/modules/{module}.json` 获取接口列表
   - 可参考 `references/tags_mapping.json` 定位模块

2. **查看接口详情**
   - 从接口信息中查看入参定义
   - 理解每个参数的含义和要求

3. **智能识别参数**
   - 根据入参定义，从用户的提示词中识别参数值
   - 使用自然语言理解能力，而不是正则表达式
   - 处理各种表达方式：
     - "给用户userid用户" → `touser: "用户userid"`
     - "推送100001应用" → `agentid: 100001`
     - "消息：你好" → `text: {"content": "你好"}`

4. **处理缺失参数**
   - 如果必需参数无法识别，询问用户
   - 如果可选参数无法识别，跳过不提示

5. **执行 API 调用（重要：通过脚本）**
   - **使用 `--body-raw` 参数直接传递 JSON 字符串（推荐，兼容所有 Shell）**
   - **备选：创建临时 JSON 文件，使用 `--body-file` 参数传递**
   - **不要直接读取 `configs/config.json`**
   - 解析脚本返回的 JSON 结果

6. **返回结果**
   - 解析并展示执行结果

## 使用示例

### 示例 1: 发送应用消息

**用户输入：**
```
/wecom call 给用户userid推送100001应用消息：能收到我的测试消息吗？
```

**模型执行（使用 --body-raw，推荐）：**
```bash
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body-raw '{"touser":"用户userid","msgtype":"text","agentid":100001,"text":{"content":"能收到我的测试消息吗？"}}'
```

**备选（使用 --body-file）：**
```bash
# 1. 创建临时文件
BODY_FILE="body_$$_$(date +%s).tmp.json"
echo '{"touser":"用户userid","msgtype":"text","agentid":100001,"text":{"content":"能收到我的测试消息吗？"}}' > "$BODY_FILE"

# 2. 执行
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body-file "$BODY_FILE"

# 3. 删除
rm -f "$BODY_FILE"
```

### 示例 2: 创建企业群发

**用户输入：**
```
/wecom call 用用户userid给好友 ["id1","id2"] 群发消息：你好
```

**模型执行（使用 --body-raw，推荐）：**
```bash
python3 scripts/call_api.py --path "/cgi-bin/externalcontact/add_msg_template" --method "POST" --body-raw '{"chat_type":"single","external_userid":["id1","id2"],"sender":"用户userid","text":{"content":"你好"}}'
```
```bash
rm -f body.tmp.json
```

### 示例 3: 获取用户信息（GET 请求）

**用户输入：**
```
/wecom call 获取用户userid的信息
```

**模型执行：**
```bash
python3 scripts/call_api.py --path "/cgi-bin/user/get" --query '{"userid":"用户userid"}'
```

## 并发安全说明

### 问题
使用固定文件名 `body.tmp.json` 存在并发问题：
- 多个请求同时执行时会互相覆盖
- 可能导致数据混乱或执行失败

### 解决方案

**方案 1：使用 --body-raw（推荐）**
```bash
python3 scripts/call_api.py --path "/xxx" --method "POST" --body-raw '{"touser":"用户userid",...}'
```
- ✅ 直接传递 JSON 字符串
- ✅ 兼容所有 Shell 环境（包括 PowerShell）
- ✅ 无并发问题

**方案 2：使用唯一文件名**
```bash
BODY_FILE="body_$$_$(date +%s).tmp.json"
echo '{"touser":"用户userid",...}' > "$BODY_FILE"
python3 scripts/call_api.py --body-file "$BODY_FILE"
rm -f "$BODY_FILE"
```
- ✅ 进程ID + 时间戳确保唯一性
- ✅ 支持并发

**方案 3：使用临时目录**
```bash
TMP_DIR=$(mktemp -d)
echo '{"touser":"用户userid",...}' > "$TMP_DIR/body.json"
python3 scripts/call_api.py --body-file "$TMP_DIR/body.json"
rm -rf "$TMP_DIR"
```
- ✅ 系统级临时目录管理
- ✅ 自动清理

## JSON 格式注意事项

**正确格式：**
```json
{
  "touser": "用户userid",
  "msgtype": "text",
  "agentid": 100001,
  "text": {
    "content": "测试消息"
  },
  "safe": 0
}
```

**常见错误：**
- 缺少逗号分隔符
- 字符串未用双引号包裹
- 数字被引号包裹

## 错误处理

### 常见错误码

| 错误码 | 说明 | 解决方法 |
|--------|------|----------|
| 40001 | 不合法的 secret | 检查 corpsecret 是否正确 |
| 40014 | 不合法的 access_token | 重新获取 access_token |
| 42001 | access_token 已过期 | 脚本自动处理，无需关心 |
| 45009 | 接口调用超过限制 | 等待一段时间后重试 |
| 60011 | 没有权限操作 | 检查应用权限配置 |

## 注意事项

1. **access_token 管理**
   - 有效期为 2 小时
   - 由 `scripts/call_api.py` 脚本自动管理缓存和刷新
   - 模型无需关心 token 时效

2. **接口调用频率**
   - 企业微信对接口调用有频率限制
   - 具体限制请参考官方文档

3. **数据安全（重要）**
   - `corpid` 和 `corpsecret` 是敏感信息
   - **模型不应该直接读取 `configs/config.json`**
   - **所有 API 调用必须通过 `scripts/call_api.py` 脚本执行**
   - 请妥善保管配置文件，不要泄露

4. **网络要求**
   - 确保能访问企业微信 API 域名
   - 域名：`qyapi.weixin.qq.com`

5. **HTTP 代理配置**
   - 如果网络环境需要代理，在 `configs/config.json` 中配置 `httpproxy`
   - 代理配置由 `scripts/call_api.py` 脚本自动处理
   - 模型无需关心代理配置

6. **临时文件管理**
   - 模型在执行 API 调用时，会创建临时 JSON 文件 `body.tmp.json`
   - 调用完成后，临时文件会被自动删除

7. **返回结果**
   - 解析并展示 API 调用结果
   - 显示成功或失败信息
   - 提供调试信息（如 `access_token`、`errmsg` 等）

8. **错误处理**
   - 模型在调用 API 时，会捕获并处理常见错误码
   - 提供详细的错误信息和解决方法
   - 联系企业微信客服，获取更多帮助

9. **接口文档**
   - 提供企业微信 OpenAPI 接口文档链接
   - 可以参考文档了解每个接口的详细信息和参数要求

10. **强制模型在输出最终结果前，先写出推导步骤**
   - 模型在调用 API 时，会先根据提示词和接口文档，推导出正确的参数值
   - 模型会支持交互式输入，确保所有参数都被正确识别和处理

## 技术支持

- [企业微信官方文档](https://open.work.weixin.qq.com/api/doc/90000/90135/90238)
- [企业微信 API 文档](https://developer.work.weixin.qq.com/document/)

## 基准测试

为确保 SKILL 的稳定性和可靠性，提供了自动化基准测试框架。

### 运行测试

```bash
python3 tests/benchmark.py
```

### 测试内容

| 测试类别 | 说明 | 权重 |
|----------|------|------|
| 文件完整性 | 检查必要文件是否存在 | 基础 |
| 字段完整性 | 检查 JSON 字段定义 | 基础 |
| 接口搜索 | 测试关键词搜索功能 | 30% |
| 参数识别 | 测试从自然语言识别参数 | 40% |
| 边界情况 | 测试缺失参数等边界情况 | 20% |
| 复杂参数 | 测试复杂参数识别 | 10% |

### 测试用例

测试用例定义在 `tests/test_cases.json` 文件中，包含：

- **参数识别测试**：验证模型从自然语言中提取参数的能力
- **接口搜索测试**：验证模型匹配正确接口的能力
- **边界情况测试**：验证模型处理缺失参数等场景的能力

### 评估指标

| 指标 | 说明 | 计算方式 |
|------|------|----------|
| 参数识别准确率 | 正确识别参数的比例 | 正确识别数 / 总参数数 |
| 接口匹配准确率 | 正确匹配接口的比例 | 正确匹配数 / 总测试数 |
| 交互正确率 | 正确处理交互的比例 | 正确交互数 / 需交互总数 |
| 响应时间 | API 调用响应时间 | 阈值 5 秒 |

### 持续集成

建议将基准测试集成到 CI/CD 流程中：

```yaml
# .github/workflows/test.yml
name: SKILL Benchmark
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Benchmark
        run: python3 tests/benchmark.py
```
