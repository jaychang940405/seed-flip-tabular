# AI 使用紀錄

> 規則：只能新增紀錄，不修改舊紀錄。每次工作結束新增一筆。

| 日期 | 工具 | 用途 | 我改了什麼 | AI 哪裡出錯 |
|---|---|---|---|---|
| 2026-12-15 | Claude（Project） | 讀 hw3.pptx 整理作業要求，建立專案初始架構（CLAUDE.md、README、docs/、paper/ 骨架、.gitignore），並確認 arXiv 模板來源 | 補充背景資訊（工具、GPU、影片不公開、repo 公開），指定協作分工與交接規則 | 未發現 |
| 2026-12-16 | Claude（Project） | 提出候選題目（A/B/C 系列）、解釋題目 A、查證 6 篇文獻摘要、撰寫研究問題草案 | 因沒有 API 排除需商用 LLM 的題目，選定 A | 未發現 |
| 2026-12-16 | Claude（Project） | 指出原題只量現象的弱點，提出 RQ4/RQ5 加深方案；指出 XGBoost 預設為確定性；撰寫 experiment-plan.md v1 | 選擇加深方案、決定 XGBoost 不開子抽樣、確認其餘設計 | v1 漏了假設、MVP 界線與推翻條件（見同日 v1.1 紀錄） |
| 2026-12-16 | Claude（Project） | 以 arXiv/Crossref 查證文獻並建立 references.bib；撰寫論文初稿（Intro、Related Work、Method、Limitations），結果以 [MOCK] 佔位 | 審閱初稿，結果維持 [MOCK] 直到實驗完成 | 未發現 |
| 2026-12-16 | Claude（Project） | 補完 experiment-plan v1.1（假設、MVP 界線、推翻條件） | 確認並凍結 v1.1 | 先前在我確認實驗規格前就更新 handoff.md，且 v1 漏了假設、MVP 界線與推翻條件，經我追問才補上 |
| 2026-12-17 | Claude Code | git init 與首次 commit；建立 venv 與 requirements.txt；依 experiment-plan v1.1 實作 MVP 程式（資料選取、訓練、RQ1–RQ3 分析、Fig 1/2）；查證 suite 99 = OpenML-CC18；用 2 個資料集試跑並檢查 XGBoost 確定性與重跑可重現性 | 依 v1.1 交辦，審閱試跑報告後交給 Project 檢查 | 第一次 pip 安裝卡住約 15 分鐘沒有發現，後來中止重裝；Fig 2 的 95% 標籤一開始與中位數線端點重疊，看圖後修正 |
| 2026-12-17 | Claude（Project） | 檢查 Claude Code 試跑報告，指出 MLP 大量未收斂會威脅論文核心主張；建議平手規則、可區分資料集的分析範圍、移除投影片；更新 experiment-plan v1.2 與 handoff | 全部照推薦確認 | 未發現 |
| 2026-12-17 | Claude Code | 依 v1.2：移除投影片並改寫首次 commit；改程式（max_iter=1000、平手規則、可區分資料集範圍）；實作 RQ4、RQ5；v1.2 試跑（0/60 未收斂）後跑完整 15 個資料集（900 次，209.6 秒）並產生全部表格與圖；補完 README 結果對照表 | 確認 v1.2 後交辦執行 | 搬移試跑資料夾時用錯指令（git mv 對未追蹤檔案無效），第一次分析因找不到檔案失敗；Fig 1 的 ρ 標籤與資料點重疊，看圖後改了兩次位置才乾淨 |
| 2026-12-17 | Claude（Project） | 從 raw_runs.csv 獨立重算並核對 Claude Code 的結果；對照預先登記的推翻條件；以真實數字填寫論文 Abstract、Experiments、Conclusion | 審閱論文中的數字 | 未發現（獨立重算與 Claude Code 結果一致） |
| 2026-12-17 | Claude（Project） | 指出 H2 在常態近似下部分為數學必然，提出探索性分析 E1 並撰寫規格 v1.3 第 13 節 | 決定加入並確認 v1.3 | 未發現 |
| 2026-12-17 | Claude Code | 依 v1.3 實作探索性分析 E1（常態近似 Φ(−\|d\|) 預測翻轉率，30 次與 5 次兩版），產生 Table 5、Fig 3 與 summary 的 exploratory_E1；Fig 1 重疊點加標籤；確認 Table 1–4 未變 | 確認 v1.3 後交辦執行 | Fig 3 第一版圖例蓋到誤差線、原點的點被裁切，Fig 1 標籤離資料點太遠，看圖後修正 |
| 2026-12-17 | Claude（Project） | 核對 E1 結果並寫入論文探索性小節、Figure 3 | 審閱探索性小節，確認標為 not pre-registered | 未發現 |
| 2026-12-19 | Claude Code | 設定 GitHub remote；push 前檢查全部歷史的檔案、大小、金鑰與個人資訊；把全部 commit 的作者 email 改成 noreply 並驗證內容未變 | 要求 push 前先列清單、把作者 email 改成 noreply、不加 AGENTS.md | 未發現 |
| 2026-12-19 | Claude Code | README 標題改成論文標題；將 main push 到 GitHub | 決定作者欄信箱保留、指定 README 標題、同意 push | 上一筆 handoff 一開始誤寫 main.tex 還有 2 個 TODO（repo 網址其實已填），commit 後才更正 |
| 2026-12-19 | Claude（Project） | 勸阻為湊頁數擴充實驗；提出不需重跑的 balanced accuracy 穩健性檢查並撰寫規格 v1.4 第 14 節 | 選擇只加穩健性檢查、確認 v1.4 | 未發現 |
| 2026-12-19 | Claude Code | 依 v1.4 實作 R1（balanced accuracy 穩健性檢查），產生 Table 6 與 robustness_balacc/，獨立重算驗證；發現並量化主結果的平手判定 bug | 確認 v1.4 後交辦執行 | 先前的 RQ3、RQ5 程式用「平均差 == 0」判斷平手，浮點誤差使部分平手漏算，P3 錯判率多算約 0.25 個百分點，已寫進論文草稿才發現 |
| 2026-12-19 | Claude Code | 修正平手判定的浮點誤差 bug，重新產生主結果和 R1；用整數精確運算驗證；逐格比對並在 handoff 列出所有改變的數字 | 決定修正平手判定、要求列出所有改變的數字、指示先不要 push | 這次修的是 Claude Code 自己先前寫的 bug（上一筆已記錄原因） |
| 2026-12-19 | Claude（Project） | 獨立核對 R1 結果；依平手修正更新論文數字並撰寫穩健性小節 | 同意修正 Claude Code 自己發現的平手 bug | Claude Code 先前的程式有浮點平手 bug，使 P2/P3 錯判率略為偏高，由它自己在後續任務中發現 |
| 2026-12-19 | Claude Code | 核對論文數字與 results/ 一致；Fig 2 圖例移到圖下方；commit 並 push main | 同意 push | 未發現 |
| 2026-12-19 | Claude Code | 檢查重新編譯的 main.pdf（數字、引用、TODO），commit 並 push main | 在 Overleaf 重新編譯 PDF、同意 push | 沒有檢查 PDF 內嵌的 Fig 2 版本，舊圖被 push 後才發現（見下一筆） |
| 2026-12-19 | Claude Code | 比對 PDF 內嵌圖檔與 git 各版本，確認 Fig 2 是舊版並更正 handoff | 得知是舊圖後，自己上傳新的 Fig 2 重新編譯 | 檢查 Fig 2 版本和 push 寫在同一個指令裡，檢查結果顯示是舊版時已經 push 出去 |
| 2026-12-19 | Claude Code | 檢查第二次編譯的 main.pdf（內嵌圖檔版本、數字、引用、TODO）並 commit | 重新編譯 PDF、更新 Fig 2 | 未發現 |
| 2026-12-19 | Codex | 以審稿人角度檢視 Introduction、Limitations、Conclusion，整理 10 條依重要性排序的修改建議；未要求新增實驗或數字 | 請 Codex 只給建議、不改寫論文；結果存於 `docs/review-codex.md` | 未發現 |
| 2026-12-19 | Codex | 依 docs/review-codex.md 整理 Introduction、Limitations、Conclusion 改寫稿並附原文對照；沿用 main.tex 現有數字，標明 E1 與 balanced-accuracy robustness 為 not pre-registered | 從 10 條建議中挑選要套用的項目後請 Codex 改寫，結果存於 `docs/rewrite-draft.md`，交給 Project 審閱後才放入論文 | 改寫的 Conclusion 重複 E1 細節且漏掉 P3 的 2.8% 結果（見下一筆） |
| 2026-12-19 | Claude（Project） | 核對 Codex 改寫稿數字；將 Introduction、Limitations 改寫與精簡後的 Conclusion 放入論文；更新 AI Usage Statement | 從 Codex 的審稿建議中挑選要套用的項目；同意精簡 Conclusion 並補回 P3 結果 | Codex 改寫的 Conclusion 重複 E1 細節且漏掉 P3 的 2.8% 結果 |
| 2026-12-19 | Claude Code | 檢查最終版 main.pdf（編譯時間、內嵌圖檔、TODO、數字）並與 3 份文件一起 commit、push | 重新編譯 PDF、同意 push | 未發現 |
| 2026-12-19 | Claude Code | 改寫 main 全部 commit 以移除 CLAUDE.md（保留本機檔案），更新 .gitignore 與 README，驗證其他內容未變 | 決定不公開 CLAUDE.md、要求先備份並在同意後才 force push | 未發現 |
| 2026-12-19 | Claude Code | 用 --force-with-lease 推送改寫後的 main 並核對遠端 | 同意 force push | 未發現 |
| 2026-12-19 | Claude（Project） | 依紀錄與討論串起草 docs/ai-reflection.md 全文（補 Codex、第 4 節改寫段落、各節「我的看法」與第 5 節），推測處標 [請確認] | 同意由 Claude 依紀錄起草，並要求改成我的語氣；交出前自行審閱 | 未發現 |
| 2026-12-19 | Claude（Project） | 經我同意（僅此一次）直接在舊紀錄中補上 [待填] 欄位；內容只取自紀錄與 handoff，查不到 AI 出錯者填「未發現」 | 同意這次例外修改舊紀錄，CLAUDE.md 規則維持原樣 | 未發現 |
| 2026-12-20 | Claude Code | 檢查個人資訊後 commit 反思定稿與 ai-log 補填；將移除個人背景的 CLAUDE.md 加回 repo，更新 .gitignore 與 README。補充上一筆：實際填了 24 格 [待填]，另改寫 5 格原有內容（v1.1 紀錄 1 格、Codex 兩筆共 4 格） | 同意保留那 5 格修改、決定刪除個人背景後公開 CLAUDE.md、同意 push | 未發現 |
| 2026-12-20 | Claude（Project） | 撰寫 3 個 agent skills（論文數字稽核、結果重現驗證、引用檢查）的 SKILL.md 與腳本，並在 Linux 測試 | 決定要做加分 skills 並交由 Claude 實作 | 第一次嘗試把檔案直接寫入 `.claude/skills/` 被遠端工具拒絕，改放 `docs/skills-draft/` 由 Claude Code 搬移 |
| 2026-12-20 | Claude Code | 把 3 個 agent skills 搬到 .claude/skills/ 並在本機測試（含 --online）；查證 2 個回 403 的 DOI 確實存在；README 新增 Agent skills 一節 | 指定照 handoff 4 點執行，要求 commit 後先看過再 push | Project 寫的 check_citations.py --online 把出版社擋自動連線的 403 誤判為 DOI 無效（2 筆） |
| 2026-12-20 | Claude Code | 修正 check_citations.py 的 DOI 誤報（改查 DOI 登記系統），用假 DOI 做反向測試，commit 並 push | 決定先修誤報再 push，指定改用 handle API | 未發現 |
| 2026-12-20 | Claude Code | 檢查反思新增的 agent skills 內容與個人資訊，commit 並 push | 決定在反思中提到 skills、同意 push | 未發現 |
| 2026-12-20 | Claude（Project） | 將 docs/video-script.md 改寫成可直接念的逐字稿（約 5 分鐘，含每段對應的簡報頁與 skill 示範指令）；用 Canva 產生 10 頁簡報 | 要求逐字稿與 Canva 簡報 | 未發現 |
| 2026-12-20 | Claude（Project） | 將 ai-reflection.md 由列點改為段落式並轉成繳交用 PDF；逐字稿改為口語版並標註哪些不用念；Canva 簡報加上一致設計與完整題目；整理繳交說明 | 要求段落式、要求逐字稿可直接念、決定各項繳交方式（repo 連結、PDF、YouTube 不公開連結、skills 附 repo 連結） | 未發現 |
| 2026-12-20 | Claude Code | 檢查段落版反思的內容與個人資訊並 commit；.gitignore 排除反思 PDF 與簡報用 PNG | 指定哪些檔案不進 repo，要求 push 前先看 status 與 diff | 未發現 |
| 2026-12-20 | Claude Code | 確認反思只刪除開頭引言一行，commit 並 push | 決定刪除引言 | 未發現 |
| 2026-12-20 | Claude Code | .gitignore 排除影片檔，確認影片未進 repo 後 commit 並 push | 決定影片只留在本機 | 未發現 |
| 2026-12-20 | Claude Code | 繳交前最後確認：忽略清單、反思刪除來源說明句、遠端一致、論文數字稽核 | 錄製影片（只在本機、已 gitignore）、決定刪除反思的來源說明句 | 未發現 |
