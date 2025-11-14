"""
数据存储模块
"""

import os
import json
import pandas as pd
from datetime import datetime
import logging
import config

logger = logging.getLogger(__name__)


class DataStorage:
    """数据存储类"""

    def __init__(self):
        self.data_dir = config.STORAGE_CONFIG['data_dir']
        self._ensure_dir_exists()

    def _ensure_dir_exists(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            logger.info(f"创建数据目录: {self.data_dir}")

    def save_to_csv(self, data, filename=None):
        """保存为CSV文件"""
        try:
            if not data:
                logger.warning("没有数据可保存")
                return False

            filename = filename or config.STORAGE_CONFIG['csv_file']
            filepath = os.path.join(self.data_dir, filename)

            df = pd.DataFrame(data)

            # 重新排列列顺序，让重要信息在前面
            columns_order = [
                'job_name', 'salary', 'company_name', 'location',
                'experience', 'education', 'company_type', 'company_scale',
                'company_status', 'hr_name', 'job_highlights',
                'job_description', 'company_description',
                'detail_url', 'crawl_time'
            ]

            # 只保留存在的列
            existing_columns = [col for col in columns_order if col in df.columns]
            df = df[existing_columns]

            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            logger.info(f"数据已保存到CSV: {filepath}, 共 {len(data)} 条记录")
            return True

        except Exception as e:
            logger.error(f"保存CSV失败: {e}")
            return False

    def save_to_json(self, data, filename=None):
        """保存为JSON文件"""
        try:
            if not data:
                logger.warning("没有数据可保存")
                return False

            filename = filename or config.STORAGE_CONFIG['json_file']
            filepath = os.path.join(self.data_dir, filename)

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            logger.info(f"数据已保存到JSON: {filepath}, 共 {len(data)} 条记录")
            return True

        except Exception as e:
            logger.error(f"保存JSON失败: {e}")
            return False

    def load_from_csv(self, filename=None):
        """从CSV文件加载数据"""
        try:
            filename = filename or config.STORAGE_CONFIG['csv_file']
            filepath = os.path.join(self.data_dir, filename)

            if not os.path.exists(filepath):
                logger.warning(f"文件不存在: {filepath}")
                return []

            df = pd.read_csv(filepath, encoding='utf-8-sig')
            data = df.to_dict('records')
            logger.info(f"从CSV加载数据: {len(data)} 条记录")
            return data

        except Exception as e:
            logger.error(f"加载CSV失败: {e}")
            return []

    def load_from_json(self, filename=None):
        """从JSON文件加载数据"""
        try:
            filename = filename or config.STORAGE_CONFIG['json_file']
            filepath = os.path.join(self.data_dir, filename)

            if not os.path.exists(filepath):
                logger.warning(f"文件不存在: {filepath}")
                return []

            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)

            logger.info(f"从JSON加载数据: {len(data)} 条记录")
            return data

        except Exception as e:
            logger.error(f"加载JSON失败: {e}")
            return []

    def get_statistics(self, data):
        """获取数据统计信息"""
        try:
            if not data:
                return {}

            df = pd.DataFrame(data)

            stats = {
                'total_jobs': len(df),
                'companies_count': df['company_name'].nunique() if 'company_name' in df else 0,
                'locations': df['location'].value_counts().to_dict() if 'location' in df else {},
                'top_companies': df['company_name'].value_counts().head(10).to_dict() if 'company_name' in df else {},
                'experience_required': df['experience'].value_counts().to_dict() if 'experience' in df else {},
                'education_required': df['education'].value_counts().to_dict() if 'education' in df else {},
            }

            return stats

        except Exception as e:
            logger.error(f"获取统计信息失败: {e}")
            return {}

    def print_statistics(self, data):
        """打印数据统计信息"""
        stats = self.get_statistics(data)

        if not stats:
            print("没有统计数据")
            return

        print("\n" + "="*50)
        print("数据统计信息")
        print("="*50)
        print(f"总职位数: {stats['total_jobs']}")
        print(f"公司数量: {stats['companies_count']}")

        print("\n工作地点分布:")
        for location, count in list(stats.get('locations', {}).items())[:5]:
            print(f"  {location}: {count}")

        print("\n热门公司 (Top 5):")
        for company, count in list(stats.get('top_companies', {}).items())[:5]:
            print(f"  {company}: {count} 个职位")

        print("\n经验要求:")
        for exp, count in stats.get('experience_required', {}).items():
            print(f"  {exp}: {count}")

        print("\n学历要求:")
        for edu, count in stats.get('education_required', {}).items():
            print(f"  {edu}: {count}")

        print("="*50 + "\n")


if __name__ == '__main__':
    # 测试代码
    storage = DataStorage()

    # 测试数据
    test_data = [
        {
            'job_name': 'Python开发工程师',
            'salary': '20-30K',
            'company_name': '测试公司',
            'location': '北京-朝阳区',
            'crawl_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    ]

    # 保存测试
    storage.save_to_csv(test_data, 'test.csv')
    storage.save_to_json(test_data, 'test.json')

    # 加载测试
    csv_data = storage.load_from_csv('test.csv')
    json_data = storage.load_from_json('test.json')

    print("CSV数据:", csv_data)
    print("JSON数据:", json_data)
