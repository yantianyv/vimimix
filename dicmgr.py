import os
import shutil
from pathlib import Path

def get_txt_files():
    """获取dictionary目录下的所有txt文件"""
    return [f for f in os.listdir('dictionary') if f.endswith('.txt')]

def load_dictionary(file_path):
    """加载字典文件"""
    dictionary = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            if len(parts) < 2:  # 至少需要输入码和字词
                continue
            input_code = parts[0]
            words = parts[1].split(' ')
            # 确保单一字词有"--"填充
            if len(words) == 1:
                words.append('--')
            dictionary[input_code] = words
    return dictionary

def save_dictionary(file_path, dictionary):
    """保存字典到文件"""
    with open(file_path, 'w', encoding='utf-8') as f:
        for input_code, words in dictionary.items():
            # 确保保存时单一字词有"--"填充
            if len(words) == 1:
                words.append('--')
            words_str = ' '.join(words)
            f.write(f"{input_code}\t{words_str}\n")

def install_dictionary(source_path):
    """安装字典到vimim目录"""
    vimim_dir = Path.home() / '.vim' / 'pack' / 'plugins' / 'start' / 'vimim' / 'plugin'
    if not vimim_dir.exists():
        print("错误：vimim目录不存在，请先安装vimim插件")
        return False
    
    target_path = vimim_dir / 'vimim.txt'
    
    # 备份原字典
    if target_path.exists():
        backup_path = vimim_dir / 'vimim.txt.bak'
        shutil.copy2(target_path, backup_path)
        print(f"已备份原字典到 {backup_path}")
    
    # 安装新字典
    shutil.copy2(source_path, target_path)
    print(f"字典已安装到 {target_path}")
    return True

def query_word(dictionary, input_code):
    """查询输入码对应的字词"""
    return dictionary.get(input_code, None)

def reverse_query(dictionary, word):
    """反查字词对应的输入码"""
    return [code for code, words in dictionary.items() if word in words]

def update_entry(dictionary, input_code, word, add=True):
    """添加或删除条目"""
    if add:
        # 添加或更新条目
        if input_code in dictionary:
            if word not in dictionary[input_code]:
                dictionary[input_code].append(word)
                # 如果之前只有一个词（包括"--"），现在有两个词了，可以移除"--"
                if len(dictionary[input_code]) == 2 and dictionary[input_code][1] == '--':
                    dictionary[input_code].pop()
        else:
            dictionary[input_code] = [word, '--']  # 新条目总是添加"--"
    else:
        # 删除条目
        if input_code in dictionary:
            if word in dictionary[input_code]:
                dictionary[input_code].remove(word)
                # 如果删除后只剩一个词（且不是"--"），添加"--"
                if len(dictionary[input_code]) == 1 and dictionary[input_code][0] != '--':
                    dictionary[input_code].append('--')
                # 如果没有字词了，删除整个输入码
                elif not dictionary[input_code]:
                    del dictionary[input_code]
            else:
                return False
        else:
            return False
    return True

def main():
    print("当前目录下的txt文件:")
    txt_files = get_txt_files()
    if not txt_files:
        print("没有找到任何txt文件")
        return
    
    for i, f in enumerate(txt_files, 1):
        print(f"{i}. {f}")
    
    try:
        choice = int(input("请选择要操作的字典文件(输入编号): ")) - 1
        if choice < 0 or choice >= len(txt_files):
            raise ValueError
        selected_file = "dictionary/" + txt_files[choice]
    except (ValueError, IndexError):
        print("无效的选择")
        return
    
    dictionary = load_dictionary(selected_file)
    print(f"已加载字典 '{selected_file}'，共 {len(dictionary)} 个输入码")
    
    while True:
        print("\n请选择操作:")
        print("1. 安装字典")
        print("2. 查询输入码")
        print("3. 反查字词")
        print("4. 添加/更新字词")
        print("5. 删除字词")
        print("6. 保存字典")
        print("7. 退出")
        
        try:
            choice = int(input("请输入操作编号: "))
        except ValueError:
            print("请输入有效的数字")
            continue
        
        if choice == 1:  # 安装字典
            if install_dictionary(selected_file):
                print("字典安装成功")
            else:
                print("字典安装失败")
        
        elif choice == 2:  # 查询输入码
            input_code = input("请输入要查询的输入码: ")
            result = query_word(dictionary, input_code)
            if result:
                print(f"输入码: {input_code}")
                print(f"字词: {' '.join(result)}")
            else:
                print("未找到该输入码")
        
        elif choice == 3:  # 反查字词
            word = input("请输入要反查的字词: ")
            results = reverse_query(dictionary, word)
            if results:
                print(f"找到 {len(results)} 个匹配:")
                for code in results:
                    print(f"输入码: {code}")
            else:
                print("未找到该字词")
        
        elif choice == 4:  # 添加/更新字词
            input_code = input("请输入输入码: ")
            word = input("请输入要添加的字词: ")
            if update_entry(dictionary, input_code, word, add=True):
                print("字词添加/更新成功")
            else:
                print("操作失败")
        
        elif choice == 5:  # 删除字词
            input_code = input("请输入输入码: ")
            word = input("请输入要删除的字词: ")
            if update_entry(dictionary, input_code, word, add=False):
                print("字词删除成功")
            else:
                print("未找到该输入码或字词")
        
        elif choice == 6:  # 保存字典
            save_dictionary(selected_file, dictionary)
            print(f"字典已保存到 {selected_file}")
        
        elif choice == 7:  # 退出
            print("退出程序")
            break
        
        else:
            print("无效的操作编号")

if __name__ == "__main__":
    main()
