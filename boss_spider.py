"""
Boss直聘招聘信息爬虫
"""

import time
import json
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import config


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/spider.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class BossSpider:
    """Boss直聘爬虫类"""

    def __init__(self):
        self.driver = None
        self.jobs_data = []

    def init_browser(self):
        """初始化浏览器"""
        try:
            chrome_options = Options()

            if config.BROWSER_CONFIG['headless']:
                chrome_options.add_argument('--headless')

            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument(f'--window-size={config.BROWSER_CONFIG["window_size"][0]},{config.BROWSER_CONFIG["window_size"][1]}')
            chrome_options.add_argument('--disable-blink-features=AutomationControlled')
            chrome_options.add_experimental_option('excludeSwitches', ['enable-automation'])
            chrome_options.add_experimental_option('useAutomationExtension', False)

            # 添加User-Agent
            chrome_options.add_argument('user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)

            # 修改webdriver属性
            self.driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
                'source': 'Object.defineProperty(navigator, "webdriver", {get: () => undefined})'
            })

            logger.info("浏览器初始化成功")
            return True

        except Exception as e:
            logger.error(f"浏览器初始化失败: {e}")
            return False

    def search_jobs(self, keyword, city_code, page=1):
        """搜索职位"""
        try:
            # 构建搜索URL
            search_url = f"{config.BOSS_URLS['search_url']}?query={keyword}&city={city_code}&page={page}"

            logger.info(f"正在访问: {search_url}")
            self.driver.get(search_url)

            # 等待页面加载
            time.sleep(config.REQUEST_CONFIG['delay'])

            # 等待职位列表加载
            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "job-card-wrapper"))
                )
            except:
                logger.warning("等待职位列表超时，尝试继续解析")

            return True

        except Exception as e:
            logger.error(f"搜索职位失败: {e}")
            return False

    def parse_job_list(self):
        """解析职位列表"""
        jobs = []

        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            job_cards = soup.find_all('li', class_='job-card-wrapper')

            logger.info(f"找到 {len(job_cards)} 个职位")

            for card in job_cards:
                try:
                    job_info = self.parse_job_card(card)
                    if job_info:
                        jobs.append(job_info)
                except Exception as e:
                    logger.error(f"解析职位卡片失败: {e}")
                    continue

            return jobs

        except Exception as e:
            logger.error(f"解析职位列表失败: {e}")
            return []

    def parse_job_card(self, card):
        """解析单个职位卡片"""
        try:
            job_info = {}

            # 职位名称
            job_name = card.find('span', class_='job-name')
            job_info['job_name'] = job_name.text.strip() if job_name else ''

            # 薪资
            salary = card.find('span', class_='salary')
            job_info['salary'] = salary.text.strip() if salary else ''

            # 职位标签（经验、学历等）
            tag_list = card.find('ul', class_='tag-list')
            if tag_list:
                tags = tag_list.find_all('li')
                job_info['experience'] = tags[0].text.strip() if len(tags) > 0 else ''
                job_info['education'] = tags[1].text.strip() if len(tags) > 1 else ''
            else:
                job_info['experience'] = ''
                job_info['education'] = ''

            # 公司名称
            company_name = card.find('h3', class_='company-name')
            job_info['company_name'] = company_name.text.strip() if company_name else ''

            # 公司标签（行业、规模等）
            company_tag_list = card.find('ul', class_='company-tag-list')
            if company_tag_list:
                company_tags = company_tag_list.find_all('li')
                job_info['company_type'] = company_tags[0].text.strip() if len(company_tags) > 0 else ''
                job_info['company_scale'] = company_tags[1].text.strip() if len(company_tags) > 1 else ''
                job_info['company_status'] = company_tags[2].text.strip() if len(company_tags) > 2 else ''
            else:
                job_info['company_type'] = ''
                job_info['company_scale'] = ''
                job_info['company_status'] = ''

            # 工作地点
            job_area = card.find('span', class_='job-area')
            job_info['location'] = job_area.text.strip() if job_area else ''

            # 职位详情链接
            job_link = card.find('a', class_='job-card-left')
            if job_link and job_link.get('href'):
                job_info['detail_url'] = config.BOSS_URLS['base_url'] + job_link.get('href')
            else:
                job_info['detail_url'] = ''

            # HR信息
            info_public = card.find('div', class_='info-public')
            if info_public:
                job_info['hr_name'] = info_public.text.strip()
            else:
                job_info['hr_name'] = ''

            # 添加爬取时间
            job_info['crawl_time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            return job_info

        except Exception as e:
            logger.error(f"解析职位卡片详细信息失败: {e}")
            return None

    def get_job_detail(self, job_url):
        """获取职位详情"""
        try:
            self.driver.get(job_url)
            time.sleep(config.REQUEST_CONFIG['delay'])

            soup = BeautifulSoup(self.driver.page_source, 'html.parser')

            detail_info = {}

            # 职位描述
            job_sec = soup.find('div', class_='job-sec')
            if job_sec:
                job_detail = job_sec.find('div', class_='job-detail')
                detail_info['job_description'] = job_detail.text.strip() if job_detail else ''
            else:
                detail_info['job_description'] = ''

            # 职位亮点
            job_tags = soup.find('div', class_='job-tags')
            if job_tags:
                tags = job_tags.find_all('span')
                detail_info['job_highlights'] = [tag.text.strip() for tag in tags]
            else:
                detail_info['job_highlights'] = []

            # 公司详情
            company_info = soup.find('div', class_='company-info')
            if company_info:
                detail_info['company_description'] = company_info.text.strip()
            else:
                detail_info['company_description'] = ''

            return detail_info

        except Exception as e:
            logger.error(f"获取职位详情失败: {e}")
            return {}

    def crawl(self, keyword=None, city_code=None, pages=None, get_detail=True):
        """开始爬取"""
        keyword = keyword or config.SEARCH_CONFIG['keyword']
        city_code = city_code or config.SEARCH_CONFIG['city']
        pages = pages or config.SEARCH_CONFIG['page_limit']

        logger.info(f"开始爬取 - 关键词: {keyword}, 城市: {city_code}, 页数: {pages}")

        if not self.init_browser():
            return []

        try:
            for page in range(1, pages + 1):
                logger.info(f"正在爬取第 {page} 页")

                if not self.search_jobs(keyword, city_code, page):
                    logger.warning(f"第 {page} 页搜索失败，跳过")
                    continue

                jobs = self.parse_job_list()

                # 如果需要获取详情
                if get_detail:
                    for job in jobs:
                        if job.get('detail_url'):
                            logger.info(f"获取职位详情: {job['job_name']}")
                            detail = self.get_job_detail(job['detail_url'])
                            job.update(detail)
                            time.sleep(config.REQUEST_CONFIG['delay'])

                self.jobs_data.extend(jobs)
                logger.info(f"第 {page} 页爬取完成，获取 {len(jobs)} 个职位")

                # 页面间延迟
                time.sleep(config.REQUEST_CONFIG['delay'])

            logger.info(f"爬取完成，共获取 {len(self.jobs_data)} 个职位")
            return self.jobs_data

        except Exception as e:
            logger.error(f"爬取过程出错: {e}")
            return self.jobs_data

        finally:
            if self.driver:
                self.driver.quit()
                logger.info("浏览器已关闭")

    def save_data(self, format='all'):
        """保存数据"""
        if not self.jobs_data:
            logger.warning("没有数据需要保存")
            return

        from data_storage import DataStorage
        storage = DataStorage()

        if format == 'csv' or format == 'all':
            storage.save_to_csv(self.jobs_data)

        if format == 'json' or format == 'all':
            storage.save_to_json(self.jobs_data)


if __name__ == '__main__':
    spider = BossSpider()

    # 自定义搜索参数
    spider.crawl(
        keyword='Python开发',
        city_code='101010100',  # 北京
        pages=3,
        get_detail=True  # 是否获取职位详情
    )

    # 保存数据
    spider.save_data(format='all')
