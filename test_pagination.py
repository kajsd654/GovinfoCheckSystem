#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试百度新闻爬虫的分页功能
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.scraper.baidu_news_scraper import scraper

def test_pagination():
    """测试分页功能"""
    keyword = "西安"
    
    print(f"\n=== 测试单页抓取 (第1页, pn=0) ===")
    news_page1 = scraper.fetch_news(keyword, page=0)
    print(f"第1页获取到 {len(news_page1)} 条新闻")
    for i, news in enumerate(news_page1[:3], 1):
        print(f"  {i}. {news['title']} - {news['source']}")
    
    print(f"\n=== 测试单页抓取 (第4页, pn=30) ===")
    news_page4 = scraper.fetch_news(keyword, page=3)
    print(f"第4页获取到 {len(news_page4)} 条新闻")
    for i, news in enumerate(news_page4[:3], 1):
        print(f"  {i}. {news['title']} - {news['source']}")
    
    print(f"\n=== 测试自动分页抓取 (最小20条新闻) ===")
    all_news = scraper.fetch_news_with_pagination(keyword, min_news_count=20)
    print(f"自动分页抓取共获取到 {len(all_news)} 条不重复新闻")
    for i, news in enumerate(all_news[:5], 1):
        print(f"  {i}. {news['title']} - {news['source']}")
    
    print(f"\n=== 测试自动分页抓取 (从第3页开始) ===")
    news_from_page3 = scraper.fetch_news_with_pagination(keyword, start_page=2, min_news_count=15)
    print(f"从第3页开始抓取共获取到 {len(news_from_page3)} 条不重复新闻")
    for i, news in enumerate(news_from_page3[:3], 1):
        print(f"  {i}. {news['title']} - {news['source']}")

if __name__ == "__main__":
    test_pagination()