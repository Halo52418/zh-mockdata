<!-- sync:langtoggle -->
[English](README.md) | **简体中文**

<!-- sync:title -->
# zh-mockdata

<!-- sync:tagline -->
> 真实的**中文**测试数据——姓名、手机号、身份证、地址、公司——**校验位正确**、**零依赖**、**可复现**。一行命令生成一份测试夹具。

<!-- sync:demo -->
## 演示

```console
$ zh-mockdata --rows 5 --seed 42 --fields name,gender,phone,id_card,bank_card,uscc

name,gender,phone,id_card,bank_card,uscc
梁芳,女,18732181960,110101195805292232,6217008386379407,91440103NDA846YQA3
张静桂,女,18807816184,210102198206125911,6217000341316475,935001035BB6M8NXMT
张雪,男,15876483503,110105197804204100,6228483953767242,933101157PHH8PJDW5
胡杰强,女,13901226916,610113200306184795,6225888018451462705,93320106GQ5GX3UL95
何磊,女,15888095701,50010319770803245X,6222029117182277,9336010258GUKDY6XR
```

<!-- TODO(维护者)：录制 docs/demo.gif（CLI 录屏）放到首屏之上。 -->

<!-- sync:badges -->
[![CI](https://github.com/Halo52418/zh-mockdata/actions/workflows/ci.yml/badge.svg)](https://github.com/Halo52418/zh-mockdata/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

<!-- sync:why -->
## 为什么做这个

开发或测试数据管道、数据库、后端时，几乎总要用到**真实的中文测试数据**——但大多数生成器只是随机拼数字，一旦你的代码校验身份证或银行卡校验位就会失败。`zh-mockdata` 生成的数据是**真正合法的**：身份证过 GB 11643 校验位、银行卡过 Luhn、统一社会信用代码过 GB 32100 校验。零依赖、可设种子，夹具在 CI 里能精确复现。

<!-- sync:features -->
## 特性

| | |
| --- | --- |
| **不只是格式对，是真合法** | 身份证（GB 11643）、银行卡（Luhn）、统一社会信用代码（GB 32100）都带正确校验位。 |
| **可复现** | `MockData(seed=42)` 在任何机器上生成同样的数据——做测试夹具正合适。 |
| **零依赖** | 纯标准库，`pip install` 秒装，无需下载任何东西。 |
| **13 个字段** | name、gender、phone、id_card、email、address、company、bank_card、uscc、date、datetime、ipv4、plate。 |
| **CSV / JSON / SQL 输出** | 输出到文件或 stdout；可直接生成 `INSERT` 语句。 |
| **库 + 命令行** | 测试里 `from zh_mockdata import MockData`，或直接在 shell 用。 |

<!-- sync:quickstart -->
## 快速开始

```bash
pip install -e .          # 零运行时依赖
```

作为库使用（比如 pytest 夹具里）：

```python
from zh_mockdata import MockData

m = MockData(seed=42)
m.name()          # '梁芳'
m.id_card()       # '110101195805292232'  （校验位正确）
rows = m.records(1000, ["name", "phone", "id_card", "address"])
```

命令行：

```bash
zh-mockdata --rows 1000 --fields name,phone,id_card --format csv -o users.csv
zh-mockdata --rows 100 --format sql --table users
zh-mockdata --list-fields
```

<!-- sync:fields -->
## 支持的字段

| 字段 | 示例 | 是否带校验 |
| --- | --- | --- |
| `name` | 张伟 | — |
| `gender` | 男 / 女 | — |
| `phone` | 13901226916 | 真实号段前缀 |
| `id_card` | 110105197804204100 | ✅ GB 11643 校验位 |
| `bank_card` | 6228483953767242 | ✅ Luhn |
| `uscc` | 91440103NDA846YQA3 | ✅ GB 32100 校验位 |
| `email` / `address` / `company` | … | — |
| `date` / `datetime` / `ipv4` / `plate` | … | — |

<!-- sync:api -->
## API

- `MockData(seed=None)` —— 构造生成器；传入 seed 即可复现。
- `m.<field>()` —— 生成单个值（如 `m.phone()`）。
- `m.record(fields)` —— 给定字段列表返回一个 dict。
- `m.records(n, fields)` —— 返回 n 个这样的 dict。
- `MockData.fields()` —— 支持的字段名列表。
- `zh_mockdata.export.to_csv / to_json / to_sql` —— 序列化记录。

<!-- sync:validity -->
## 关于"合法"（以及它**不是**什么）

校验位是真实的、按国家标准算出来的，所以数据能通过格式**和**校验位检验。但它是**合成的**：数字在合法范围内随机生成，**不对应**任何真实的人、账户或注册公司。请仅用于测试、演示、压测数据——绝不要用于冒充真实身份。

<!-- sync:contributing -->
## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。欢迎新增字段和更大的参考数据池，只要保持零依赖，且任何"合法"声明都有对应的校验测试。

<!-- sync:credits -->
## 致谢

校验算法遵循公开的国家标准（GB 11643-1999、GB 32100-2015）与 ISO 7812（Luhn）。见 [CREDITS.md](CREDITS.md)。

<!-- sync:license -->
## 许可证

[Apache-2.0](LICENSE)。
