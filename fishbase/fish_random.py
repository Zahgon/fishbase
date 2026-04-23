# coding=utf-8
"""

``fish_random`` 包含的是一些生成随机值的函数。

"""

# 2019.1.6 edit by David Yi, #187 #188 修改 IdCard 和 CardBin 两个类，对这里有修改
# 2019.1.13 edit by David Yi, #202 优化 class CardBin(), class IdCard()
# 2019.1.18 edit by Hu Jun, #204 优化函数名称, #200 remove fish_common.get_random_str to gen_random_str

# 2018.12.26 v1.1.5 created
import string
import random
from fishbase.fish_date import RandomTime, FishDateTimeFormat
from fishbase.fish_data import CardBin, IdCard


# v1.1.6 edit by Hu Jun #200 合并 fish_common.get_random_str 为 gen_random_str
# v1.1.5 edit by Hu Jun #163
def gen_random_str(min_length, max_length, prefix=None, suffix=None,
                   has_letter=True, has_digit=False, has_punctuation=False):
    """
    指定一个前后缀、字符串长度以及字符串包含字符类型，返回随机生成带有前后缀及指定长度的字符串

    :param:
        * min_length: (int) 字符串最小长度
        * max_length: (int) 字符串最小长度
        * prefix: (string) 字符串前缀
        * suffix: (string) 字符串后缀
        * has_letter: (bool) 字符串时候包含字母，默认为 True
        * has_digit: (bool) 字符串是否包含数字，默认为 False
        * has_punctuation: (bool) 字符串是否包含标点符号，默认为 False

    :return:
        * random_str: (string) 指定规则的随机字符串

    举例如下::

        print('--- gen_random_str demo ---')
        print(gen_random_str(5, 7))
        print(gen_random_str(5, 7, prefix='FISHBASE_'))
        print(gen_random_str(5, 7, prefix='FISHBASE_', suffix='.py'))
        print(gen_random_str(5, 7, has_digit=True, has_punctuation=True))
        print(gen_random_str(5, 7, prefix='FISHBASE_', has_digit=True, has_punctuation=True))
        print('---')

    执行结果::

        --- gen_string_by_range demo ---
        q4uo6E8

        FISHBASE_8uCBEUH

        FISHBASE_D4wRX2.py

        FISHBASE_65nqlNs

        FISHBASE_3"uFm$s
        ---
    """
    pass


# v1.1.6 add by Hu Jun #204
# v1.1.5 add by Jia Chunying #171
# v1.3 edit by David Yi, #273
def gen_random_name(family_name=None, gender=None, length=None):
    """
    指定姓氏、性别、长度，返回随机人名，也可不指定生成随机人名

    :param:
        * family_name: (string) 姓
        * gender: (string) 性别 "01" 男性， "00" 女性, 默认 None: 随机
        * length: (int) 大于等于 2 小于等于 10 的整数, 默认 None: 随机 2 或者 3

    :return:
        * full_name: (string) 随机人名

    举例如下::

        print('--- gen_random_name demo ---')
        print(gen_random_name())
        print(gen_random_name("赵","01", 3))
        print('---')

    执行结果::

        --- gen_random_name demo ---
        师艺
        赵群腾
        ---

    """
    pass


# v1.1.6 add by Hu Jun #204
# v1.1.5 add by Jia Chunying #166
def gen_random_mobile():
    """
    随机生成一个手机号

    :return:
        * str: (string) 手机号

    举例如下::

        print('--- gen_random_mobile demo ---')
        print(gen_random_mobile())
        print(gen_random_mobile())
        print('---')

    执行结果::

        --- gen_random_mobile demo ---
        16706146773
        14402633925
        ---

    """
    pass


# v1.1.6 edit by Hu Jun #204
# v1.1.6 edit by Hu Jun #190
# v1.1.5 edit by Hu Jun #162
def gen_random_float(minimum, maximum, decimals=2):
    """
    指定一个浮点数范围，随机生成并返回区间内的一个浮点数，区间为闭区间
    受限于 random.random 精度限制，支持最大 15 位精度

    :param:
        * minimum: (float) 浮点数最小取值
        * maximum: (float) 浮点数最大取值
        * decimals: (int) 小数位数，默认为 2 位

    :return:
        * random_float: (float) 随机浮点数

    举例如下::

        print('--- gen_random_float demo ---')
        print(gen_random_float(1.0, 9.0))
        print(gen_random_float(1.0, 9.0, decimals=10))
        print(gen_random_float(1.0, 9.0, decimals=20))
        print('---')

    执行结果::

        --- gen_random_float demo ---
        6.08
        6.8187342239
        2.137902497554043
        ---

    """
    pass


