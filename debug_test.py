"""
调试脚本 - 查看实际返回的页面内容
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def debug_boss():
    """调试Boss直聘访问"""

    print("="*60)
    print("调试模式 - 查看Boss直聘返回的内容")
    print("="*60)

    # 设置浏览器
    chrome_options = Options()
    # chrome_options.add_argument('--headless')  # 先不用无头模式，看看实际页面
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        url = "https://www.zhipin.com/web/geek/job?query=Python开发&city=101010100&page=1"
        print(f"\n访问URL: {url}")
        print("请稍候...")

        driver.get(url)
        time.sleep(5)  # 等待页面加载

        # 保存页面源代码
        html_file = 'data/debug_page.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(driver.page_source)

        print(f"\n页面HTML已保存到: {html_file}")

        # 获取页面标题
        print(f"页面标题: {driver.title}")

        # 检查是否有登录提示
        page_text = driver.page_source.lower()
        if '登录' in page_text or 'login' in page_text:
            print("\n检测到: 页面可能需要登录")

        if '验证' in page_text or 'verify' in page_text:
            print("检测到: 页面可能需要验证")

        if 'job-card' in page_text:
            print("检测到: 找到职位卡片相关内容")
        else:
            print("检测到: 未找到职位卡片，可能被拦截")

        # 截图
        screenshot_file = 'data/debug_screenshot.png'
        driver.save_screenshot(screenshot_file)
        print(f"页面截图已保存到: {screenshot_file}")

        print("\n提示: 浏览器窗口会保持打开30秒，你可以查看实际页面")
        print("如果需要手动登录或验证，请在浏览器窗口中操作")
        time.sleep(30)

    except Exception as e:
        print(f"\n错误: {e}")

    finally:
        driver.quit()
        print("\n浏览器已关闭")

if __name__ == '__main__':
    debug_boss()
