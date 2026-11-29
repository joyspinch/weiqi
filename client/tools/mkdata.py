#!/usr/bin/env python3
"""把 WQ_TOOL=gen 的输出合成 client/src/WqData.zan。
用法：python3 mkdata.py problems.txt > ../src/WqData.zan
行格式：局面(81 字符)|目标(K杀/L活/C吃)|目标子|正解(逗号)|主线|玩家着数|难度"""
import sys
order = {'C': 0, 'K': 1, 'L': 2}
rows = [l.strip()[2:] for l in open(sys.argv[1]) if l.startswith('Q|')]
items = []
for r in rows:
    f = r.split('|')
    board, goal, diff = f[0], f[1], int(f[6])
    empt = sum(1 for ch in board if ch == '+')
    corner = any(board[y*9+x] in '+xo' for x in range(2) for y in range(2))
    where = '角部' if corner else '边上'
    if goal == 'C': title = '吃子 · %d 手' % int(f[5])
    elif goal == 'K': title = '%s%d目 · 黑先杀' % (where, empt)
    else: title = '%s%d目 · 黑先活' % (where, empt)
    items.append((order[goal], diff, r + '|' + title))
items.sort(key=lambda t: (t[0], t[1]))
print('// 由 client/tools/mkdata.py 生成：题目来自 WQ_TOOL=gen（随机眼形/吃子局面 + 区域死活求解器验证唯一正解）。请勿手改。')
print('public class WqData {')
print('    // 局面|目标|目标子|正解|主线|玩家着数|难度|标题')
print('    public static string[] Problems = new string[] {')
for _, _, r in items: print('        "%s",' % r)
print('    };')
print('}')
