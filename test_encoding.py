import requests
import chardet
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

# 发送请求，禁用压缩
try:
    print(f'正在请求: {url}')
    # 不使用压缩，避免解压问题
    headers['Accept-Encoding'] = 'identity'
    response = requests.get(url, headers=headers, timeout=10)
    print(f'响应状态码: {response.status_code}')
    
    # 检查响应头
    print('\n=== 响应头信息 ===')
    for key, value in response.headers.items():
        print(f'{key}: {value}')
    
    # 检查编码
    print('\n=== 编码信息 ===')
    print(f'response.encoding: {response.encoding}')
    print(f'response.apparent_encoding: {response.apparent_encoding}')
    
    # 使用chardet检测编码
    detected = chardet.detect(response.content)
    print(f'chardet检测结果: {detected}')
    
    # 尝试不同的解码方式
    encodings_to_try = [
        response.apparent_encoding,
        'utf-8',
        'gbk',
        'gb2312',
        'iso-8859-1'
    ]
    
    for encoding in encodings_to_try:
        try:
            content = response.content.decode(encoding)
            print(f'\n使用 {encoding} 解码成功，前100字符:')
            print(content[:100])
            print('...')
            
            # 检查是否包含基本的HTML标签
            has_html = '<html' in content.lower()
            has_body = '<body' in content.lower()
            has_div = '<div' in content.lower()
            print(f'包含<html>: {has_html}, <body>: {has_body}, <div>: {has_div}')
            
            # 如果解码成功且包含HTML标签，保存到文件
            if has_html:
                with open(f'baidu_news_{encoding}.html', 'w', encoding=encoding) as f:
                    f.write(content)
                print(f'已保存到 baidu_news_{encoding}.html')
                
                # 尝试解析
                soup = BeautifulSoup(content, 'html.parser')
                print(f'页面标题: {soup.title.string if soup.title else "无标题"}')
                break
                
        except Exception as e:
            print(f'使用 {encoding} 解码失败: {e}')
            
    # 如果都不行，使用response.text
    print('\n=== 最后尝试 response.text ===')
    content = response.text
    print(f'response.text 前100字符:')
    print(content[:100])
    print('...')
    
except Exception as e:
    print(f'发生错误: {e}')
    import traceback
    traceback.print_exc()
