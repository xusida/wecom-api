# 企业微信 OpenAPI 接口调用工具

通过自然语言调用企业微信 API，支持智能参数识别和安全隔离。

## 功能特性

- **交互式初始化** - `/wecom init` 首次使用引导配置
- **接口查询** - `/wecom list` 查询 510 个企业微信 API 接口（42 个模块）
- **智能调用** - `/wecom call` 通过自然语言调用 API，自动识别参数
- **安全隔离** - 敏感配置（corpid、corpsecret）由脚本隔离，模型不接触
- **Token 管理** - 自动缓存和刷新 access_token
- **代理支持** - 支持 HTTP/SOCKS5 代理配置
- **并发安全** - 使用 stdin 传递 JSON，避免文件并发问题
- **模块拆分** - API 按功能拆分为 42 个模块，提升检索效率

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
│   ├── modules/          # API 模块拆分（42个模块，510个接口）
│   ├── tags_mapping.json # 模块-标签映射
│   └── README.md         # 参考资料说明
└── tests/                # 测试资源目录
    ├── benchmark.py      # 基准测试脚本
    ├── test_cases.json   # 测试用例
    └── README.md         # 测试说明
```

## 快速开始

### 1. 初始化配置

首次使用前，执行初始化命令：

```
/wecom init
```

按提示输入：
- 企业ID (corpid)
- 应用凭证密钥 (corpsecret)
- HTTP代理地址（可选）

### 2. 查询接口列表

```
/wecom list
```

### 3. 调用接口

```
/wecom call 给用户userid推送100001应用消息：测试消息
```

## 命令列表

| 命令 | 说明 |
|------|------|
| `/wecom init` | 初始化配置（首次使用必填） |
| `/wecom --help` | 显示帮助信息 |
| `/wecom list` | 查询所有接口摘要 |
| `/wecom call {提示词}` | 智能调用相关接口 |

## 主要模块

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
| ... | 其他模块 | ... |

## 安全架构

```
┌─────────────────────────────────────┐
│              模型                    │
│  ┌───────────────────────────────┐  │
│  │ 1. 搜索接口 (modules/)       │  │
│  │ 2. 识别参数                   │  │
│  │ 3. 通过 stdin 传递 JSON       │  │
│  │ 4. 执行 call_api.py           │  │
│  └───────────────────────────────┘  │
│                │                     │
│                ▼                     │
│     不接触敏感配置 ✅                 │
└─────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────┐
│           call_api.py               │
│  ┌───────────────────────────────┐  │
│  │ • 读取 configs/config.json    │  │
│  │ • 管理 access_token           │  │
│  │ • 处理代理配置                 │  │
│  │ • 执行 API 请求               │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

## call_api.py 脚本使用

### 获取 access_token

```bash
python3 scripts/call_api.py --token
```

### GET 请求

```bash
python3 scripts/call_api.py --path "/cgi-bin/user/get" --query '{"userid":"用户userid"}'
```

### POST 请求（推荐 --body-raw）

```bash
# 直接传递 JSON 字符串（兼容所有 Shell，包括 PowerShell）
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body-raw '{"touser":"用户userid","msgtype":"text","agentid":100001,"text":{"content":"测试"}}'
```

### POST 请求（备选 --body-file）

```bash
# 1. 创建唯一文件名
BODY_FILE="body_$$_$(date +%s).tmp.json"
echo '{"touser":"用户userid","msgtype":"text","agentid":100001,"text":{"content":"测试"}}' > "$BODY_FILE"

# 2. 执行
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body-file "$BODY_FILE"

# 3. 删除
rm -f "$BODY_FILE"
```

### 参数说明

| 参数 | 说明 |
|------|------|
| --token | 获取 access_token |
| --path | API 路径 |
| --method | 请求方法，默认 GET |
| --body-raw | 请求体原始 JSON 字符串（推荐，兼容所有 Shell） |
| --body-file | 请求体 JSON 文件路径 |
| --query | 查询参数 JSON |

## 常见错误码

| 错误码 | 说明 | 解决方法 |
|--------|------|----------|
| 40001 | 不合法的 secret | 检查 corpsecret |
| 40014 | 不合法的 access_token | 脚本自动处理 |
| 42001 | access_token 已过期 | 脚本自动处理 |
| 45009 | 接口调用超过限制 | 稍后重试 |
| 60011 | 没有权限操作 | 检查应用权限 |

## 注意事项

1. **安全** - 模型不直接读取 `configs/config.json`，所有调用通过 `scripts/call_api.py`
2. **Token** - access_token 有效期 2 小时，脚本自动管理
3. **频率** - 企业微信有接口调用频率限制
4. **代理** - 如需代理，配置 `httpproxy` 即可
5. **并发** - 推荐使用 `--body-raw` 直接传递 JSON，避免文件并发问题
6. **检索优化** - API 已拆分为 42 个模块，根据关键词定位模块可减少 token 消耗

## 技术支持

- [企业微信官方文档](https://open.work.weixin.qq.com/api/doc/90000/90135/90238)
- [企业微信 API 文档](https://developer.work.weixin.qq.com/document/)