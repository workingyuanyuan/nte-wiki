# Writes the Simplified Chinese pages (src/content/docs/zh-cn/) from the Traditional
# Chinese pages (src/content/docs/zh-tw/). Run it after every change to a zh-tw page:
#
#   uv run --with opencc-python-reimplemented scripts/to-zh-cn.py
#
# Steps: replace Taiwan wording with the wording of the official Simplified Chinese
# notices (VOC), convert the characters (OpenCC tw2s), swap the title with its
# Simplified alias, and point links at /zh-cn/. Source URLs are kept as they are.
# Then run pipeline/build_pages.py, which puts the official Simplified game text into the
# archive and voice line pages and the Outfits tables, and writes the lists of those pages
# (characters/archives.md, characters/voices.md), the anomaly pages
# (anomalies/), the item and achievement lists (items/) and systems/life-skills from their records
# in every language.
# OpenCC's phrase mode (tw2sp) is not used: it rewrites game terms (支援技能, 角色資料).

import glob
import os
import re
import sys

from opencc import OpenCC

cc = OpenCC('tw2s')
root = sys.argv[1] if len(sys.argv) > 1 else 'src/content/docs'

# Taiwan wording -> wording found in the notices under nte.perfectworld.com/cn/.
# Applied in order, before the character conversion. Add a pair when a zh-tw page
# brings in a new Taiwan term or a name that the two services write differently.
VOC = [
    # Names that differ between the Taiwan and the Simplified Chinese notices
    ('掏方斯記', '淘方斯记'), ('末班公車之夜', '末班公交车之夜'), ('神秘鈕扣', '神秘纽扣'), ('鈕扣商店', '纽扣商店'),
    ('不曾想像的未來', '不曾想象的未来'), ('電子螢幕', '电子屏幕'),
    ('惡夢週目', '噩梦周目'),
    ('線上對戰', '在线对战'), ('「螢幕之外」', '「荧幕之外」'),
    ('浮冰電影票', '浮冰影券'), ('薄荷的金鑰', '薄荷的密钥'),
    # Skill and Awakening names whose Taiwan text (NTE_Assets zh-Hant) differs in wording from the Simplified game text
    ('適當惡趣味', '适度恶趣味'), ('渡惡', '度恶'), ('適度上班', '适度上工'), ('鐵騎快遞', '铁骑速递'), ('店長威勢', '店主威势'),
    ('無意識回應', '无意识响应'), ('起床氣載入中', '起床气加载中'), ('惡夢', '噩梦'), ('終局清帳', '终局清账'),
    ('井然有序的待辦', '秩序井然的待办'), ('天才轉校生報到', '天才转校生报道'), ('訪問回應超時', '访问响应超时'),
    ('煙火，悄然無聲', '烟花，悄然无声'), ('耳機裡的底噪', '耳机里的底噪声'),
    # Arc and material names whose Taiwan text (everness.info, NTE_Assets zh-Hant) differs in wording from the Simplified game text
    ('休假日', '休息日'), ('光波暈眩，迷走狂歡', '光波眩晕，迷走狂欢'), ('上膛騎士火星塞', '上膛骑士火花塞'),
    ('水月色Pick', '水月色拨片'), ('名為炫耀的裙擺', '名为炫耀的裙袂'), ('液態夢試用包', '液态梦试用装'),
    ('液態夢旅行組', '液态梦旅行装'),
    # Attack type whose Taiwan name differs in wording (game text: NTE_Assets zh-Hant, zh-Hans)
    ('落下攻擊', '下落攻击'),
    # Zero's passive (game text: NTE_Assets zh-Hant, zh-Hans)
    ('基礎攻擊力的50%恢復生命', '基础攻击力的50%回复生命'),
    # Nitsa's skill texts, until her game files are in the records (game text: Everness zh-Hant, zh-Hans)
    ('進行最多5段的連續攻擊，造成魂屬性', '進行至多5段的連續攻擊，造成魂屬性'),
    ('妮夏的專屬戰鬥資源，最多累計', '妮夏的專屬戰鬥資源，至多累計'),
    ('「懼形」進行最多3段連續攻擊', '「懼形」進行至多3段連續攻擊'),
    ('妮夏的魂屬性傷害提升，最多疊加3層', '妮夏的魂屬性傷害提升，至多疊加3層'),
    ('持續30秒且最多疊加2層，隨後前臺角色和妮夏', '持續30秒且至多疊加2層，隨後前臺角色和妮夏'),
    ('該效果每18秒最多觸發1次', '該效果每18秒至多觸發1次'),
    ('兩種抗性降低效果分別持續25秒，最多疊加', '兩種抗性降低效果分別持續25秒，至多疊加'),
    ('「超共感狀態」下可以釋放。最多釋放3段', '「超共感狀態」下可以釋放。至多釋放3段'),
    ('獲得「重塑的自我」或「煥然的決心」時，妮夏傷害提升4%，該效果持續30秒，最多疊加', '獲得「重塑的自我」或「煥然的決心」時，妮夏傷害提升4%，該效果持續30秒，至多疊加'),
    ('並使妮夏防禦力提升10%，該效果持續20秒，最多疊加', '並使妮夏防禦力提升10%，該效果持續20秒，至多疊加'),
    ('每有1層使妮夏暴擊傷害提升10%，持續30秒，最多疊加', '每有1層使妮夏暴擊傷害提升10%，持續30秒，至多疊加'),
    ('緊繃的思緒隨身體一起放鬆', '緊繃的思緒隨身體一同放鬆'),
    # A skill of Exe's, as the Taiwan notice of Version 1.6 writes it
    ('實體層侵入', '物理层侵入'),
    # Wording
    ('中預設只有', '中默认只有'), ('傷害預設上限', '伤害默认上限'), ('遊戲檔案', '游戏文件'),
    ('簡訊對話', '消息对话'), ('預先下載', '预下载'), ('永久販售', '永久在售'), ('販售', '出售'),
    ('攝影機', '摄像机'), ('機車', '摩托车'), ('儲存格', '单元格'), ('選單列', '菜单栏'),
    ('選單', '菜单'), ('身分', '身份'), ('背景設定', '背景设定'), ('設定', '设置'), ('介面', '界面'),
    ('伺服器', '服务器'), ('透過', '通过'), ('帳號', '账号'), ('登入', '登录'), ('資訊', '信息'),
    ('邀請連結', '邀请链接'), ('行動裝置', '移动设备'), ('儲值', '充值'), ('儲存空間', '存储空间'),
    ('64 位元', '64 位'), ('記憶體', '内存'), ('字元', '字符'), ('電子信箱', '电子邮箱'),
    ('無須課金', '无须付费'), ('連線', '联机'), ('台港澳', '港澳台'), ('洋裝', '连衣裙'),
    ('計畫', '计划'), ('網路', '网络'), ('型態', '形态'), ('暫存空間', '临时空间'),
    ('滑翔翼造型', '滑翔翼皮肤'), ('危險委託', '高危委托'),
    ('檢舉', '举报'), ('計程車', '出租车'),
    # Devices and key names (systems/controls), as the game's Simplified settings text writes them
    ('顯示滑鼠', '呼出鼠标'), ('滑鼠', '鼠标'), ('手把', '手柄'), ('空白鍵', '空格键'), ('煞車', '刹车'), ('側拍', '抓拍'), ('甩尾', '漂移'),
    ('功能表', '菜单'), ('觸控板', '触摸板'), ('檢視鍵', '视图键'), ('預設按鍵', '默认按键'), ('預設鍵', '默认键'),
    ('按鍵資料表', '按键数据表'),
    ('圖示', '图标'), ('分頁', '标签页'), ('鍵盤配置', '键盘布局'), ('（預設開啟）', '（默认开启）'), ('離開目前畫面', '离开当前画面'),
    ('由左數來第四個', '从左数第四个'), ('由左到右依序', '从左到右依次'), ('開啟智慧駕駛', '开启智能驾驶'),
]