# v1.1.6 edit by Hu Jun #204
# v1.1.5 edit by Hu Jun #173
# v1.1.12 edit by Hu Jun #232
# v1.3 edit by David Yi, #273
def get_random_areanote(zone):
    """
    省份行政区划代码，返回下辖的随机地区名称

    :param:
        * zone: (string) 省份行政区划代码 比如 '310000'

    :returns:
        * random_areanote: (string) 省份下辖随机地区名称

    举例如下::

        print('--- fish_data get_random_areanote demo ---')
        print(get_random_areanote(310000))
        print('---')

    输出结果::

        --- fish_data get_random_areanote demo ---
        徐汇区
        ---

    """
    pass


# v1.1.6 edit by Hu Jun #204
# v1.1.5 edit by Hu Jun #170
# v1.3 edit by David Yi, #273
def gen_random_address(zone):
    """
    通过省份行政区划代码，返回该省份的随机地址

    :param:
        * zone: (string) 省份行政区划代码 比如 '310000'

    :returns:
        * random_addr: (string) 省份下辖随机地区名称

    举例如下::

        print('--- gen_address demo ---')
        print(gen_random_address('310000'))
        print('---')

    输出结果::

        --- gen_address demo ---
        上海市卢湾区陵县支街918号
        ---

    """
    pass


# v1.1.5 edit by Hu Jun #172
# v1.1.11 edit by Hu Jun #229
# v1.3 edit by David Yi, #273
# v1.4 edit by David Yi, #293
def gen_random_bankcard(bank_name=None, card_type=None):
    """
    通过指定的银行名称，随机生成该银行的卡号

    :param:
        * bank_name: (string) 银行名称 eg. 中国银行
        * card_type：(string) 卡种类，可选 CC(信用卡)、DC(借记卡)

    :returns:
        * bankcard_number: (string) 随机生成的银行卡卡号

    举例如下::

        print('--- gen_random_bankcard demo ---')
        print(gen_random_bankcard())
        print(gen_random_bankcard('中国银行', 'CC'))
        print(gen_random_bankcard('中国银行', 'DC'))
        print('---')

    输出结果::

        --- gen_random_bankcard demo ---
        6282689914390956
        6259073791134721
        6212836989522229131
        ---

    """
    pass


# v1.1.5 edit by Hu Jun #165
# v1.1.12 edit by Hu Jun #232
# v1.3 edit by David Yi, #273
# v1.4 edit by David Yi, #293
def gen_random_idcard(zone=None, gender=None, age=None, birth_year=None, result_type='SINGLE_STR'):
    """
    根据指定的省份编号、性别或年龄，随机生成一个身份证号

    :param:
        * zone: (string) 省份编号 eg. 310000, 默认 None: 随机
        * gender：(string) 性别 "01" 男性， "00" 女性, 默认 None: 随机
        * age：(int) 年龄 默认 None：随机最大年龄100岁
        * result_type: (string) 返回结果数量类型，默认值 'SINGLE_STR'，表示随机返回一个身份证号，可选 'LIST'，返回一个随机身份证列表，包含 20 个随机身份证号

    :returns:
        * idcard_list: (list) 随机生成的身份证号组成的列表

    举例如下::

        print('--- gen_random_idcard demo ---')
        print(gen_random_idcard('310000'))
        print(gen_random_idcard('310000', age=100))
        print(gen_random_idcard('310000', age=100, birth_year=1990))
        print(gen_random_idcard('310000', age=30, gender='00'))
        print(gen_random_idcard(age=30, gender='01', result_type='LIST'))
        print('---')

    输出结果::

        --- gen_random_idcard demo ---
        ['310108194005039404']
        ['310225192009222639']
        ['310114199505252156']
        ['310102199001126142']
        ['412822199003256855', '411330199011239176', '410102199011165210', '410328199012105337', ...
        ---

    """
    pass


# v1.1.6 edit by Hu Jun #204
# v1.1.5 edit by Hu Jun #171
def gen_random_company_name():
    """
    随机生成一个公司名称

    :returns:
        * company_name: (string) 银行名称

    举例如下::

        print('--- gen_random_company_name demo ---')
        print(gen_random_company_name())
        print('---')

    输出结果::

        --- gen_random_company_name demo ---
        上海大升旅游质询有限责任公司
        ---

    """
    pass
