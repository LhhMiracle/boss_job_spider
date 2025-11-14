"""
拉勾网招聘信息爬虫
使用requests直接请求API，比Selenium更快更稳定
"""

import time
import json
import logging
import requests
from datetime import datetime
from urllib.parse import urlencode
import lagou_config as config


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/lagou_spider.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class LagouSpider:
    """拉勾网爬虫类"""

    def __init__(self):
        self.session = requests.Session()
        self.jobs_data = []
        self.session.headers.update(config.HEADERS)

    def search_jobs(self, keyword, city, page_no=1, page_size=15):
        """搜索职位"""
        try:
            # 首先访问搜索页面获取cookie
            search_page_url = f"https://www.lagou.com/jobs/list_{keyword}"
            params = {'city': city}

            logger.info(f"访问搜索页面: {search_page_url}")
            response = self.session.get(search_page_url, params=params, timeout=config.REQUEST_CONFIG['timeout'])

            # 等待一下
            time.sleep(2)

            # 准备POST数据
            form_data = {
                'first': 'false' if page_no > 1 else 'true',
                'pn': page_no,
                'kd': keyword,
                'city': city,
            }

            # 请求职位列表API
            logger.info(f"正在搜索: {keyword} - {city} - 第{page_no}页")

            response = self.session.post(
                config.LAGOU_URLS['search_url'],
                data=form_data,
                timeout=config.REQUEST_CONFIG['timeout']
            )

            if response.status_code == 200:
                data = response.json()

                if data.get('success'):
                    result = data.get('content', {}).get('positionResult', {})
                    jobs = result.get('result', [])
                    total_count = result.get('totalCount', 0)

                    logger.info(f"搜索成功，总共 {total_count} 个职位，本页 {len(jobs)} 个")
                    return jobs, total_count
                else:
                    msg = data.get('msg', '未知错误')
                    logger.warning(f"搜索失败: {msg}")
                    return [], 0
            else:
                logger.error(f"请求失败，状态码: {response.status_code}")
                return [], 0

        except Exception as e:
            logger.error(f"搜索职位失败: {e}")
            return [], 0

    def parse_job(self, job_data):
        """解析职位数据"""
        try:
            job_info = {
                'job_name': job_data.get('positionName', ''),
                'salary': job_data.get('salary', ''),
                'company_name': job_data.get('companyFullName', ''),
                'company_short_name': job_data.get('companyShortName', ''),
                'location': f"{job_data.get('city', '')}-{job_data.get('district', '')}",
                'work_year': job_data.get('workYear', ''),
                'education': job_data.get('education', ''),
                'job_nature': job_data.get('jobNature', ''),  # 全职/兼职
                'finance_stage': job_data.get('financeStage', ''),  # 融资阶段
                'company_size': job_data.get('companySize', ''),
                'industry_field': job_data.get('industryField', ''),
                'position_advantage': job_data.get('positionAdvantage', ''),  # 职位诱惑
                'skill_labels': ','.join(job_data.get('skillLables', [])),  # 技能标签
                'position_labels': ','.join(job_data.get('positionLables', [])),  # 职位标签
                'company_label_list': ','.join(job_data.get('companyLabelList', [])),  # 公司标签
                'create_time': job_data.get('createTime', ''),
                'format_create_time': job_data.get('formatCreateTime', ''),
                'position_id': job_data.get('positionId', ''),
                'detail_url': f"https://www.lagou.com/jobs/{job_data.get('positionId', '')}.html",
                'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            }

            return job_info

        except Exception as e:
            logger.error(f"解析职位数据失败: {e}")
            return None

    def crawl(self, keyword=None, city=None, pages=None):
        """开始爬取"""
        keyword = keyword or config.SEARCH_CONFIG['keyword']
        city = city or config.SEARCH_CONFIG['city']
        pages = pages or config.SEARCH_CONFIG['page_limit']

        logger.info(f"="*60)
        logger.info(f"开始爬取 - 关键词: {keyword}, 城市: {city}, 页数: {pages}")
        logger.info(f"="*60)

        try:
            for page in range(1, pages + 1):
                logger.info(f"正在爬取第 {page} 页")

                jobs_raw, total_count = self.search_jobs(keyword, city, page)

                if not jobs_raw:
                    logger.warning(f"第 {page} 页未获取到数据，可能需要验证或已到最后一页")
                    break

                # 解析职位数据
                for job_raw in jobs_raw:
                    job_info = self.parse_job(job_raw)
                    if job_info:
                        self.jobs_data.append(job_info)

                logger.info(f"第 {page} 页爬取完成，获取 {len(jobs_raw)} 个职位")

                # 页面间延迟
                if page < pages:
                    delay = config.REQUEST_CONFIG['delay']
                    logger.info(f"等待 {delay} 秒后继续...")
                    time.sleep(delay)

            logger.info(f"="*60)
            logger.info(f"爬取完成！共获取 {len(self.jobs_data)} 个职位")
            logger.info(f"="*60)
            return self.jobs_data

        except Exception as e:
            logger.error(f"爬取过程出错: {e}")
            return self.jobs_data

    def save_data(self, format='all'):
        """保存数据"""
        if not self.jobs_data:
            logger.warning("没有数据需要保存")
            return

        from data_storage import DataStorage
        storage = DataStorage()

        # 使用拉勾网专用的文件名
        if format == 'csv' or format == 'all':
            storage.save_to_csv(self.jobs_data, config.STORAGE_CONFIG['csv_file'])

        if format == 'json' or format == 'all':
            storage.save_to_json(self.jobs_data, config.STORAGE_CONFIG['json_file'])


if __name__ == '__main__':
    spider = LagouSpider()

    # 自定义搜索参数
    spider.crawl(
        keyword='Python',
        city='北京',
        pages=3
    )

    # 保存数据
    spider.save_data(format='all')
