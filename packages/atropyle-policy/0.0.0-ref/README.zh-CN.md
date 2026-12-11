# Atropyle 策略电路

一个已在 X Layer 上线的 TapeOut 策略电路，以 npm 包 @atropyle/circuits 发布。其策略电路（电路 3，23 个输入）由可复用的子电路构成：KofN5（n 中取 k 阈值，电路 1）与 Ge4（≥ 4 检查，电路 2）。本注册库已实时核实：链上门数为 199——即报告的 196 个 NAND 门加 3 个状态锁存器——且每个网表哈希都与 Atropyle SDK 中固定的哈希一致。

- 版本：0.0.0-ref
- 许可证：Reference listing (license check required)
- 验证等级：L4
