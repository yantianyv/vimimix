import pypinyin
from collections import defaultdict

# 自然码双拼映射表
ZRM_MAP = {
    'a': 'aa', 'ai': 'ai', 'an': 'an', 'ang': 'ah', 'ao': 'ao',
    'ba': 'ba', 'bai': 'bl', 'ban': 'bj', 'bang': 'bh', 'bao': 'bk',
    'bei': 'bz', 'ben': 'bf', 'beng': 'bg', 'bi': 'bi', 'bian': 'bm',
    'biao': 'bc', 'bie': 'bx', 'bin': 'bn', 'bing': 'by', 'bo': 'bo',
    'bu': 'bu',
    'ca': 'ca', 'cai': 'cl', 'can': 'cj', 'cang': 'ch', 'cao': 'ck',
    'ce': 'ce', 'cen': 'cf', 'ceng': 'cg', 'ci': 'ci', 'cong': 'cs',
    'cou': 'cb', 'cu': 'cu', 'cuan': 'cr', 'cui': 'cv', 'cun': 'cp',
    'cuo': 'co',
    'cha':'ia', 'che':'ie', 'chi':'ii', 'chu':'iu', 
    'chai':'il', 'chui':'iv', 'chao':'ik', 'chou':'ib', 
    'chan':'ij', 'chen':'if', 'chun':'ip', 'chang':'ih', 'cheng':'ig', 'chong':'is',
    'chuo':'io', 'chuai':'iy', 'chuan':'ir', 'chuang':'id',
    'da': 'da', 'dai': 'dl', 'dan': 'dj', 'dang': 'dh', 'dao': 'dk',
    'de': 'de', 'dei': 'dz', 'deng': 'dg', 'di': 'di', 'dian': 'dm',
    'diao': 'dc', 'die': 'dx', 'ding': 'dy', 'diu': 'dq', 'dong': 'ds',
    'dou': 'db', 'du': 'du', 'duan': 'dr', 'dui': 'dv', 'dun': 'dp',
    'duo': 'do',
    'e': 'ee', 'ei': 'ei', 'en': 'en', 'eng': 'eg', 'er': 'er',
    'fa': 'fa', 'fan': 'fj', 'fang': 'fh', 'fei': 'fz', 'fen': 'ff',
    'feng': 'fg', 'fo': 'fo', 'fou': 'fb', 'fu': 'fu',
    'ga': 'ga', 'gai': 'gl', 'gan': 'gj', 'gang': 'gh', 'gao': 'gk',
    'ge': 'ge', 'gei': 'gz', 'gen': 'gf', 'geng': 'gg', 'gong': 'gs',
    'gou': 'gb', 'gu': 'gu', 'gua': 'gw', 'guai': 'gy', 'guan': 'gr',
    'guang': 'gd', 'gui': 'gv', 'gun': 'gp', 'guo': 'go',
    'ha': 'ha', 'hai': 'hl', 'han': 'hj', 'hang': 'hh', 'hao': 'hk',
    'he': 'he', 'hei': 'hz', 'hen': 'hf', 'heng': 'hg', 'hong': 'hs',
    'hou': 'hb', 'hu': 'hu', 'hua': 'hw', 'huai': 'hy', 'huan': 'hr',
    'huang': 'hd', 'hui': 'hv', 'hun': 'hp', 'huo': 'ho',
    'ji': 'ji', 'jia': 'jw', 'jian': 'jm', 'jiang': 'jd', 'jiao': 'jc',
    'jie': 'jx', 'jin': 'jn', 'jing': 'jy', 'jiong': 'js', 'jiu': 'jq',
    'ju': 'ju', 'juan': 'jr', 'jue': 'jt', 'jun': 'jp',
    'ka': 'ka', 'kai': 'kl', 'kan': 'kj', 'kang': 'kh', 'kao': 'kk',
    'ke': 'ke', 'ken': 'kf', 'keng': 'kg', 'kong': 'ks', 'kou': 'kb',
    'ku': 'ku', 'kua': 'kw', 'kuai': 'ky', 'kuan': 'kr', 'kuang': 'kd',
    'kui': 'kv', 'kun': 'kp', 'kuo': 'ko',
    'la': 'la', 'lai': 'll', 'lan': 'lj', 'lang': 'lh', 'lao': 'lk',
    'le': 'le', 'lei': 'lz', 'leng': 'lg', 'li': 'li', 'lia': 'lw',
    'lian': 'lm', 'liang': 'ld', 'liao': 'lc', 'lie': 'lx', 'lin': 'ln',
    'ling': 'ly', 'liu': 'lq', 'long': 'ls', 'lou': 'lb', 'lu' : 'lu','lv': 'lv',
    'luan': 'lr', 'lve': 'lt', 'lun': 'lp', 'luo': 'lo',
    'ma': 'ma', 'mai': 'ml', 'man': 'mj', 'mang': 'mh', 'mao': 'mk',
    'me': 'me', 'mei': 'mz', 'men': 'mf', 'meng': 'mg', 'mi': 'mi',
    'mian': 'mm', 'miao': 'mc', 'mie': 'mx', 'min': 'mn', 'ming': 'my',
    'miu': 'mq', 'mo': 'mo', 'mou': 'mb', 'mu': 'mu',
    'na': 'na', 'nai': 'nl', 'nan': 'nj', 'nang': 'nh', 'nao': 'nk',
    'ne': 'ne', 'nei': 'nz', 'nen': 'nf', 'neng': 'ng', 'ni': 'ni',
    'nian': 'nm', 'niang': 'nd', 'niao': 'nc', 'nie': 'nx', 'nin': 'nn',
    'ning': 'ny', 'niu': 'nq', 'nong': 'ns', 'nou': 'nb', 'nu':'nu','nv': 'nv',
    'nuan': 'nr', 'nve': 'nt', 'nuo': 'no',
    'o': 'oo', 'ou': 'ou',
    'pa': 'pa', 'pai': 'pl', 'pan': 'pj', 'pang': 'ph', 'pao': 'pk',
    'pei': 'pz', 'pen': 'pf', 'peng': 'pg', 'pi': 'pi', 'pian': 'pm',
    'piao': 'pc', 'pie': 'px', 'pin': 'pn', 'ping': 'py', 'po': 'po',
    'pou': 'pb', 'pu': 'pu',
    'qi': 'qi', 'qia': 'qw', 'qian': 'qm', 'qiang': 'qd', 'qiao': 'qc',
    'qie': 'qx', 'qin': 'qn', 'qing': 'qy', 'qiong': 'qs', 'qiu': 'qq',
    'qu': 'qu', 'quan': 'qr', 'que': 'qt', 'qun': 'qp',
    'ran': 'rj', 'rang': 'rh', 'rao': 'rk', 're': 're', 'ren': 'rf',
    'reng': 'rg', 'ri': 'ri', 'rong': 'rs', 'rou': 'rb', 'ru': 'ru',
    'ruan': 'rr', 'rui': 'rv', 'run': 'rp', 'ruo': 'ro',
    'sa': 'sa', 'sai': 'sl', 'san': 'sj', 'sang': 'sh', 'sao': 'sk',
    'se': 'se', 'sen': 'sf', 'seng': 'sg', 'si': 'si', 'song': 'ss',
    'sou': 'sb', 'su': 'su', 'suan': 'sr', 'sui': 'sv', 'sun': 'sp',
    'suo': 'so',
    'sha': 'ua', 'shai': 'ul', 'shan': 'uj', 'shang': 'uh', 'shao': 'uk',
    'she': 'ue', 'shei': 'uz', 'shen': 'uf', 'sheng': 'ug', 'shi': 'ui',
    'shou': 'ub', 'shu': 'uu', 'shua': 'uw', 'shuai': 'uy', 'shuan': 'ur',
    'shuang': 'ud', 'shui': 'uv', 'shun': 'up', 'shuo': 'uo',
    'ta': 'ta', 'tai': 'tl', 'tan': 'tj', 'tang': 'th', 'tao': 'tk',
    'te': 'te', 'teng': 'tg', 'ti': 'ti', 'tian': 'tm', 'tiao': 'tc',
    'tie': 'tx', 'ting': 'ty', 'tong': 'ts', 'tou': 'tb', 'tu': 'tu',
    'tuan': 'tr', 'tui': 'tv', 'tun': 'tp', 'tuo': 'to',
    'wa': 'wa', 'wai': 'wl', 'wan': 'wj', 'wang': 'wh', 'wei': 'wz',
    'wen': 'wf', 'weng': 'wg', 'wo': 'wo', 'wu': 'wu',
    'xi': 'xi', 'xia': 'xw', 'xian': 'xm', 'xiang': 'xd', 'xiao': 'xc',
    'xie': 'xx', 'xin': 'xn', 'xing': 'xy', 'xiong': 'xs', 'xiu': 'xq',
    'xu': 'xu', 'xuan': 'xr', 'xue': 'xt', 'xun': 'xp',
    'ya': 'ya', 'yan': 'yj', 'yang': 'yh', 'yao': 'yk', 'ye': 'ye',
    'yi': 'yi', 'yin': 'yn', 'ying': 'yy', 'yo': 'yo', 'yong': 'ys',
    'you': 'yb', 'yu': 'yu', 'yuan': 'yr', 'yue': 'yt', 'yun': 'yp',
    'za': 'za', 'zai': 'zl', 'zan': 'zj', 'zang': 'zh', 'zao': 'zk',
    'ze': 'ze', 'zei': 'zz', 'zen': 'zf', 'zeng': 'zg', 'zi': 'zi',
    'zong': 'zs', 'zou': 'zb', 'zu': 'zu', 'zuan': 'zr', 'zui': 'zv',
    'zun': 'zp', 'zuo': 'zo',
    'zha': 'va', 'zhai': 'vl', 'zhan': 'vj', 'zhang': 'vh', 'zhao': 'vk',
    'zhe': 've', 'zhei': 'vz', 'zhen': 'vf', 'zheng': 'vg', 'zhi': 'vi',
    'zhong': 'vs', 'zhou': 'vb', 'zhu': 'vu', 'zhua': 'vw', 'zhuai': 'vy',
    'zhuan': 'vr', 'zhuang': 'vd', 'zhui': 'vv', 'zhun': 'vp', 'zhuo': 'vo'
}