# The names page quotes Traditional Chinese names in its prose; put them back after conversion.
NAMES_FIX = [
    ('有两种写法：法帝娅（官网角色介绍）与法蒂娅（', '有两种写法：法帝婭（官网角色介绍）与法蒂婭（'),
    ('光、灵、咒、魂出自港澳台服', '光、靈、咒、魂出自港澳台服'),
    ('繁体中文栏位依港澳台服为准，简体中文栏位依', '繁体中文一栏以港澳台服为准，简体中文一栏以'),
]


# Japanese in a zh-tw table is written in Japanese script and never converted: a cell segment
# "日文：..." (the Japanese voice actors of the Profile table, 長縄まりあ, 長谷川育美), and the
# language's own name 日本語. KANA_RUN finds the Japanese runs that the check in page() looks for.
JA_SEGMENT = re.compile(r'日文：[^；|]+|日本語')
KANA_RUN = re.compile(r'[\u3005\u4e00-\u9fff\u3041-\u3096\u30a1-\u30fa\u30fc]*[\u3041-\u3096\u30a1-\u30fa\u30fc][\u3005\u4e00-\u9fff\u3041-\u3096\u30a1-\u30fa\u30fc]*')


def conv_keep_ja(s):
    """conv(), except for the Japanese segments of the line."""
    out, at = [], 0
    for m in JA_SEGMENT.finditer(s):
        out += [conv(s[at:m.start()]), m.group(0)]
        at = m.end()
    return ''.join(out) + conv(s[at:])


