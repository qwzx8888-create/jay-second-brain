---
title: 從梯度下降到 minGPT：讀原始碼學 Transformer
type: method
aliases: []
categories: [ai-tech, ai-tools, method]
sources:
  - title: minGPT README
    url: https://raw.githubusercontent.com/karpathy/minGPT/master/README.md
    accessed: 2026-12-16
    type: other
    independent: true
  - title: karpathy/minGPT
    url: https://github.com/karpathy/minGPT
    accessed: 2026-12-16
    type: other
    independent: false
  - title: karpathy/micrograd
    url: https://github.com/karpathy/micrograd
    accessed: 2026-12-16
    type: other
    independent: false
  - title: Neural Networks Zero to Hero
    url: https://karpathy.ai/zero-to-hero.html
    accessed: 2026-12-16
    type: other
    independent: false
  - title: karpathy/nanoGPT
    url: https://github.com/karpathy/nanoGPT
    accessed: 2026-12-16
    type: other
    independent: false
  - title: Stanford CS230 Section 2 Gradient Descent and Backpropagation
    url: https://cs230.stanford.edu/section/2/
    accessed: 2026-12-17
    type: other
    independent: true
  - title: CS231n Backpropagation notes
    url: https://cs231n.github.io/optimization-2/
    accessed: 2026-12-17
    type: other
    independent: false
  - title: karpathy/nanochat
    url: https://github.com/karpathy/nanochat
    accessed: 2026-12-17
    type: other
    independent: false
  - title: "Llama 2: Open Foundation and Fine-Tuned Chat Models (Touvron et al., 2023，§2.2 架構配方：RMSNorm／SwiGLU／RoPE，大型號另用 GQA)"
    url: https://arxiv.org/abs/2307.09288
    accessed: 2026-12-29
    type: article
    independent: false
reviewed:
  by: 阿文開原文查核（2026-12-17）；待使用者人工簽核，未簽核
  at: 2026-12-17
status: draft
stale_after: 2027-01-17
lang: zh-TW
created: 2026-12-16
quality:
  level: L1
  fact_level: FU
  publishable: false
updated: 2026-12-29
---

# 從梯度下降到 minGPT：讀原始碼學 Transformer

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

這頁教一條路：先懂梯度如何算，再讀懂最小 GPT 如何被訓練。minGPT 是教學標本，不是生產實作；骨架不變、配方已變。讀 repo 方法見 [[guides/ai-github-handbook]]，工具脈絡見 [[notes/ai-tools/mcp-skill-tools-summary]]。

## 第一段：梯度下降與反傳遞

訓練把「模型多錯」壓成一個純量 loss；梯度 ∇θL 指向 loss 上升最快的方向，更新式 θ ← θ − η·∇θL，η 是學習率。精確表述要加條件：梯度只是方向與敏感度，步長由學習率與 optimizer 決定，Adam 還會逐參數重縮放；mini-batch 梯度是噪聲估計，**不保證每一步 loss 都下降**；非凸問題只保證在條件下往下坡走，不保證全域最佳。

反傳遞不是另一套數學，而是有系統地套用連鎖律：前向算 loss 並快取中間值，反向由 dL/dL=1 出發，依反拓撲順序把上游梯度乘上本地導數；同一變數被多處使用時，各路徑貢獻**相加**。它就是反向模式自動微分：對單一純量目標，反向模式一次遍歷算出大量參數梯度，成本與前向同階、取決於計算圖運算量，而非逐參數各跑一趟。代價是快取 activation 吃記憶體，這是訓練比推論耗資源的主因之一。

誤解先拆：loss 下降不等於學會（可能過擬合，要看驗證集）；梯度消失／爆炸多半是架構與初始化的數學後果，靠殘差、normalization、初始化尺度處理。落點實驗：跑 micrograd（作者以約 100 行描述的標量 autograd 教學實作，行數隨版本與計法而異），親手看 grad 如何相加。PyTorch autograd 是同一件事的放大版，訓練迴圈清零→前向→loss→backward→step 逐步對應本段，讀懂對應，trainer 就不是黑箱。

## 第二段：minGPT 閱讀路徑

minGPT 是 Karpathy 的 PyTorch GPT 教學重實作，作者以約 300 行描述其核心模型程式（行數綁定版本與計法，不作精確宣稱），三檔分工：`model.py`、`bpe.py`（文字與整數互轉）、`trainer.py`，MIT 授權。順序 model→trainer→bpe：先看形狀如何流動（embedding→blocks→attention／MLP→norm→head，causal mask 與 next-token cross-entropy），再看 loss 與 optimizer 如何接。每段用小實驗驗證：跑 chargpt 看 loss 下降、改 block_size、印 attention 形狀、把學習率調到發散。fork 的意義在改參數，不是收藏連結。

