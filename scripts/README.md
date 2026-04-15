# Scripts 目录

本目录存放 SKILL 执行脚本。

## 文件说明

| 文件 | 说明 |
|------|------|
| call_api.py | 企业微信 API 统一调用脚本 |

## call_api.py 功能

- 自动读取 `configs/config.json` 中的凭证（模型不接触）
- 自动处理 HTTP 代理配置
- 自动缓存 access_token，有效期内复用
- token 过期前 5 分钟自动刷新
- 统一处理所有 API 请求和响应

## 使用方式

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

## 参数说明

| 参数 | 说明 |
|------|------|
| --token | 获取 access_token |
| --path | API 路径 |
| --method | 请求方法，默认 GET |
| --body-raw | 请求体原始 JSON 字符串（推荐，兼容所有 Shell） |
| --body-file | 请求体 JSON 文件路径 |
| --query | 查询参数 JSON |

## 响应格式

**成功：**
```json
{
  "success": true,
  "data": {
    "errcode": 0,
    "errmsg": "ok"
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
