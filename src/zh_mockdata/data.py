"""Built-in reference data. Small, hand-curated, and dependency-free.

These pools are deliberately modest — enough for realistic, varied output without
shipping a giant corpus. Region codes are real administrative-division codes so
generated ID cards carry a plausible, valid prefix.
"""

from __future__ import annotations

# Common surnames (百家姓 sample).
SURNAMES = [
    "王", "李", "张", "刘", "陈", "杨", "赵", "黄", "周", "吴",
    "徐", "孙", "胡", "朱", "高", "林", "何", "郭", "马", "罗",
    "梁", "宋", "郑", "谢", "韩", "唐", "冯", "于", "董", "萧",
]

# A pool of given-name characters.
GIVEN_CHARS = [
    "伟", "芳", "娜", "秀", "英", "敏", "静", "丽", "强", "磊",
    "军", "洋", "勇", "艳", "杰", "娟", "涛", "明", "超", "霞",
    "平", "刚", "桂", "文", "辉", "力", "建", "华", "鑫", "波",
    "斌", "宇", "浩", "晨", "雪", "梦", "婷", "佳", "欣", "悦",
]

# Real administrative-division codes: (code6, province, city, district).
REGIONS = [
    ("110101", "北京市", "北京市", "东城区"),
    ("110105", "北京市", "北京市", "朝阳区"),
    ("120101", "天津市", "天津市", "和平区"),
    ("310101", "上海市", "上海市", "黄浦区"),
    ("310115", "上海市", "上海市", "浦东新区"),
    ("440103", "广东省", "广州市", "荔湾区"),
    ("440305", "广东省", "深圳市", "南山区"),
    ("330106", "浙江省", "杭州市", "西湖区"),
    ("320106", "江苏省", "南京市", "鼓楼区"),
    ("510107", "四川省", "成都市", "武侯区"),
    ("420106", "湖北省", "武汉市", "武昌区"),
    ("500103", "重庆市", "重庆市", "渝中区"),
    ("610113", "陕西省", "西安市", "雁塔区"),
    ("370102", "山东省", "济南市", "历下区"),
    ("350102", "福建省", "福州市", "鼓楼区"),
    ("430102", "湖南省", "长沙市", "芙蓉区"),
    ("340102", "安徽省", "合肥市", "瑶海区"),
    ("360102", "江西省", "南昌市", "东湖区"),
    ("230102", "黑龙江省", "哈尔滨市", "道里区"),
    ("210102", "辽宁省", "沈阳市", "和平区"),
]

EMAIL_DOMAINS = [
    "qq.com", "163.com", "126.com", "gmail.com", "outlook.com",
    "foxmail.com", "sina.com", "hotmail.com",
]

# Mobile prefixes that are actually allocated to carriers in mainland China.
MOBILE_PREFIXES = [
    "134", "135", "136", "137", "138", "139", "150", "151", "152", "157",
    "158", "159", "182", "183", "184", "187", "188", "130", "131", "132",
    "155", "156", "185", "186", "176", "133", "153", "180", "181", "189",
    "177", "199", "166", "198",
]

STREET_NAMES = [
    "中山", "人民", "解放", "建设", "和平", "新华", "长江", "黄河",
    "文化", "幸福", "光明", "朝阳", "迎宾", "学府", "科技", "创业",
]
STREET_SUFFIX = ["路", "街", "大道", "巷"]

# Company name pieces: <region><字号><行业><组织形式>.
COMPANY_FONT = [
    "宏图", "鼎盛", "华夏", "天成", "广联", "金穗", "卓越", "汇通",
    "锐捷", "聚力", "云图", "星辰", "博远", "睿智", "恒信", "嘉禾",
]
COMPANY_INDUSTRY = [
    "科技", "信息技术", "网络科技", "数据", "电子商务", "贸易",
    "智能", "软件", "咨询", "文化传媒",
]
COMPANY_SUFFIX = ["有限公司", "股份有限公司", "有限责任公司"]

# Bank BIN prefixes (issuer ranges); the full number is made Luhn-valid.
BANK_BINS = ["622202", "621700", "622848", "621661", "622588", "622260", "621286"]

# Vehicle plate province abbreviations + the city letter that follows.
PLATE_PROVINCES = ["京", "沪", "粤", "浙", "苏", "川", "鄂", "陕", "鲁", "闽", "湘", "皖"]
PLATE_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"  # excludes I and O