## 現況對照（2026-12-17 查證，一個月內回訪）

minGPT 自 2023-01 起 semi-archived，作者明言新發展看重寫版 nanoGPT；nanoGPT 的 README 已於 2025-11 更新標示 **deprecated，後繼為 nanochat**。今天要訓練或讀新碼，入口已換，但 minGPT「最小可讀」的教學價值不變。

現代架構與 minGPT 的差距（配方以 Llama 2 技術報告 §2.2 為一手錨點登記於 sources S9，跨家族普遍性未逐一核，屬 F3／FU，細節在附錄，不在主文作標準配置宣稱；主文只保留「骨架可讀、配方已變、入口換代」的限定結論）。

## 算例：一步梯度下降親手算（原創轉換）

用最小的線性模型把更新式算出數字。設資料一點 x=2、目標 y=6，模型 ŷ=w·x（先不加 bias），loss L=(ŷ−y)²。初始 w=1 時 ŷ=2、L=16；dL/dw=2(ŷ−y)·x=2×(−4)×2=−16。學習率 η=0.05 時 w←1−0.05×(−16)=1.8，ŷ=3.6、L=5.76，loss 下降；再一步 dL/dw=2×(−2.4)×2=−9.6，w←2.28、L≈2.07，往最佳 w=3 靠近。若 η=0.3 則 w←1−0.3×(−16)=5.8、ŷ=11.6、L=31.36，反而比起點更差——這就是「梯度只給方向與敏感度，步長由學習率決定、不保證每步下降」的數字版。Stanford CS230 的課程段落以同樣方式由前向傳播與連鎖律推導線性迴歸的梯度 [Stanford CS230][gr1]；CS231n 反傳遞筆記則以計算圖與本地梯度乘上游梯度說明一般情形 [CS231n 筆記][gr2]。兩者與 [micrograd][gr3] 的標量 autograd 是同一件事的不同尺度。

對應的程式片段（本頁原創示範，非抄錄 repo 原始碼）如下，左邊手算、右邊讓 autograd 算，兩者應一致：

```python
# 手算版
x, y, w, eta = 2.0, 6.0, 1.0, 0.05
for step in range(3):
    pred = w * x
    loss = (pred - y) ** 2
    grad = 2 * (pred - y) * x
    print(step, round(w, 4), round(loss, 4), round(grad, 4))
    w -= eta * grad

# PyTorch autograd 版（同一計算圖）
import torch
w_t = torch.tensor(1.0, requires_grad=True)
for step in range(3):
    loss_t = (w_t * 2.0 - 6.0) ** 2
    loss_t.backward()
    with torch.no_grad():
        w_t -= 0.05 * w_t.grad
    w_t.grad.zero_()   # 清零：梯度預設累加，不清零會把上一步也算進來
```

讀 [minGPT repo][gr4] 時把這支片段對照 trainer 的迴圈：清零→前向→loss→backward→step 逐步對應；model 的形狀流動對照 [Zero to Hero 課程][gr5] 由反傳遞建到 GPT 的順序。現況入口則已換代：minGPT 半封存、[nanoGPT][gr6] 標示 deprecated 並指向後繼 [nanochat][gr7]，教學閱讀用 minGPT、要訓練新模型看後繼 repo，兩者不要混為一談。相關工具脈絡見 [[notes/ai-tools/mcp-skill-tools-summary]]，讀 repo 方法見 [[guides/ai-github-handbook]]。

## 附錄：查證紀錄、矛盾辯論與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| 梯度更新式、反傳遞為連鎖律／反向模式自動微分 | S6 CS230、S7 CS231n（同校，S7 independent: false） | F3（同一機構，嚴門降級） |
| micrograd 約 100 行、minGPT 約 300 行（作者描述） | S3、S2（與 S1 同作者，independent: false） | F3（同一作者，嚴門降級；不作精確宣稱） |
| minGPT 三檔分工、MIT 授權、2023-01 起 semi-archived | S1、S2 | F3（同一作者，嚴門降級） |
| nanoGPT 2025-11 標示 deprecated、後繼 nanochat | S5、S8（同作者） | F3（同一作者，嚴門降級） |
| 一步梯度下降算例數字（w=1→1.8→2.28；η=0.3 時 L=31.36） | 本頁原創手算，可複核 | F3（原創手算無第二機構，嚴門降級） |
| 2026 年現代配方（RoPE／RMSNorm／SwiGLU／GQA 等）為常見取向 | S9 Llama 2 技術報告 §2.2（一手錨點；跨家族普遍性未逐一核，見附錄） | F3／FU（細節在附錄） |

