# 企业微信 OpenAPI 接口调用工具

通过自然语言调用企业微信 API，支持智能参数识别和安全隔离。

## 功能特性

- **交互式初始化** - `/wecom init` 首次使用引导配置
- **接口查询** - `/wecom list` 查询 510 个企业微信 API 接口
- **智能调用** - `/wecom call` 通过自然语言调用 API，自动识别参数
- **安全隔离** - 敏感配置（corpid、corpsecret）由脚本隔离，模型不接触
- **Token 管理** - 自动缓存和刷新 access_token
- **代理支持** - 支持 HTTP/SOCKS5 代理配置
- **接口索引** - 接口级别索引，快速定位接口，减少 Token 消耗

## 目录结构

```
wecom-api/
├── SKILL.md              # SKILL 定义文档
├── README.md             # 使用说明
├── configs/              # 配置文件目录
│   └── config.json       # 企业微信配置
├── scripts/              # 执行脚本目录
│   └── call_api.py       # API 调用脚本
├── references/           # 参考资料目录
│   ├── modules_index.json # 模块摘要（42个模块）
│   ├── indexes/          # 分模块索引
│   └── modules/          # API 模块详情（42个模块）
└── tests/                # 测试资源目录
    ├── benchmark.py      # 基准测试脚本
    └── test_cases.json   # 测试用例
```

## 快速开始

### 1. 初始化配置

```
/wecom init
```

### 2. 查询接口列表

```
/wecom list
```

### 3. 调用接口

```
/wecom call 给用户xxx推送100001应用消息：测试消息
```

## 命令列表

| 命令 | 说明 |
|------|------|
| `/wecom init` | 初始化配置（首次使用必填） |
| `/wecom --help` | 显示帮助信息 |
| `/wecom list` | 查询所有接口摘要 |
| `/wecom call {提示词}` | 智能调用相关接口 |

## call_api.py 脚本使用

### 获取 access_token

```bash
python3 scripts/call_api.py --token
```

### GET 请求

```bash
python3 scripts/call_api.py --path "/cgi-bin/user/get" --query '{"userid":"xxx"}'
```

### POST 请求

```bash
python3 scripts/call_api.py --path "/cgi-bin/message/send" --method "POST" --body-raw '{"touser":"xxx","msgtype":"text","agentid":100001,"text":{"content":"测试"}}'
```

## 常见错误码

| 错误码 | 说明 | 解决方法 |
|--------|------|----------|
| 40001 | 不合法的 secret | 检查 corpsecret |
| 40014 | 不合法的 access_token | 脚本自动处理 |
| 42001 | access_token 已过期 | 脚本自动处理 |
| 45009 | 接口调用超过限制 | 稍后重试 |
| 60011 | 没有权限操作 | 检查应用权限 |

## 技术支持

- [企业微信官方文档](https://open.work.weixin.qq.com/api/doc/90000/90135/90238)
- [企业微信 API 文档](https://developer.work.weixin.qq.com/document/)