def conv(s):
    for a, b in VOC:
        s = s.replace(a, b)
    # 支援 is 'support' as a game role (kept) and 'supports' as a verb (支持 in Simplified usage).
    s = re.sub('支援(?!技能|角色)', '支持', s)
    return cc.convert(s)


def page(src, rel):
    text = open(src, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    lines, body = m.group(1).split('\n'), m.group(2)

    title = next(l for l in lines if l.startswith('title:'))[6:].strip()
    start = next((k for k, l in enumerate(lines) if l.startswith('aliases:')), None)
    aliases, end = [], None
    if start is not None:
        end = start + 1
        while end < len(lines) and lines[end].startswith('  - '):
            aliases.append(lines[end][4:])
            end += 1
    # The Simplified name is an alias of the zh-tw page: it becomes the title, and the
    # Traditional title takes its place among the aliases.
    simplified = conv(title)
    if simplified != title:
        if simplified not in aliases:
            sys.exit(f'{rel}: add the alias "{simplified}" to the zh-tw page')
        aliases = [title if a == simplified else a for a in aliases]
        title = simplified

    out = []
    for k, l in enumerate(lines):
        if l.startswith('title:'):
            out.append('title: ' + title)
        elif start is not None and start < k < end:
            out.append('  - ' + aliases[k - start - 1])
        elif l.lstrip().startswith('url:'):
            out.append(l)
        else:
            out.append(conv(l))
    front = '\n'.join(out)

    if rel == 'names.md':
        # Table rows hold names in each script and stay as written; only header rows are converted.
        body = '\n'.join(
            l if l.startswith('| ') and not l.startswith('| 英文') else conv(l) for l in body.split('\n')
        )
        for a, b in NAMES_FIX:
            if a not in front + body:
                sys.exit(f'names.md: NAMES_FIX entry no longer matches: {a}')
            front, body = front.replace(a, b), body.replace(a, b)
    else:
        if '```' in body:
            sys.exit(f'{rel}: code blocks are not handled; keep them unconverted before using them')
        body = '\n'.join(conv_keep_ja(l) if l.startswith('|') else conv(l) for l in body.split('\n'))
    body = body.replace('/zh-tw/', '/zh-cn/')
    # Every Japanese run of the zh-tw page (kana with the kanji around it; not the middle dot ・,
    # which Chinese names use too) is still in the output.
    for run in sorted(set(KANA_RUN.findall(text.split('\n---\n', 1)[1]))):
        if run not in body:
            sys.exit(f'{rel}: the Japanese text "{run}" was converted; keep it with JA_SEGMENT')

    dst = os.path.join(root, 'zh-cn', rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write('---\n' + front + '\n---\n' + body)


if __name__ == '__main__':
    base = os.path.join(root, 'zh-tw')
    files = sorted(glob.glob(base + '/**/*.md', recursive=True))
    # Archive pages carry each language's own game text; pipeline/build_pages.py writes the
    # Simplified Chinese ones from the Simplified game data, so they are not converted here.
    files = [f for f in files if not re.search(r'/characters/[^/]+/(archive|voice)\.md$|/characters/(archives|voices)\.md$|/anomalies/|/items/|/community/|/systems/(index|life-skills)\.md$', f)]
    for f in files:
        page(f, os.path.relpath(f, base))
    print(len(files), 'pages written to', os.path.join(root, 'zh-cn'))