def get_zrm(pinyin):
    """将拼音转换为自然码双拼"""
    # 处理特殊拼音
    if pinyin == 'iong':
        return 'is'
    if pinyin == 'ng':
        return 'en'

    # 查找映射表
    return ZRM_MAP.get(pinyin, '')


def process_characters(
    input_file="dictionary/freq.txt", output_file="dictionary/ziranma.txt"
):
    # 读取输入文件
    with open(input_file, 'r', encoding='utf-8') as f:
        chars = f.read().strip()

    # 存储字符及其拼音和顺序
    char_info = []
    for idx, char in enumerate(chars):
        # 获取所有可能的拼音（处理多音字）
        pinyins = pypinyin.pinyin(char, style=pypinyin.NORMAL, heteronym=True)[0]

        # 转换为自然码双拼
        zrms = []
        for pinyin in pinyins:
            # 处理拼音中的ü
            pinyin = pinyin.replace('ü', 'v')

            # 转换为自然码双拼
            zrm = get_zrm(pinyin)
            if zrm:
                zrms.append(zrm)

        # 如果没有找到对应的双拼码，使用原始拼音
        if not zrms:
            zrms = [pinyins[0][:2]]  # 简单截取前两个字符作为回退
            print(f"[warning] {char}({pinyins}) 匹配不到，已使用 {zrms} 代替")

        # 存储字符信息
        char_info.append({
            'char': char,
            'zrms': zrms,
            'order': idx
        })

    # 按双拼码分组并保持原始顺序
    zrm_groups = defaultdict(list)
    for info in char_info:
        # 使用第一个双拼码（如果有多个）
        zrm = info['zrms'][0]
        zrm_groups[zrm].append((info['order'], info['char']))

    # 按双拼码排序
    sorted_zrms = sorted(zrm_groups.keys())

    # 写入输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        for zrm in sorted_zrms:
            # 获取该双拼码对应的所有字符，按原始顺序排序
            chars_in_group = sorted(zrm_groups[zrm], key=lambda x: x[0])
            chars_str = ' '.join(char for (order, char) in chars_in_group)

            # 写入文件
            f.write(f"{zrm}\t{chars_str}\n")


