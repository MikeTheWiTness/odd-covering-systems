# 奇数覆盖系统

[English overview](README.md)

能否用有限条同余式覆盖所有整数，同时要求模数为大于 1、互不相同的奇数？这是 Erdős–Selfridge 奇数覆盖问题。本仓库记录了模数最小公倍数 $N$ 恰有九个不同质因子时的部分结果。完整猜想仍开放。[Erdős 第 7 题](https://www.erdosproblems.com/7)

## 目前结果

| 结果 | 适用范围 | 证明 |
| --- | --- | --- |
| Shearer 引理给出的质因子限制 | 若 $N$ 恰有九个不同质因子 $p_1<\cdots<p_9$，则前三个必须是 $3,5,7$，第四个只能是 $11,13,17$。质因子的指数任意。 | [证明](proofs/odd-covering-shearer-proof.md) |
| 加权余数法排除一族周期 | 设 $7\le q_1<\cdots<q_7$ 都是质数。所有模数均整除 $45q_1q_2q_3q_4^{e_4}q_5^{e_5}q_6^{e_6}q_7^{e_7}$ 且 $e_4,\ldots,e_7\ge1$ 时，覆盖不可能。 | [证明](proofs/odd-covering-weighted-proof.md) |
| 较早的重叠估计 | 在上一行的周期里取 $e_4=e_5=e_6=1$，较简单的估计即可排除 $q_7\ge41$。此范围已被加权余数结果覆盖。 | [证明](proofs/odd-covering-nine-primes.md) |

加权余数法对剩余测试分布给出的覆盖上界为 $9715398019/9716112000<1$。Shearer 引理的证明用两组有理数证书，验证四次多项式在 $[0,1]$ 上严格为正。

## 尚待解决

质数替换把九质因子情形归约到固定集合 $\{3,5,7,11,13,17,19,23,29\}$，各质因子的指数仍可任意取值。现有证明只排除了其中一部分指数情形。若能排除这个固定集合的全部指数选择，结合 Schroeder 已证明的结果，任何假想奇数覆盖的最小公倍数就至少要有十个不同质因子。[Schroeder 论文及形式化](https://michaelschroeder.ai/research/NinePrimeSupport/companion)

## 复核

在仓库根目录运行以下命令。脚本使用 Python 3.10 或更新版本，只依赖标准库。

```sh
python3 checks/check-odd-covering.py
python3 checks/check-odd-covering-weighted.py
python3 checks/check-odd-covering-shearer.py
```

脚本以精确算术核验有限证书，数学归约见各证明稿。欢迎独立复核。

## 参考文献

- Dai、Li、Li 和 Yi 给出了必要条件 $45\mid N$。[预印本](https://arxiv.org/abs/2611.15110)
- Schroeder 证明 $N$ 至少有九个不同质因子，并给出了至多八个质因子时的未覆盖密度下界。[论文](https://doi.org/10.5281/zenodo.22759614)
- Scott 和 Sokal 给出了 Shearer 引理的独立集多项式表述。[论文](https://arxiv.org/abs/cond-mat/0309352)

MikeTheWiTness 发起这项探索并发布研究笔记。OpenAI Codex 推导了上述结果并撰写证明稿与核验脚本。