本附錄目的：保存查證過程；算例與程式片段為本頁原創示範，數字可手算複核。

### 查證紀錄

- 2026-12-16 原查核：AI 團隊交叉查核（Claude、ChatGPT）。Claude 分級概念層須補學、工程層知道存在即可；ChatGPT 卡點拆解（印形狀、參數計數、activation 分布）。
- 2026-12-17 補強查核（阿文開原文）：Stanford CS230 段落核對梯度推導、CS231n 筆記核對計算圖講法；minGPT／nanoGPT／nanochat repo 狀態沿用原登記並補 nanochat 入口。算例數字由阿文手算並以公式複核（w=1→1.8→2.28；η=0.3 時 L=31.36）。
- 人工簽核：待使用者簽核，未簽核；status 維持 draft。

### 矛盾辯論與 F 等級

| 主張 | 一方說法（來源） | 另一方說法（來源） | F 等級與裁決 |
|---|---|---|---|
| minGPT 約 300 行、micrograd 約 100 行 | 作者描述 [gr4][gr3] | 行數隨版本與計法而異 | F3（同一作者，嚴門降級），寫「作者以約 X 行描述」，不作精確宣稱 |
| 現代配方（RoPE／RMSNorm／SwiGLU／GQA）是標準配置 | 常見歸納 | 各模型家族取捨不同，MoE／MLA 非通則 | 全稱說法 F3；「常見取向」亦屬 F3／FU，配方細節已移附錄，主文只留限定結論 |
| loss 下降等於學會 | 直覺講法 | 可能過擬合，須看驗證集 | F4 講法，主文已拆解 |
| nanoGPT 後繼為 nanochat | nanoGPT README 2025-11 更新 [gr6] | nanochat 定位為完整管線、非逐檔對應 [gr7] | F3（同一作者，嚴門降級）：入口換代成立，逐檔對應不主張 |

### 現代配方對照（F3／FU，2026-12-17 自主文移入）

現代差距的修正歸納（2026 年常見配方對照，非統一標準配置，各模型家族取捨不同；一手錨點為 Llama 2 技術報告 §2.2 登記於 sources S9——pre-normalization 用 RMSNorm、SwiGLU 啟用、RoPE 位置編碼，大型號（34B／70B）另用 GQA）：learned 位置編碼換 RoPE、LayerNorm 換 RMSNorm、GELU 換 SwiGLU 類閘門 FFN、頭共享走向 GQA 以縮小 KV cache；MoE 是大模型常見選擇而非通則，MLA 是特定家族特徵。工程層另有混合精度、FlashAttention 與推論引擎。對照表加查證日期欄，配方會再變；上列是 2026 年的常見取向，不是所有模型都採用的標準配置。

### 未裁決清單（FU）

- FU：2026 年現代配方對照已登記 Llama 2 一手錨點（S9），但各模型家族技術報告未逐一核，跨家族普遍性仍屬 FU；回訪時補或維持「常見取向」的限定講法。
- FU：nanochat 後續版本變化快，現況段以 stale_after 為準回訪。

## 出處與回訪

- Stanford CS230 梯度下降與反傳遞：https://cs230.stanford.edu/section/2/
- CS231n 反傳遞筆記：https://cs231n.github.io/optimization-2/
- nanochat（nanoGPT 後繼）：https://github.com/karpathy/nanochat
- Llama 2 技術報告（現代配方一手錨點，§2.2）：https://arxiv.org/abs/2307.09288
- 回訪（2027-01-17 前）：後繼 repo 狀態與現代配方對照；方法段與算例耐久。

- minGPT 定位、半封存狀態與授權：repo README 原文（查證 2026-12-16）。
- micrograd 與 Zero to Hero：Karpathy 公開材料，課程由反傳遞一路建到 GPT。
- nanoGPT deprecated 與後繼 nanochat：nanoGPT README 原文確認（2025-11 更新）。
- 回訪（2027-01-17 前）：只複核現況對照段（後繼 repo 狀態、2026 年現代配方對照）；方法段耐久。
[gr1]: https://cs230.stanford.edu/section/2/
[gr2]: https://cs231n.github.io/optimization-2/
[gr3]: https://github.com/karpathy/micrograd
[gr4]: https://github.com/karpathy/minGPT
[gr5]: https://karpathy.ai/zero-to-hero.html
[gr6]: https://github.com/karpathy/nanoGPT
[gr7]: https://github.com/karpathy/nanochat

## 相關

- [[notes/ai-tools/programming-as-foreign-language]]