def mix(file1, file2):
    # 读取第一个文件的内容并构建字典
    file1_data = {}
    with open("dictionary/" + file1, "r", encoding="utf-8") as f1:
        for line in f1:
            parts = line.strip().split('\t')
            if len(parts) >= 2:
                code = parts[0]
                words = parts[1].split(' ')
                file1_data[code] = words

    # 读取第二个文件的内容并构建字典
    file2_data = {}
    with open("dictionary/" + file2, "r", encoding="utf-8") as f2:
        for line in f2:
            parts = line.strip().split('\t')
            if len(parts) >= 2:
                code = parts[0]
                words = parts[1].split(' ')
                file2_data[code] = words

    # 合并两个字典，保留所有编码
    all_codes = set(file1_data.keys()).union(set(file2_data.keys()))
    merged_data = {}

    for code in all_codes:
        words = []
        if code in file1_data:
            words.extend(file1_data[code])
        if code in file2_data:
            words.extend(file2_data[code])
        if len(words) == 1:
            words.append("--")
        merged_data[code] = words

    # 将合并后的数据写入新文件
    output_file = f"dictionary/52mixed.txt"
    with open(output_file, 'w', encoding='utf-8') as out_file:
        for code in sorted(merged_data.keys()):
            line = f"{code}\t{' '.join(merged_data[code])}\n"
            out_file.write(line)

    return output_file

if __name__ == "__main__":
    process_characters()
    mix("wubi_newbc.txt","ziranma.txt")
