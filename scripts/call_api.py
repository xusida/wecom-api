#!/usr/bin/env python3
import json
import os
import sys
import time
import urllib.request
import urllib.error
import argparse
import subprocess

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(PROJECT_ROOT, 'configs', 'config.json')
TOKEN_CACHE_PATH = os.path.join(PROJECT_ROOT, '.token_cache.json')
API_BASE_URL = "https://qyapi.weixin.qq.com"

def load_config():
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)

def setup_proxy():
    config = load_config()
    httpproxy = config.get('httpproxy', '')
    if httpproxy.strip():
        proxy_handler = urllib.request.ProxyHandler({
            'http': httpproxy,
            'https': httpproxy
        })
        opener = urllib.request.build_opener(proxy_handler)
        urllib.request.install_opener(opener)
        return httpproxy
    return None

def get_cached_token():
    if not os.path.exists(TOKEN_CACHE_PATH):
        return None
    try:
        with open(TOKEN_CACHE_PATH, 'r') as f:
            cache = json.load(f)
        if cache.get('expires_at', 0) > time.time() + 300:
            return cache.get('access_token')
    except:
        pass
    return None

def save_token(access_token, expires_in):
    cache = {
        'access_token': access_token,
        'expires_at': time.time() + expires_in,
        'expires_in': expires_in
    }
    try:
        with open(TOKEN_CACHE_PATH, 'w') as f:
            json.dump(cache, f)
    except (PermissionError, OSError) as e:
        pass

def fetch_new_token():
    config = load_config()
    corpid = config.get('corpid', '')
    corpsecret = config.get('corpsecret', '')
    
    if not corpid or not corpsecret:
        return None, "缺少 corpid 或 corpsecret 配置"
    
    setup_proxy()
    
    url = f"{API_BASE_URL}/cgi-bin/gettoken?corpid={corpid}&corpsecret={corpsecret}"
    
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            result = json.loads(response.read().decode('utf-8'))
        
        if result.get('errcode', 0) == 0:
            return result.get('access_token'), result.get('expires_in', 7200)
        else:
            return None, f"API错误: {result.get('errmsg', 'unknown')}"
    except urllib.error.URLError as e:
        return None, f"网络错误: {str(e)}"
    except Exception as e:
        return None, f"未知错误: {str(e)}"

def get_token():
    cached = get_cached_token()
    if cached:
        return cached, None
    
    token, result = fetch_new_token()
    if token:
        if isinstance(result, int):
            save_token(token, result)
        else:
            save_token(token, 7200)
        return token, None
    else:
        return None, result

def call_api(path, method="GET", query_params=None, body=None):
    token, error = get_token()
    if error:
        return {"success": False, "error": error}
    
    setup_proxy()
    
    separator = "&" if "?" in path else "?"
    url = f"{API_BASE_URL}{path}{separator}access_token={token}"
    
    if query_params:
        for key, value in query_params.items():
            url += f"&{key}={value}"
    
    headers = {}
    req_data = None
    
    if body:
        headers['Content-Type'] = 'application/json'
        req_data = json.dumps(body, ensure_ascii=False).encode('utf-8')
    
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
        return {"success": True, "data": result}
    except urllib.error.HTTPError as e:
        try:
            error_body = e.read().decode('utf-8')
            return {"success": False, "error": f"HTTP {e.code}: {error_body}"}
        except:
            return {"success": False, "error": f"HTTP {e.code}"}
    except urllib.error.URLError as e:
        return {"success": False, "error": f"网络错误: {str(e)}"}
    except Exception as e:
        return {"success": False, "error": f"未知错误: {str(e)}"}

def main():
    parser = argparse.ArgumentParser(description='企业微信 API 调用工具')
    parser.add_argument('--token', action='store_true', help='仅获取 access_token')
    parser.add_argument('--path', type=str, help='API 路径，如 /cgi-bin/message/send')
    parser.add_argument('--method', type=str, default='GET', help='请求方法 GET/POST')
    parser.add_argument('--body', type=str, help='请求体 JSON 字符串')
    parser.add_argument('--body-raw', type=str, help='请求体原始 JSON 字符串（推荐，兼容所有 Shell）')
    parser.add_argument('--body-file', type=str, help='请求体 JSON 文件路径')
    parser.add_argument('--query', type=str, help='查询参数 JSON 字符串')
    
    args = parser.parse_args()
    
    if args.token or (not args.path and not args.token):
        token, error = get_token()
        if token:
            print(json.dumps({"success": True, "access_token": token}, ensure_ascii=False))
        else:
            print(json.dumps({"success": False, "error": error or "获取 access_token 失败"}, ensure_ascii=False))
            sys.exit(1)
        return
    
    if args.path:
        query_params = None
        body = None
        
        if args.query:
            try:
                query_params = json.loads(args.query)
            except json.JSONDecodeError:
                print(json.dumps({"success": False, "error": "query 参数 JSON 格式错误"}, ensure_ascii=False))
                sys.exit(1)
        
        if args.body_raw:
            try:
                body = json.loads(args.body_raw)
            except json.JSONDecodeError as e:
                print(json.dumps({"success": False, "error": f"body-raw JSON 格式错误: {str(e)}"}, ensure_ascii=False))
                sys.exit(1)
        elif args.body_file:
            try:
                with open(args.body_file, 'r', encoding='utf-8') as f:
                    body = json.load(f)
            except Exception as e:
                print(json.dumps({"success": False, "error": f"读取 body 文件失败: {str(e)}"}, ensure_ascii=False))
                sys.exit(1)
        elif args.body:
            try:
                body = json.loads(args.body)
            except json.JSONDecodeError:
                print(json.dumps({"success": False, "error": "body 参数 JSON 格式错误"}, ensure_ascii=False))
                sys.exit(1)
        
        result = call_api(args.path, args.method.upper(), query_params, body)
        print(json.dumps(result, ensure_ascii=False))
        
        if not result.get('success'):
            sys.exit(1)

if __name__ == '__main__':
    main()
