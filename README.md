# dotfiles

macOS 的 Ghostty、Herdr App 與 Codex 設定。

## 新電腦安裝

先安裝並開啟一次 [Herdr App](https://github.com/herdrdev/herdr-app)，再完全退出 App，避免它在關閉時覆寫版面選擇。

```sh
git clone https://github.com/k19953014/dotfiles ~/dotfiles
~/dotfiles/install.sh
```

安裝腳本會透過 Homebrew 安裝 gh、Python 3.13、Ghostty 和 JetBrains Mono Nerd Font，將 `~/.config/ghostty`、`~/.local/bin/term-theme` 連到 repo，並套用 Herdr App 與 Codex 設定。原有檔案會先備份。若已經 clone，請先確認本機修改已保存再更新。

## Herdr App

只套用 App 設定可執行 `python3 ~/dotfiles/herdr-app/install.py`。安裝程式會複製設定到 `~/.config/herdr-app`，再重新開啟 App 即可。日後在 App 內修改的設定不會自動回寫 repo。

- 使用 Solarized Light、JetBrainsMono Nerd Font，以及 `main-copy` 版面。
- 保留本機快捷鍵配置，包括 ⌘⇧B 切換側欄面板、⌘⇧N 開啟 Scratchpad。
- 同步四個模組的執行檔案。來源與授權見 [NOTICE](herdr-app/NOTICE)。
- `shared.json` 只合併 `layout` 和 `workspace.panels`。不收錄工作區、分頁、筆記、待辦內容或視窗狀態。快捷鍵檔會整份套用。既有設定檔和同名模組檔案如有差異，會先備份至 `~/.config/herdr-app/backups/dotfiles-時間/`。

## Ghostty 配色

```sh
term-theme dark    # TokyoNight Night
term-theme light   # iTerm2 Solarized Light
term-theme list    # * 表示目前使用的配色
```

首次安裝預設深色。指令只更新 Ghostty 的 `term-theme.ghostty`，Herdr App 配色請在 App 內調整。

## Codex 壓縮設定與續做規則

`install.sh` 會以 Python 3.11 以上版本執行 `codex/install.py`，合併以下內容：

- `codex/config.toml`：自動壓縮門檻 217,600 tokens（gpt-6-astra 的 272,000 容量 × 80%）、計算完整上下文，以及保留目標、限制、進度、驗證結果與下一步的摘要指令。這是固定 token 值，換不同容量的模型時需重新計算；不會自動切換模型。
- `codex/AGENTS.md`：在修改、驗證、需求修正及大量輸出前更新交接紀錄；壓縮後先恢復任務與授權，再執行具體下一步，不以確認規範取代續做。
- 摘要固定以任務狀態、原始目標、完成條件、剩餘工作、第一個動作、既有授權與限制、阻塞原因開頭。任務進度不寫入 AGENTS.md，也不因此啟用 planning-with-files。

只同步這些選定設定，保留本機其他設定與 AGENTS.md 規則，不複製登入憑證、MCP 設定、工作區絕對路徑、對話紀錄或快取。修改來源檔後需要重新執行合併；這兩個檔案不使用符號連結。變更前會在目標目錄產生 `*.backup-時間` 備份，重複執行不會重複加入規則。

只套用 Codex 設定：

```sh
python3 ~/dotfiles/codex/install.py
# 自訂位置：
python3 ~/dotfiles/codex/install.py --codex-home /path/to/codex-home
```

需要 Python 3.11 以上（使用標準函式庫 tomllib）；主安裝腳本會透過 Homebrew 安裝 Python 3.13。重新啟動 Codex 並開啟新對話，以確保設定重新載入。
