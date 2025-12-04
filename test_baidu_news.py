import requests
from bs4 import BeautifulSoup

# 设置请求头
headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Encoding': 'gzip, deflate, br',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Host': 'www.baidu.com',
    'Pragma': 'no-cache',
    'Sec-Ch-Ua': '\"Not)A;Brand\";v=\"24\", \"Chromium\";v=\"116\"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '\"Windows\"',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.5845.97 Safari/537.36 Core/1.116.586.400 QQBrowser/19.8.6883.400'
}

# 百度新闻搜索URL
url = 'https://www.baidu.com/s?rtt=1&bsst=1&cl=2&tn=news&rsv_dl=ns_pc&word=西安'

# 发送请求
try:
    print(f'正在请求: {url}')
    response = requests.get(url, headers=headers, timeout=10)
    print(f'响应状态码: {response.status_code}')
    
    # 保存完整页面到文件
    with open('baidu_news_full.html', 'w', encoding='utf-8') as f:
        f.write(response.text)
    print(f'页面已保存到 baidu_news_full.html ({len(response.text)} 字符)')
    
    # 解析HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    print(f'页面标题: {soup.title.string if soup.title else "无标题"}')
    
    # 测试不同的解析方法
    print('\n=== 测试不同的解析方法 ===')
    
    # 方法1: 查找class包含'result'或'c-container'的div
    method1 = soup.find_all('div', class_=lambda x: x and ('result' in x or 'c-container' in x))
    print(f'方法1 - 找到 {len(method1)} 个容器')
    
    # 方法2: 查找所有包含<a>标签的div
    method2 = soup.find_all('div')
    method2 = [div for div in method2 if div.find('a')]
    print(f'方法2 - 找到 {len(method2)} 个包含链接的div')
    
    # 方法3: 查找所有class名
    all_classes = set()
    for tag in soup.find_all('div'):
        if tag.get('class'):
            all_classes.update(tag.get('class'))
    print('\n页面中所有div的class名:')
    for cls in sorted(all_classes):
        print(f'- {cls}')
        
    # 方法4: 查找id包含'content_left'的div，这是百度搜索结果的主要容器
    content_left = soup.find('div', id='content_left')
    if content_left:
        print(f'\n找到content_left容器，包含 {len(content_left.find_all("div"))} 个子div')
        
        # 在content_left中查找新闻条目
        news_in_content = content_left.find_all('div')
        print(f'content_left中的div数量: {len(news_in_content)}')
        
        # 保存content_left的内容到文件
        with open('baidu_news_content.html', 'w', encoding='utf-8') as f:
            f.write(str(content_left))
        print('content_left已保存到 baidu_news_content.html')
        
        # 分析前5个子div
        for i, div in enumerate(news_in_content[:5]):
            print(f'\ncontent_left中的子div {i+1}:')
            print(f'  class: {div.get("class")}')
            print(f'  包含a标签: {"是" if div.find("a") else "否"}')
            print(f'  包含img标签: {"是" if div.find("img") else "否"}')
            print(f'  文本长度: {len(div.get_text())}')
            
            # 查找标题
            if div.find('a'):
                title = div.find('a').get_text().strip()
                print(f'  链接文本: {title[:50]}...')
                
except Exception as e:
    print(f'发生错误: {e}')
    import traceback
    traceback.print_exc()