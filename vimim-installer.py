#!/usr/bin/env python3
import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path

def is_linux():
    """检查是否为Linux/Unix系统"""
    return platform.system() in ('Linux', 'Darwin')  # Darwin是macOS

def check_vim_installed():
    """检查vim是否安装"""
    try:
        subprocess.run(['vim', '--version'], check=True, 
                      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def get_vim_install_commands():
    """获取不同系统的vim安装命令"""
    commands = {
        'Ubuntu/Debian': 'sudo apt-get install vim',
        'CentOS/RHEL': 'sudo yum install vim',
        'Fedora': 'sudo dnf install vim',
        'Arch Linux': 'sudo pacman -S vim',
        'macOS (Homebrew)': 'brew install vim',
        'openSUSE': 'sudo zypper install vim'
    }
    return commands

def is_vimim_installed():
    """检查vimim插件是否安装"""
    vimim_dir = Path.home() / '.vim' / 'pack' / 'plugins' / 'start' / 'vimim'
    return vimim_dir.exists()

def online_install():
    """在线安装vimim插件"""
    vimim_dir = Path.home() / '.vim' / 'pack' / 'plugins' / 'start' / 'vimim'
    if vimim_dir.exists():
        print("vimim插件已存在，跳过安装")
        return
    
    print("正在通过git在线安装vimim插件...")
    try:
        subprocess.run([
            'git', 'clone', 
            'https://github.com/vimim/vimim.git',
            str(vimim_dir)
        ], check=True)
        print("vimim插件安装成功")
    except subprocess.CalledProcessError as e:
        print(f"在线安装失败: {e}")
        sys.exit(1)

def offline_install():
    """离线安装vimim插件"""
    src_dir = Path(__file__).parent / 'vimim'
    if not src_dir.exists():
        print("错误：本地vimim目录不存在")
        sys.exit(1)
        
    dest_dir = Path.home() / '.vim' / 'pack' / 'plugins' / 'start' / 'vimim'
    if dest_dir.exists():
        print("vimim插件已存在，跳过安装")
        return
    
    print("正在从本地目录安装vimim插件...")
    try:
        shutil.copytree(src_dir, dest_dir)
        print("vimim插件安装成功")
    except Exception as e:
        print(f"离线安装失败: {e}")
        sys.exit(1)

def main():
    # 检查操作系统
    if not is_linux():
        print("错误：本工具仅支持Linux/Unix系统")
        sys.exit(1)
    
    # 检查vim是否安装
    if not check_vim_installed():
        print("错误：vim未安装")
        print("\n请根据您的系统选择以下命令安装vim:")
        commands = get_vim_install_commands()
        for system, cmd in commands.items():
            print(f"{system}: {cmd}")
        sys.exit(1)
    
    # 检查vimim是否已安装
    if is_vimim_installed():
        print("vimim插件已安装")
        sys.exit(0)
    
    # 提供安装选项
    print("\n请选择vimim插件安装方式:")
    print("1. 在线安装 (需要网络连接)")
    print("2. 离线安装 (使用本地vimim目录)")
    
    try:
        choice = input("请输入选项(1/2): ").strip()
        if choice == '1':
            online_install()
        elif choice == '2':
            offline_install()
        else:
            print("无效选项")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n安装取消")
        sys.exit(1)

if __name__ == "__main__":
    main()
