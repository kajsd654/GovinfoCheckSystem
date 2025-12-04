#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单测试脚本，验证自动分页功能
"""

import requests
import json

BASE_URL = "http://127.0.0.1:5000/api/scrape/news"

# 测试自动分页功能
print("测试自动分页功能:")
params = {
    "keyword": "西安",
    "pagination": True,
    "min_news_count": 20
}

response = requests.get(BASE_URL, params=params)
if response.status_code == 200:
    data = response.json()
    count = data.get("count", 0)
    news_list = data.get("data", [])
    
    print(f"\n✅ 成功获取 {count} 条新闻")
    print(f"\n前5条新闻标题:")
    for i, news in enumerate(news_list[:5]):
        print(f"{i+1}. {news.get('title', '无标题')}")
        print(f"   来源: {news.get('source', '未知')} | 时间: {news.get('pubtime', '未知')}")
        print(f"   URL: {news.get('url', '无')}")
        print()
        
    print(f"\n所有新闻来源统计:")
    sources = [news.get('source', '未知') for news in news_list]
    source_counts = {}
    for source in sources:
        source_counts[source] = source_counts.get(source, 0) + 1
    
    sorted_sources = sorted(source_counts.items(), key=lambda x: x[1], reverse=True)
    for source, count in sorted_sources[:10]:
        print(f"{source}: {count} 条")
else:
    print(f"❌ 请求失败，状态码: {response.status_code}")
    print(f"错误信息: {response.text}")
