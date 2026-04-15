# Configs 目录

本目录存放 SKILL 配置文件。

## 文件说明

| 文件 | 说明 |
|------|------|
| config.json | 企业微信 API 配置文件 |

## 配置项说明

```json
{
  "corpid": "企业ID",
  "corpsecret": "应用凭证密钥",
  "httpproxy": "HTTP代理地址（可选）"
}
```

| 配置项 | 说明 | 是否必填 |
|--------|------|----------|
| corpid | 企业ID，在企业微信管理后台的"我的企业"页面获取 | 必填 |
| corpsecret | 应用凭证密钥，在企业微信管理后台的"应用管理"中获取 | 必填 |
| httpproxy | HTTP代理地址，如 `http://127.0.0.1:7890` 或 `socks5://127.0.0.1:1080` | 可选 |

## 安全说明

⚠️ **重要：** 

- `corpid` 和 `corpsecret` 是敏感信息
- 模型**不应该直接读取**此配置文件
- 所有配置由 `scripts/call_api.py` 脚本隔离处理
- 请妥善保管，不要泄露
- 建议将 `config.json` 添加到 `.gitignore`

## 获取方式

1. 登录 [企业微信管理后台](https://work.weixin.qq.com/wework_admin/frame)
2. 获取 corpid：我的企业 → 企业信息 → 企业ID
3. 获取 corpsecret：应用管理 → 选择应用 → 查看Secret
