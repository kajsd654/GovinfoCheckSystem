#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全面测试百度新闻爬虫分页功能
"""

import requests
import time
import json
from collections import Counter

BASE_URL = "http://127.0.0.1:5000/api/scrape/news"


def test_single_page_with_pn(pn, keyword="西安", expected_min=5):
    """测试使用pn参数的单页抓取"""
    print(f"\n=== 测试单页抓取 (pn={pn}) ===")
    params = {
        "keyword": keyword,
        "pn": pn
    }
    
    response = requests.get(BASE_URL, params=params)
    
    if response.status_code != 200:
        print(f"❌ 请求失败: 状态码 {response.status_code}")
        return False
    
    data = response.json()
    count = data.get("count", 0)
    news_list = data.get("data", [])
    
    print(f"✅ 成功获取 {count} 条新闻")
    
    if count < expected_min:
        print(f"⚠️  新闻数量 ({count}) 低于预期最小值 ({expected_min})")
    
    # 检查数据完整性
    if news_list:
        print(f"\n新闻样本 ({len(news_list)} 条):")
        for i, news in enumerate(news_list[:3]):  # 显示前3条
            print(f"  {i+1}. [{news.get('source', '未知来源')}] {news.get('title', '无标题')[:30]}...")
            print(f"     URL: {news.get('url', '无URL')}")
    
    return True


def test_automatic_pagination(keyword="西安", min_news_count=20, max_pages=5):
    """测试自动分页功能"""
    print(f"\n=== 测试自动分页抓取 (最小 {min_news_count} 条, 最大 {max_pages} 页) ===")
    params = {
        "keyword": keyword,
        "pagination": True,
        "min_news_count": min_news_count,
        "max_pages": max_pages
    }
    
    start_time = time.time()
    response = requests.get(BASE_URL, params=params)
    end_time = time.time()
    
    if response.status_code != 200:
        print(f"❌ 请求失败: 状态码 {response.status_code}")
        return False
    
    data = response.json()
    count = data.get("count", 0)
    news_list = data.get("data", [])
    
    print(f"✅ 成功获取 {count} 条新闻 (耗时: {end_time - start_time:.2f}秒)")
    print(f"📊 满足最小数量要求: {'是' if count >= min_news_count else '否'}")
    
    # 检查数据完整性和重复项
    if news_list:
        print(f"\n数据质量检查:")
        
        # 检查URL唯一性
        urls = [news.get('url') for news in news_list if news.get('url')]
        unique_urls = set(urls)
        print(f"  - 唯一URL数: {len(unique_urls)}/{len(urls)}")
        
        # 检查重复URL
        if len(urls) != len(unique_urls):
            url_counts = Counter(urls)
            duplicate_urls = [url for url, cnt in url_counts.items() if cnt > 1]
            print(f"  - 重复URL: {duplicate_urls[:2]}...")
        
        # 检查必填字段
        fields = ['title', 'url', 'pubtime', 'source']
        for field in fields:
            missing = sum(1 for news in news_list if not news.get(field))
            print(f"  - 缺失{field}字段: {missing}条")
    
    return True


def test_different_keywords():
    """测试不同关键词的分页功能"""
    keywords = ["西安", "北京", "科技"]
    
    for keyword in keywords:
        print(f"\n=== 测试关键词: {keyword} ===")
        test_single_page_with_pn(0, keyword)
        time.sleep(1)  # 避免请求过于频繁


def test_edge_cases():
    """测试边界情况"""
    print(f"\n=== 测试边界情况 ===")
    
    # 测试较大的pn值
    print("\n1. 测试较大的pn值 (pn=100):")
    test_single_page_with_pn(100, expected_min=0)
    
    # 测试非常大的min_news_count
    print("\n2. 测试大数量要求 (最小50条):")
    test_automatic_pagination(min_news_count=50, max_pages=10)
    
    # 测试最大页数限制
    print("\n3. 测试最大页数限制 (最大2页):")
    params = {
        "keyword": "西安",
        "pagination": True,
        "min_news_count": 50,  # 故意设置很高
        "max_pages": 2
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        count = data.get("count", 0)
        print(f"  最大2页限制下获取 {count} 条新闻")


if __name__ == "__main__":
    print("🚀 开始全面测试百度新闻爬虫分页功能")
    print(f"测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"测试API: {BASE_URL}")
    
    # 重启服务器
    print("\n📡 确保服务器正在运行...")
    try:
        response = requests.get(BASE_URL, params={"keyword": "测试", "pn": 0, "timeout": 5})
        if response.status_code != 200:
            print("❌ 服务器未正常运行，请手动启动服务器")
            exit(1)
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器，请手动启动服务器")
        exit(1)
    
    # 运行所有测试
    test_single_page_with_pn(0)        # 第1页
    test_single_page_with_pn(10)       # 第2页
    test_single_page_with_pn(30)       # 第4页
    
    test_automatic_pagination()        # 默认参数
    test_automatic_pagination(min_news_count=30)  # 更多新闻要求
    
    test_different_keywords()          # 不同关键词
    
    test_edge_cases()                  # 边界情况
    
    print("\n🎉 所有测试完成！")
