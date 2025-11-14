"""
调试拉勾网 - 查看实际返回内容
"""

import requests
import time

# 请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

session = requests.Session()
session.headers.update(headers)

# 先访问搜索页面
search_page_url = "https://www.lagou.com/jobs/list_Python"
print("访问搜索页面...")
response = session.get(search_page_url, params={'city': '北京'})

print(f"状态码: {response.status_code}")
print(f"响应长度: {len(response.text)}")

# 保存页面内容
with open('data/lagou_debug.html', 'w', encoding='utf-8') as f:
    f.write(response.text)

print("页面内容已保存到: data/lagou_debug.html")

# 查看前500个字符
print("\n前500个字符:")
print(response.text[:500])

# 检查cookies
print(f"\nCookies: {session.cookies.get_dict()}")

time.sleep(2)

# 尝试请求API
api_url = "https://www.lagou.com/jobs/positionAjax.json"
form_data = {
    'first': 'true',
    'pn': 1,
    'kd': 'Python',
    'city': '北京',
}

print("\n\n尝试请求API...")
api_response = session.post(api_url, data=form_data)
print(f"API状态码: {api_response.status_code}")
print(f"API响应: {api_response.text[:500]}")

# 保存API响应
with open('data/lagou_api_debug.txt', 'w', encoding='utf-8') as f:
    f.write(api_response.text)

print("\nAPI响应已保存到: data/lagou_api_debug.txt")
