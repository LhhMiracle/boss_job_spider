"""
保存Cookie工具 - 手动登录后保存cookie
"""

import time
import json
import pickle
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def save_cookies():
    """手动登录并保存cookies"""

    print("="*60)
    print("Boss直聘 Cookie 保存工具")
    print("="*60)
    print()
    print("使用说明：")
    print("1. 程序会打开Boss直聘网站")
    print("2. 请在浏览器中手动登录Boss直聘")
    print("3. 登录完成后，在终端按回车键")
    print("4. 程序会自动保存你的登录信息")
    print()
    print("="*60)

    input("准备好了吗？按回车键开始...")

    # 设置浏览器（不使用无头模式，需要手动操作）
    chrome_options = Options()
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--window-size=1200,900')
    chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        # 访问Boss直聘首页
        print("\n正在打开Boss直聘...")
        driver.get("https://www.zhipin.com")

        print("\n请在浏览器窗口中：")
        print("1. 点击'登录'按钮")
        print("2. 使用手机号/微信等方式登录")
        print("3. 登录成功后，确保能看到个人头像")
        print()
        print("完成登录后，请回到终端")

        input("\n登录完成了吗？按回车键继续...")

        # 等待一下确保登录状态稳定
        print("\n正在保存登录信息...")
        time.sleep(2)

        # 保存cookies（两种格式都保存）
        cookies = driver.get_cookies()

        # 保存为JSON格式
        with open('data/boss_cookies.json', 'w', encoding='utf-8') as f:
            json.dump(cookies, f, ensure_ascii=False, indent=2)

        # 保存为pickle格式（备用）
        with open('data/boss_cookies.pkl', 'wb') as f:
            pickle.dump(cookies, f)

        print("\n✓ Cookie已保存到:")
        print("  - data/boss_cookies.json")
        print("  - data/boss_cookies.pkl")

        # 验证登录状态
        print("\n验证登录状态...")
        driver.get("https://www.zhipin.com/web/geek/job?query=Python&city=101010100")
        time.sleep(3)

        # 检查是否登录成功
        page_source = driver.page_source
        if '退出' in page_source or 'logout' in page_source.lower():
            print("✓ 登录状态验证成功！")
        else:
            print("⚠️  无法确认登录状态，但cookie已保存")

        print("\n提示: 浏览器会在5秒后关闭")
        time.sleep(5)

        print("\n="*60)
        print("完成！现在可以运行爬虫了")
        print("运行命令: python boss_spider_with_cookies.py")
        print("="*60)

    except Exception as e:
        print(f"\n错误: {e}")

    finally:
        driver.quit()
        print("\n浏览器已关闭")


if __name__ == '__main__':
    save_cookies()
