with open('baidu_news_full.html', 'r', encoding='utf-8') as f:
    content = f.read()
    
print('页面前1000字符:')
print('=' * 50)
print(content[:1000])
print('\n\n=== 页面后1000字符 ===')
print('=' * 50)
print(content[-1000:])
print(f'\n\n页面总长度: {len(content)} 字符')
print(f'包含<body>标签: {"<body>" in content}')
print(f'包含<div>标签: {"<div>" in content}')
print(f'包含<a>标签: {"<a" in content}')
print(f'包含charset=utf-8: {"charset=utf-8" in content}')
