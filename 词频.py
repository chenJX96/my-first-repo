from pathlib import Path
import re, json

路径 = Path('C:/Users/eee/Desktop/第十章/learning_python.txt')
全文 = 路径.read_text(encoding='utf-8')
words = re.findall(r"[a-zA-Z']+", 全文.lower())    # ← 清洗一步到位

词频 = {}
for 词 in words:
    词频[词] = 词频.get(词, 0) + 1
排名 = sorted(词频.items(), key=lambda x: x[1], reverse=True)
前10 = 排名[:10]

with open(str(路径.parent / 'word_freq.json'), 'w', encoding='utf-8') as f:
    json.dump(词频, f, ensure_ascii=False)          # 顺手把上次那个相对路径隐患也修了
for 名次, (词, 次) in enumerate(前10, 1):
    print(f"{名次}-{词} {次}")